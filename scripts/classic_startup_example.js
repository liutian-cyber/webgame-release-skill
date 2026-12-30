// Original fictional classic-script example. Replace named callbacks and owned
// key/build for your own app. A namespaced key is collision avoidance, not auth.
;(() => {
  "use strict";
  const key = Symbol.for("example.owned-product.classic-startup.v1");
  const internalBuild = "example-v1";
  const existing = Object.getOwnPropertyDescriptor(globalThis, key);
  if (existing) {
    const prior = existing.value;
    if (!prior || prior.kind !== "example-owned-startup" ||
        prior.build !== internalBuild || typeof prior.start !== "function") {
      throw new Error("startup ownership conflict");
    }
    return; // Existing same-build owner will complete or visibly fail.
  }
  // Publish owner, state and shared promise synchronously, BEFORE any boot
  // dependency, callback or listener can reenter. Avoid global lexical names.
  let localState = "starting";
  let settle, reject;
  const promise = new Promise((yes, no) => { settle = yes; reject = no; });
  const record = Object.freeze({
    kind: "example-owned-startup",
    build: internalBuild,
    get status() { return localState; },
    promise,
    start() { return promise; },
    action() {
      if (localState !== "ready") return false;
      fakeAction(); // toy input consequence, replace with real application logic
      return true;
    },
  });
  Object.defineProperty(globalThis, key, {value: record});
  // A failed startup remains failed. Restore via reviewed explicit teardown/
  // new realm, not automatic replay of possibly partial side effects.
  Promise.resolve().then(() => fakeBoot()).then(() => {
    fakeAttach();
    localState = "ready";
    settle();
  }).catch(error => {
    localState = "failed";
    reject(error);
  });
})();
