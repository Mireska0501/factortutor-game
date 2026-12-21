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
let diagnoseCalls = 0;
const fetchStub = async (url, opts) => {
  if (url === "/api/generate") {
    return { ok: true, json: async () => ({
      problem: "x^2 - 5x + 6", kind: "monic quadratic", tier: "easy",
      degree: 2, problem_id: "prob-1",
    }) };
  }
  if (url === "/api/diagnose") {
    diagnoseCalls += 1;
    // Small delay so a rapid second submit lands while the first is in flight.
    await new Promise((r) => setTimeout(r, 50));
    const body = JSON.parse(opts.body);
    const correct = body.attempt.replace(/\s+/g, "") === "(x-2)(x-3)";
    return { ok: true, json: async () => ({
      is_correct: correct, duplicate: false,
      misconception: correct ? null : "sign_error",
      misconception_label: correct ? "" : "Sign error",
      explanation: correct ? "" : "Check the signs of the factors.",
      hint: "What two numbers multiply to 6 and add to -5?",
      correct_factorization: "(x - 2)(x - 3)",
      student_expanded: "x^2 - 5x + 6", problem_expanded: "x^2 - 5x + 6",
    }) };
  }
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
  "get play() { return play; }," +
  "submitAttempt, nextTask, startStage, " +
  "defaultSave, frontlineIds, provinceState, isBangkokUnlocked, rankKey, " +
  "isProvinceLiberated, liberatedProvinceCount, liberatedDistrictCount, " +
  "bfsPath, unlockPathTo, computePath, nextBlocker, selectProvince, " +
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
  assert(Object.keys(FT.I18N.en).length === 138, "138 i18n keys");
  assert(Object.keys(FT.I18N.my).length === 138, "138 i18n keys (my)");
  assert(Object.keys(FT.I18N.th).length === 138, "138 i18n keys (th)");

  // start a new game
  FT.save = FT.defaultSave("Jeff", "aria");
  FT.persist();
  assert(FT.frontlineIds().has("phuket") && FT.frontlineIds().size === 1,
    "start: only Phuket is frontline");
  assert(FT.provinceState("phang-nga") === "locked", "Phang Nga locked at start");
  assert(FT.provinceState("bangkok") === "bangkok-locked", "Bangkok locked at start");
  assert(!FT.isBangkokUnlocked(), "Bangkok not unlocked at start");
  assert(FT.rankKey() === "ordinary", "rank starts as Ordinary Student");

  // --- double-submit regression: Enter twice quickly must score once ---
  const firstStage = FT.DISTRICTS["phuket"][0].id;
  FT.startStage("phuket", firstStage);
  await new Promise((r) => setTimeout(r, 150)); // let nextTask load the problem
  assert(FT.play && FT.play.problem === "x^2 - 5x + 6", "stage loads a problem");
  // Wrong answer first: the lock must release so the player can retry.
  documentStub.getElementById("attempt").value = "(x+2)(x+3)";
  await FT.submitAttempt();
  assert(diagnoseCalls === 1, "wrong answer sends exactly 1 diagnose call");
  assert(FT.save.hearts === 2, "wrong answer costs 1 heart");
  assert(FT.play.idx === 0, "wrong answer does not advance the task");
  assert(FT.play.submitting === false, "submit lock released after wrong answer");
  // Correct answer, submitted twice in rapid succession (the bug: the
  // second Enter used to re-score the same problem, +10 coins and +1 task).
  const coinsBefore = FT.save.coins;
  documentStub.getElementById("attempt").value = "(x-2)(x-3)";
  await Promise.all([FT.submitAttempt(), FT.submitAttempt()]);
  assert(diagnoseCalls === 2, "rapid double-submit sends only 1 more diagnose call");
  assert(FT.save.coins === coinsBefore + 10, "double-submit awards +10 coins once, not +20");
  assert(FT.save.correct === 1, "double-submit counts 1 correct answer, not 2");
  assert(FT.play.idx === 1, "double-submit advances exactly 1 task, not 2");
  assert(FT.play.submitting === true, "submit stays locked until the next problem loads");
  await new Promise((r) => setTimeout(r, 1600)); // correct-answer pause -> nextTask
  assert(FT.play.idx === 1 && FT.play.submitting === false,
    "next problem releases the submit lock");
  FT.save = FT.defaultSave("Jeff", "aria");
  FT.persist();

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

  // --- choose-province tab: BFS paths ---
  assert(JSON.stringify(FT.bfsPath("phuket", "phang-nga")) === JSON.stringify(["phuket", "phang-nga"]),
    "BFS path Phuket -> Phang Nga is direct");
  assert(JSON.stringify(FT.bfsPath("phuket", "krabi")) === JSON.stringify(["phuket", "phang-nga", "krabi"]),
    "BFS path Phuket -> Krabi goes via Phang Nga");
  assert(JSON.stringify(FT.bfsPath("phuket", "phuket")) === JSON.stringify(["phuket"]),
    "BFS path to self is [self]");
  let pth = FT.computePath("phang-nga");
  assert(pth.kind === "play" && JSON.stringify(pth.steps) === JSON.stringify(["phuket", "phang-nga"]),
    "frontline Phang Nga: play path from Phuket");
  pth = FT.computePath("krabi");
  assert(pth.kind === "unlock" && JSON.stringify(pth.steps) === JSON.stringify(["phuket", "phang-nga", "krabi"])
    && JSON.stringify(pth.mustClear) === JSON.stringify(["phang-nga", "krabi"]),
    "locked Krabi: unlock path lists Phang Nga then Krabi to clear");
  assert(FT.nextBlocker("krabi") === "phang-nga", "next blocker for Krabi is Phang Nga");
  assert(FT.nextBlocker("phang-nga") === null, "frontline province has no blocker");
  pth = FT.computePath("phuket");
  assert(pth.kind === "here", "current position reports kind 'here'");
  pth = FT.computePath("bangkok");
  assert(pth.kind === "unlock-bangkok" && pth.mustClear.length === 76 - FT.liberatedProvinceCount(),
    "Bangkok: unlock-bangkok kind, mustClear = all still-occupied provinces");
  // after liberating Phuket, Krabi's unlock path starts at Phang Nga's liberated neighbour
  FT.save.liberated["phuket"] = FT.DISTRICTS["phuket"].map((s) => s.id);
  pth = FT.computePath("krabi");
  assert(pth.kind === "unlock" && JSON.stringify(pth.steps) === JSON.stringify(["phuket", "phang-nga", "krabi"]),
    "unlock path still routes via Phang Nga after Phuket is liberated");
  // choose-tab selection is the same entry point as a map click
  FT.selectProvince("krabi");
  assert(FT.save.liberated["phuket"].length === 3, "selectProvince does not change progress");
  FT.save.liberated = {};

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
