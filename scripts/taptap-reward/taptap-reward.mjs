// Original conservative TapTap H5 reward adapter, dependency free.
// A host-wide singleton has no per-ad request ID. One accepted attempt per page
// is intentional: an uncorrelated close cannot safely be assigned to a later ad.
const ownership = new WeakSet();
const result = (status, extra = {}) => Object.freeze({status, rewarded: status === 'rewarded', ...extra});
export function normalizeAdError(error) {
  const raw = error?.errCode ?? error?.errno;
  if ((typeof raw !== 'number' && typeof raw !== 'string') || String(raw).trim() === '') return null;
  const number = Number(raw);
  return Number.isFinite(number) ? number : null;
}
/** Create once per page. No ad object is created until requestFromClick. */
export function createTapTapReward({tap = globalThis.tap, orientation = 'portrait',
  pause, resume, commitReward, timeoutMs = 120000,
  timers = {set: (fn, ms) => setTimeout(fn, ms), clear: id => clearTimeout(id)} } = {}) {
  if (orientation !== 'portrait' && orientation !== 'landscape') throw new TypeError('Invalid orientation');
  if (typeof pause !== 'function' || typeof resume !== 'function' || typeof commitReward !== 'function') throw new TypeError('Synchronous pause/resume/commitReward hooks are required');
  if (!Number.isFinite(timeoutMs) || timeoutMs <= 0) throw new TypeError('Invalid timeout');
  let state = 'idle', terminal = null, active = null, disposed = false;
  const supported = () => !!tap && (typeof tap === 'object' || typeof tap === 'function') && typeof tap.createRewardedVideoAd === 'function';
  function finish(status, extra = {}) {
    const a = active;
    if (!a || a.finished) return;
    a.finished = true; state = 'terminal'; active = null;
    if (a.timer !== undefined) {try {timers.clear(a.timer);} catch {}}
    // Detach our precise listeners. No developer API can close a live native ad.
    if (a.ad) {
      try {a.ad.offClose?.(a.onClose);} catch {}
      try {a.ad.offError?.(a.onError);} catch {}
    }
    if (a.pauseAttempted) {try {resume(a.token);} catch {extra = {...extra, resumeError:true};}}
    terminal = result(status, extra);
    a.resolve(terminal);
  }
  function requestFromClick(event, claimId) {
    if (disposed) return Promise.resolve(result('disposed'));
    if (active) return Promise.resolve(result('busy'));
    if (state === 'terminal') return Promise.resolve(result('session-spent'));
    if (event?.isTrusted !== true || event.type !== 'click') return Promise.resolve(result('gesture-required'));
    if (typeof claimId !== 'string' || claimId.trim() === '' || claimId.length > 160) return Promise.resolve(result('invalid-claim'));
    if (!supported()) return Promise.resolve(result('unsupported'));
    if (ownership.has(tap)) {state = 'terminal';return Promise.resolve(result('session-spent'));}
    ownership.add(tap); // never release in this page: host callbacks are not correlatable.
    state = 'loading';
    return new Promise(resolve => {
      const a = {resolve,finished:false,token:claimId,pauseAttempted:false,ad:null,timer:undefined, onClose:null,onError:null};
      active = a;
      const live = () => active === a && !a.finished;
      const fail = err => {if (live() && state !== 'committing') finish('error',{errorCode:normalizeAdError(err)});};
      a.onError = fail;
      a.onClose = payload => {
        if (!live() || state === 'committing') return;
        // Fail closed on an unexpected early completion, including during load.
        if (state !== 'showing') {finish('early-close');return;}
        if (payload?.isEnded !== true) {finish('cancelled');return;}
        // Consume terminal before calling game code; reentrancy cannot claim again.
        state = 'committing';
        let committed = false;
        try {committed = commitReward(claimId) === true;} catch {}
        finish(committed ? 'rewarded' : 'commit-failed', {claimId});
      };
      try {
        a.timer = timers.set(() => {if (live() && state !== 'committing') finish('timeout');}, timeoutMs);
        a.pauseAttempted = true;
        const token = pause(claimId);
        if (token !== undefined) a.token = token;
        if (!live()) return;
        a.ad = tap.createRewardedVideoAd({orientation});
        if (!a.ad || ['onClose','onError','load','show'].some(k => typeof a.ad[k] !== 'function')) {finish('unsupported-ad');return;}
        a.ad.onClose(a.onClose); if (!live()) return;
        a.ad.onError(a.onError); if (!live()) return;
        const loading = a.ad.load();
        if (!loading || typeof loading.then !== 'function') {finish('invalid-load');return;}
        Promise.resolve(loading).then(() => {
          if (!live()) return;
          state = 'starting';
          let showing; try {showing = a.ad.show();} catch (err) {fail(err);return;}
          if (!showing || typeof showing.then !== 'function') {finish('invalid-show');return;}
          Promise.resolve(showing).then(() => {if (live() && state === 'starting') state = 'showing';}, fail);
        }, fail);
      } catch (err) {fail(err);}
    });
  }
  function dispose(){if (disposed) return;disposed=true;if (active && state !== 'committing') finish('disposed');}
  return Object.freeze({supported,requestFromClick,dispose,getState:()=>Object.freeze({state,terminal,disposed})});
}
