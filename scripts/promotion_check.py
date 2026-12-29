#!/usr/bin/env python3
"""Offline daily promotion register structural preflight. Never activates claims."""
import argparse
import csv
import datetime as dt
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlsplit, parse_qs

FIELDS = (
    "checked_at", "scope", "platform", "project_alias", "program_id", "event_instance",
    "official_source", "eligibility", "cost_class", "cash_cost", "cash_currency",
    "benefit_class", "deadline", "claim_status", "action_at", "next_step",
    "evidence_kind", "verified_readback", "evidence_ref",
    "promotion_target", "target_unit", "actual_users", "users_source", "users_period",
    "revenue_amount", "revenue_currency", "revenue_basis", "revenue_source", "revenue_period",
)
OFFICIAL_DOMAINS = {
    "playgama": ("playgama.com", "playgama.ai"),
    "233": ("233leyuan.com",),
    "taptap": ("taptap.cn", "taptap.com"),
    "douyin-small-station": ("douyin.com", "wj.toutiao.com", "lf3-cdn-tos.draftstatic.com"),
    "itch.io": ("itch.io",),
    "y8": ("y8.com",),
    "gamemonetize": ("gamemonetize.com",),
    "gamepix": ("gamepix.com",),
    "crazygames": ("crazygames.com",),
}
ELIGIBILITY = ("UNKNOWN", "ELIGIBLE", "NOT_ELIGIBLE")
COST = ("FREE", "PRICE_DISCOUNT", "OBLIGATION", "PAID", "UNKNOWN")
BENEFITS = ("ALGORITHM_DISCOVERY", "PARTNER_DISTRIBUTION", "EDITORIAL_REVIEW",
            "TRAFFIC_TARGET", "PROMO_CREDIT", "PRICE_PROMOTION", "OTHER", "UNKNOWN")
STATES = ("UNVERIFIED", "HOLD", "CLAIMABLE_FREE", "PENDING", "APPLIED", "CLAIMED",
          "NOT_ELIGIBLE", "EXPIRED", "DECLINED", "UNKNOWN")
EVIDENCE = ("NONE", "PUBLIC_RULES", "ACCOUNT_ELIGIBILITY", "ACCOUNT_PENDING",
            "ACCOUNT_RECEIPT", "SYNTHETIC_EXAMPLE")
TARGETS = ("PLAY_TARGET", "IMPRESSION_TARGET", "CREDIT_UNITS")
REVENUE_BASES = ("ESTIMATED", "SETTLED", "RECEIVED")
UNKNOWN = "UNKNOWN"
TIME_FORMAT = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2}(?:\.\d{1,6})?)?(?:Z|[+-]\d{2}:\d{2})")
ALIAS = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}")
COUNT = re.compile(r"0|[1-9]\d{0,14}")
DECIMAL = re.compile(r"(?:0|[1-9]\d{0,14})(?:\.\d{1,8})?")
CURRENCY = re.compile(r"[A-Z]{3}")
SENSITIVE_QUERY = {"token", "access_token", "session", "password", "auth", "secret", "key", "signature"}


def when(value):
    if not isinstance(value, str) or not TIME_FORMAT.fullmatch(value):
        raise ValueError("timestamp requires ISO-8601 with timezone")
    t = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    if t.tzinfo is None or abs(t.utcoffset()) > dt.timedelta(hours=14):
        raise ValueError("invalid timezone offset")
    return t


def number(value, count=False):
    """UNKNOWN is distinct from measured zero."""
    if value == UNKNOWN:
        return None
    pat = COUNT if count else DECIMAL
    if not isinstance(value, str) or not pat.fullmatch(value):
        raise ValueError("expected nonnegative number or UNKNOWN")
    n = Decimal(value)
    if not n.is_finite():
        raise ValueError("not finite")
    return n


def reference(value):
    return isinstance(value, str) and bool(ALIAS.fullmatch(value)) and value != UNKNOWN


def source(value, allowed_prefix):
    if not isinstance(value, str) or ":" not in value:
        return False
    prefix, ref = value.split(":", 1)
    return prefix in allowed_prefix and reference(ref)


def public_source(value, platform):
    if value == UNKNOWN:
        return False
    try:
        u = urlsplit(value)
        host = u.hostname
        return bool(u.scheme == "https" and host and not u.username and not u.password
                    and u.port in (None, 443)
                    and any(host == d or host.endswith("." + d) for d in OFFICIAL_DOMAINS.get(platform, ()))
                    and not (set(k.casefold() for k in parse_qs(u.query, keep_blank_values=True)) & SENSITIVE_QUERY))
    except (TypeError, ValueError, AttributeError):
        return False


def task_key(row):
    """Return normalized identity; never include account IDs or timestamps."""
    return tuple(row[k].casefold() for k in ("platform", "project_alias", "program_id", "event_instance"))


def validate_row(row, as_of):
    errors, warnings = [], []
    def need(ok, message):
        if not ok:
            errors.append(message)
        return bool(ok)
    if not isinstance(row, dict) or set(row) != set(FIELDS):
        return ["exact register fields required"], warnings
    # CSV fields are strings; reject surrounding whitespace, blank and embedded
    # multiline values rather than making ambiguous identities or unknowns.
    for k, value in row.items():
        need(isinstance(value, str) and bool(value) and value == value.strip()
             and "\n" not in value and "\r" not in value and "\x00" not in value,
             f"{k}: nonempty canonical single-line field required; use UNKNOWN")
    if errors:
        return errors, warnings
    platform = row["platform"].casefold()
    need(platform in OFFICIAL_DOMAINS, "platform: unsupported register platform; extend verified official-domain mapping before using")
    for k in ("project_alias", "program_id", "event_instance"):
        need(reference(row[k]), f"{k}: non-sensitive canonical alias required")
    need(row["scope"] in ("LIVE", "SYNTHETIC"), "scope: LIVE or SYNTHETIC")
    need(len(row["next_step"]) <= 250, "next_step: short private action description required")
    for k, allowed in (("eligibility", ELIGIBILITY), ("cost_class", COST), ("benefit_class", BENEFITS),
                       ("claim_status", STATES), ("evidence_kind", EVIDENCE),
                       ("verified_readback", ("YES", "NO", UNKNOWN))):
        need(row[k] in allowed, f"{k}: invalid enumeration")
    if row["scope"] == "LIVE":
        need(row["evidence_kind"] != "SYNTHETIC_EXAMPLE", "LIVE row cannot use synthetic evidence")
    try:
        checked = when(row["checked_at"])
        need(checked <= as_of, "checked_at cannot be in the future relative to validation time")
    except ValueError:
        checked = None
        errors.append("checked_at: timezone-aware ISO-8601 required")
    deadline = None
    if row["deadline"] not in (UNKNOWN, "NO_FIXED_DEADLINE"):
        try:
            deadline = when(row["deadline"])
        except ValueError:
            errors.append("deadline: timezone-aware ISO-8601, UNKNOWN or NO_FIXED_DEADLINE required")
    action = None
    if row["action_at"] != UNKNOWN:
        try:
            action = when(row["action_at"])
            need(checked is None or action <= checked, "action_at cannot follow checked_at")
        except ValueError:
            errors.append("action_at: timezone-aware ISO-8601 or UNKNOWN required")

    state = row["claim_status"]
    ev = row["evidence_kind"]
    readback = row["verified_readback"]
    eligible = row["eligibility"]
    known_source = public_source(row["official_source"], platform)
    if row["official_source"] != UNKNOWN:
        need(known_source, "official_source: expected HTTPS platform-owned public URL (not a login/token link)")
    if state in ("CLAIMABLE_FREE", "PENDING", "APPLIED", "CLAIMED"):
        need(known_source, "active/actual action state needs official source")
    if ev in ("ACCOUNT_ELIGIBILITY", "ACCOUNT_PENDING", "ACCOUNT_RECEIPT"):
        need(reference(row["evidence_ref"]), "account evidence needs non-sensitive private reference alias")
    elif row["evidence_ref"] != UNKNOWN:
        need(reference(row["evidence_ref"]), "evidence_ref: alias or UNKNOWN required")
    if eligible == "ELIGIBLE":
        need(known_source and ev in ("ACCOUNT_ELIGIBILITY", "ACCOUNT_PENDING", "ACCOUNT_RECEIPT"),
             "ELIGIBLE requires platform/account-specific evidence, not generic program rules")
    if state == "UNVERIFIED":
        need(eligible == UNKNOWN, "unverified opportunity cannot assert eligibility")
        need(readback != "YES", "unverified opportunity cannot assert confirmed readback")
    if state == "NOT_ELIGIBLE":
        need(eligible == "NOT_ELIGIBLE", "NOT_ELIGIBLE state must match eligibility")
    if eligible == "NOT_ELIGIBLE":
        need(state in ("NOT_ELIGIBLE", "HOLD", "EXPIRED", "DECLINED"), "known ineligible item cannot be claimed/applied")

    try:
        cost = number(row["cash_cost"])
        category = row["cost_class"]
        currency = row["cash_currency"]
        if category == "FREE":
            need(cost == 0 and currency == "NONE", "FREE requires explicit zero cash cost and NONE currency")
        elif category == UNKNOWN:
            need(cost is None and currency == UNKNOWN, "UNKNOWN cost must remain UNKNOWN")
        elif cost is None:
            need(currency == UNKNOWN, "unknown cash amount cannot assert a currency")
        elif cost == 0:
            need(currency == "NONE", "zero cash cost uses NONE currency; obligations/discounts remain non-free categories")
            need(category != "PAID", "PAID cannot have known zero fee")
        else:
            need(bool(CURRENCY.fullmatch(currency)) and currency != "NONE", "positive cash cost needs currency")
    except (InvalidOperation, ValueError):
        errors.append("cash_cost: finite nonnegative decimal or UNKNOWN")

    if state == "CLAIMABLE_FREE":
        need(eligible == "ELIGIBLE" and row["cost_class"] == "FREE" and ev == "ACCOUNT_ELIGIBILITY" and readback == "YES",
             "CLAIMABLE_FREE requires verified account eligibility, explicit zero-cost class, and readback")
        need(row["deadline"] != UNKNOWN, "CLAIMABLE_FREE requires known deadline or documented NO_FIXED_DEADLINE")
        need(action is None, "CLAIMABLE_FREE cannot already have action_at; preserve historical record rather than re-claim")
        if deadline is not None:
            need(as_of < deadline, "promotion expired as of validation time; cannot be CLAIMABLE_FREE")
    elif state == "PENDING":
        need(ev == "ACCOUNT_PENDING" and action is not None, "PENDING requires submitted-at and account pending evidence")
        # A pending outcome need not be confirmed. Before retrying inspect status.
        if deadline is not None and action is not None:
            need(action < deadline, "pending application started at/after deadline")
    elif state in ("APPLIED", "CLAIMED"):
        need(eligible == "ELIGIBLE" and ev == "ACCOUNT_RECEIPT" and readback == "YES"
             and reference(row["evidence_ref"]) and action is not None,
             "APPLIED/CLAIMED requires actual action time and confirmed account receipt reference")
        if deadline is not None and action is not None:
            need(action < deadline, "confirmed application started at/after deadline")
        if row["deadline"] == UNKNOWN:
            warnings.append("historical receipt reported; original deadline unknown and new application is not authorized")
    elif action is not None:
        need(state in ("HOLD", "EXPIRED", "DECLINED"), "action_at conflicts with claim state")
    if state == "EXPIRED":
        need(deadline is not None and checked is not None and checked >= deadline, "EXPIRED requires observed time at/after known deadline")
    if deadline is not None and as_of >= deadline and state in ("UNVERIFIED", "HOLD", "UNKNOWN", "DECLINED"):
        warnings.append("known deadline has passed; do not act without renewed official terms")
    if state in ("APPLIED", "CLAIMED") and row["cost_class"] != "FREE":
        warnings.append("recorded historical action is not proven free; do not treat as a free promotion receipt")

    try:
        target = number(row["promotion_target"], row["target_unit"] in ("PLAY_TARGET", "IMPRESSION_TARGET"))
        if target is None:
            need(row["target_unit"] == UNKNOWN, "unknown promotion target must have UNKNOWN unit")
        else:
            need(row["target_unit"] in TARGETS and known_source, "promotion target requires target unit and official source")
    except (InvalidOperation, ValueError):
        errors.append("promotion_target: finite nonnegative target amount or UNKNOWN")

    try:
        players = number(row["actual_users"], count=True)
        if players is None:
            need(row["users_source"] == row["users_period"] == UNKNOWN, "unknown users cannot claim an observed metric source or period")
        else:
            need(source(row["users_source"], {"PLATFORM"}) and reference(row["users_period"]),
                 "actual unique users require PLATFORM:<private-alias> evidence and period alias; not QA, reloads or targets")
    except (InvalidOperation, ValueError):
        errors.append("actual_users: nonnegative integer or UNKNOWN")

    try:
        rev = number(row["revenue_amount"])
        if rev is None:
            need(all(row[k] == UNKNOWN for k in ("revenue_currency", "revenue_basis", "revenue_source", "revenue_period")),
                 "unknown revenue cannot claim currency/basis/source/period")
        else:
            basis = row["revenue_basis"]
            need(basis in REVENUE_BASES and bool(CURRENCY.fullmatch(row["revenue_currency"])),
                 "revenue requires basis ESTIMATED/SETTLED/RECEIVED and currency")
            prefixes = {"PAYOUT"} if basis == "RECEIVED" else {"PLATFORM"}
            need(source(row["revenue_source"], prefixes) and reference(row["revenue_period"]),
                 "revenue requires official measurement or payout evidence and period; not promo credits")
    except (InvalidOperation, ValueError):
        errors.append("revenue_amount: finite nonnegative decimal or UNKNOWN")
    if row["scope"] == "SYNTHETIC":
        warnings.append("SYNTHETIC DECLARATIONS ONLY — not a real opportunity, claim, users or revenue")
    return errors, warnings


def read_rows(path):
    with Path(path).open(newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f, strict=True)
        header = next(reader, None)
        if header != list(FIELDS):
            raise ValueError("CSV header must exactly match ordered fields (duplicate, missing and extra columns rejected)")
        rows = []
        for values in reader:
            if len(values) != len(FIELDS):
                raise ValueError(f"CSV row {reader.line_num}: wrong number of columns")
            rows.append((reader.line_num, dict(zip(FIELDS, values))))
    if not rows:
        raise ValueError("no register records; empty template is not evidence")
    return rows


def check(rows, as_of):
    output = []
    keys = {}
    for line, r in rows:
        errors, warnings = validate_row(r, as_of)
        if set(r) == set(FIELDS) and all(isinstance(r.get(k), str) for k in ("platform", "project_alias", "program_id", "event_instance")):
            key = task_key(r)
            if key in keys:
                errors.append(f"duplicate promotion task identity; same key as row {keys[key]}")
            else:
                keys[key] = line
        output.append({"row": line, "scope": r.get("scope"), "status": r.get("claim_status"),
                       "valid": not errors, "errors": errors, "warnings": warnings})
    return output


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("path", type=Path)
    p.add_argument("--as-of", help="timezone-aware ISO-8601 comparison time; defaults to current UTC")
    args = p.parse_args()
    try:
        as_of = when(args.as_of) if args.as_of else dt.datetime.now(dt.timezone.utc)
        rows = read_rows(args.path)
        result = check(rows, as_of)
    except (OSError, UnicodeError, csv.Error, ValueError, TypeError) as e:
        print(json.dumps({"valid": False, "error": str(e)}, ensure_ascii=False, indent=2))
        return 1
    passed = all(r["valid"] for r in result)
    print(json.dumps({"valid": passed, "as_of": as_of.isoformat(), "records": result,
                      "limitation": "Offline structural declarations only; no URL, account, actual receipt, players, revenue, eligibility, rights or platform terms verified. No actions performed."},
                     ensure_ascii=False, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
