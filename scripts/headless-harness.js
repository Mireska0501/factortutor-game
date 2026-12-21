/* Headless harness: load frontend/js/game.js in Node with stubbed
   browser APIs, drive the real game-logic functions, and assert the
   state machine (frontline, unlock, ranks, milestones). Not a browser
   test — Phaser rendering is stubbed out. */
const fs = require("fs");
const vm = require("vm");
const path = require("path");

const ROOT = "/home/hatch/workspace/github-projects/factortutor-game";

function makeEl() {
  const el = {
    textContent: "", innerHTML: "", value: "", placeholder: "",
    style: {}, dataset: {}, classList: {
      _s: new Set(),
      add(c) { this._s.add(c); }, remove(c) { this._s.delete(c); },
      toggle(c, f) { f ? this._s.add(c) : this._s.delete(c); },
      contains(c) { return this._s.has(c); },
    },
    appendChild() {}, addEventListener() {}, querySelectorAll: () => [],
    focus() {}, click() {}, clientWidth: 800, clientHeight: 600,
  };
  return el;
}
const elements = {};
const documentStub = {
  getElementById: (id) => (elements[id] ||= makeEl()),
  querySelectorAll: () => [],
  documentElement: { lang: "en" },
  body: { innerHTML: "" },
  createElement: () => makeEl(),
};
const store = {};
const localStorageStub = {
  getItem: (k) => (k in store ? store[k] : null),
  setItem: (k, v) => { store[k] = String(v); },
  removeItem: (k) => { delete store[k]; },
};
const fetchStub = async (url) => {
  const file = url.replace("/static/data/", "frontend/data/");
  const text = fs.readFileSync(path.join(ROOT, file), "utf-8");
  return { ok: true, json: async () => JSON.parse(text) };
};
class FakeScene {
  constructor() {}
}
const PhaserStub = {
  AUTO: 0,
  Geom: {
    Point: class { constructor(x, y) { this.x = x; this.y = y; } },
    Polygon: class { constructor() {} },
  },
  Math: { Clamp: (v, a, b) => Math.min(b, Math.max(a, v)) },
  Scale: { RESIZE: 0, CENTER_BOTH: 0 },
  Scene: FakeScene,
  Game: class { constructor() { this.events = { once() {} }; this.scene = { getScene: () => null }; } },
};

const ctx = {
  console, setTimeout, clearTimeout,
  document: documentStub,
  localStorage: localStorageStub,
  fetch: fetchStub,
  Phaser: PhaserStub,
  window: { addEventListener() {} },
  location: { reload() {} },
  confirm: () => true,
};
ctx.window = ctx.window;
vm.createContext(ctx);
const src = fs.readFileSync(path.join(ROOT, "frontend/js/game.js"), "utf-8");
vm.runInContext(src, ctx, { filename: "game.js" });
vm.runInContext(
  "globalThis.__FT__ = {" +
  "get PROVINCES() { return PROVINCES; }," +
  "get DISTRICTS() { return DISTRICTS; }," +
  "get BY_ID() { return BY_ID; }," +
  "get I18N() { return I18N; }," +
  "get PRE_BANGKOK() { return PRE_BANGKOK; }," +
  "get save() { return save; }," +
  "set save(v) { save = v; }," +
  "defaultSave, frontlineIds, provinceState, isBangkokUnlocked, rankKey, " +
  "isProvinceLiberated, liberatedProvinceCount, liberatedDistrictCount, " +
  "snapshotSave, checkAchievements, boot, persist, buyHeart, streakHeartReward };",
  ctx
);
const FT = ctx.__FT__;

function assert(cond, msg) {
  if (!cond) { console.error("FAIL:", msg); process.exitCode = 1; }
  else console.log("ok:", msg);
}

(async () => {
  await FT.boot();
  assert(FT.PROVINCES.length === 77, "77 provinces loaded");
  assert(FT.PRE_BANGKOK === 229, "PRE_BANGKOK is 229");
  assert(Object.keys(FT.I18N.en).length === 123, "123 i18n keys");

  // start a new game
  FT.save = FT.defaultSave("Jeff", "aria");
  FT.persist();
  assert(FT.frontlineIds().has("phuket") && FT.frontlineIds().size === 1,
    "start: only Phuket is frontline");
  assert(FT.provinceState("phang-nga") === "locked", "Phang Nga locked at start");
  assert(FT.provinceState("bangkok") === "bangkok-locked", "Bangkok locked at start");
  assert(!FT.isBangkokUnlocked(), "Bangkok not unlocked at start");
  assert(FT.rankKey() === "ordinary", "rank starts as Ordinary Student");

  // liberate Phuket's 3 districts (not via play — direct state edit)
  FT.save.liberated["phuket"] = FT.DISTRICTS["phuket"].map((s) => s.id);
  assert(FT.isProvinceLiberated("phuket"), "Phuket fully liberated");
  assert(FT.liberatedProvinceCount() === 1, "1 province liberated (not 3 districts)");
  assert(FT.frontlineIds().has("phang-nga"), "Phang Nga becomes frontline");
  assert(!FT.frontlineIds().has("krabi"), "Krabi still locked (no skipping)");
  assert(FT.rankKey() === "recruit", "rank is Recruit after 1 province");

  // partial province must NOT count
  FT.save.liberated["phang-nga"] = [FT.DISTRICTS["phang-nga"][0].id];
  assert(FT.liberatedProvinceCount() === 1, "partial province does not count");
  assert(!FT.frontlineIds().has("ranong"), "Ranong stays locked (Phang Nga not fully liberated)");

  // liberate everything except Bangkok
  for (const p of FT.PROVINCES) {
    if (p.id === "bangkok") continue;
    FT.save.liberated[p.id] = FT.DISTRICTS[p.id].map((s) => s.id);
  }
  assert(FT.liberatedDistrictCount(true) === 229, "229 districts liberated");
  assert(FT.isBangkokUnlocked(), "Bangkok unlocks at 229/229 districts + 76/76 provinces");
  assert(FT.provinceState("bangkok") === "frontline", "Bangkok is frontline now");
  assert(FT.rankKey() === "hero", "rank is Hero at 76 provinces");

  // --- heart economy ---
  FT.save = FT.defaultSave("Test", "aria");
  assert(FT.save.hearts === 3, "starting hearts are 3");
  FT.save.coins = 100;
  assert(FT.buyHeart() === true, "buy heart succeeds with 100 coins");
  assert(FT.save.coins === 50 && FT.save.hearts === 4, "buy deducts 50 coins, adds 1 heart");
  FT.save.coins = 30;
  assert(FT.buyHeart() === false && FT.save.hearts === 4 && FT.save.coins === 30,
    "cannot buy with fewer than 50 coins");
  FT.save.hearts = 5; FT.save.coins = 1000;
  assert(FT.buyHeart() === false && FT.save.coins === 1000, "cannot buy at 5 hearts");
  FT.save.streak = 10; FT.save.hearts = 3;
  let hr = FT.streakHeartReward();
  assert(hr.granted === true && FT.save.hearts === 4, "10-streak grants +1 heart");
  FT.save.streak = 9; FT.save.hearts = 3;
  hr = FT.streakHeartReward();
  assert(hr.granted === false && FT.save.hearts === 3, "9-streak grants no heart");
  FT.save.streak = 10; FT.save.hearts = 5;
  hr = FT.streakHeartReward();
  assert(hr.granted === false && hr.full === true && FT.save.hearts === 5,
    "10-streak at 5 hearts shows full, never exceeds 5");

  // milestones: snapshot / restore (re-liberate Phuket on the fresh save first)
  FT.save.coins = 0;
  FT.save.liberated["phuket"] = FT.DISTRICTS["phuket"].map((s) => s.id);
  FT.save.milestones = [FT.snapshotSave("Phuket")];
  const snap = FT.save.milestones[0];
  assert(snap.save.liberated["phuket"].length === 3, "milestone snapshot holds Phuket");
  FT.save.coins = 999;
  FT.save = JSON.parse(JSON.stringify(snap.save));
  assert(FT.save.coins === 0, "restoring a milestone reverts coins");

  // achievements (liberate everything on the current save first)
  for (const p of FT.PROVINCES) {
    FT.save.liberated[p.id] = FT.DISTRICTS[p.id].map((s) => s.id);
  }
  FT.save.correct = 100; FT.save.bestStreak = 10; FT.save.hintsUsed = 10;
  FT.save.bossesBeaten = 10; FT.save.stars = 25;
  FT.checkAchievements();
  const got = Object.keys(FT.save.achievements);
  assert(got.length === 11, `all 11 achievements earned (got ${got.length})`);
  assert(FT.rankKey() === "conqueror", "rank is Conqueror at 77 provinces");

  console.log("harness done");
})().catch((e) => { console.error("HARNESS ERROR:", e); process.exit(1); });
