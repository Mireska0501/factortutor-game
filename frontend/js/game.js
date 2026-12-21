/* Factor Tutor — alien-invasion polynomial factorization game.
   Frontend: Phaser 3 map + vanilla JS. Backend: FastAPI + SymPy.
   English is the base language; EN / MY / TH switcher everywhere.
   Progress is saved in localStorage (demo). */
"use strict";

const SAVE_KEY = "factortutor-save-v1";
const LANG_KEY = "factortutor-lang";
const START_PROVINCE = "phuket"; // Ban Sakhu village, Phuket
const START_VILLAGE = "Ban Sakhu";

let I18N = {};
let LANG = localStorage.getItem(LANG_KEY) || "en";
let PROVINCES = [];
let DISTRICTS = {};
let BY_ID = {};
let TOTAL_PLAYABLE = 0;
let PRE_BANGKOK = 0; // playable districts outside Bangkok
let save = null;
let selectedProvince = null;
let panelTab = "province"; // "province" | "choose"
let chooseFilter = "all"; // "all" | "playable" | "locked" | "liberated"
let chooseQuery = "";
let play = null; // current stage session
let mapScene = null;

const $ = (id) => document.getElementById(id);
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

/* ---------------- i18n ---------------- */
function t(key) {
  const pack = I18N[LANG] || {};
  if (pack[key] !== undefined) return pack[key];
  if ((I18N.en || {})[key] !== undefined) return I18N.en[key];
  return key;
}
function applyI18n() {
  document.documentElement.lang = LANG === "my" ? "my" : LANG;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    el.textContent = t(el.dataset.i18n);
  });
  document.querySelectorAll("[data-i18n-ph]").forEach((el) => {
    el.placeholder = t(el.dataset.i18nPh);
  });
  document.querySelectorAll(".lang-switch").forEach((wrap) => {
    wrap.querySelectorAll("button").forEach((b) => {
      b.classList.toggle("active", b.dataset.lang === LANG);
    });
  });
  renderRules();
  renderHUD();
  renderProgress();
  if (selectedProvince) renderPanel(selectedProvince);
  else renderPanelEmpty();
  if (save) { renderPathBox(selectedProvince); renderChooseList(); }
}
function setLang(lang) {
  LANG = lang;
  localStorage.setItem(LANG_KEY, lang);
  applyI18n();
  if (mapScene) mapScene.drawMap();
}
function buildLangSwitch(container) {
  const wrap = $(container);
  wrap.innerHTML = "";
  [["en", "EN"], ["my", "မြန်မာ"], ["th", "ไทย"]].forEach(([code, label]) => {
    const b = document.createElement("button");
    b.textContent = label;
    b.dataset.lang = code;
    b.onclick = () => setLang(code);
    wrap.appendChild(b);
  });
}
function renderRules() {
  const ul = $("rules-list");
  if (!ul) return;
  ul.innerHTML = ["rule1", "rule2", "rule3", "rule4", "rule5", "rule6", "rule7", "rule8"]
    .map((k) => `<li>${esc(t(k))}</li>`).join("");
}

/* ---------------- heart economy ---------------- */
// Mirrors src/factortutor/economy.py exactly:
// hearts start at 3, cap at 5; 1 heart costs 50 coins;
// every 10 correct in a row grants +1 heart.
const MAX_HEARTS = 5;
const HEART_COST = 50;
function buyHeart() {
  if (save.hearts >= MAX_HEARTS) { toast(t("shop.heartsFull")); return false; }
  if (save.coins < HEART_COST) { toast(t("shop.notEnoughCoins")); return false; }
  save.coins -= HEART_COST;
  save.hearts += 1;
  persist();
  renderHUD();
  toast(`♥ ${save.hearts}/${MAX_HEARTS}`);
  return true;
}
function streakHeartReward() {
  // Called after a correct answer: every 10-streak grants +1 heart.
  if (save.streak > 0 && save.streak % 10 === 0) {
    if (save.hearts >= MAX_HEARTS) return { granted: false, full: true };
    save.hearts = Math.min(MAX_HEARTS, save.hearts + 1);
    return { granted: true, full: false };
  }
  return { granted: false, full: false };
}

/* ---------------- save ---------------- */
function defaultSave(name, charId) {
  return {
    name, char: charId,
    coins: 0, stars: 0, correct: 0, streak: 0, bestStreak: 0,
    hearts: 3, hintsUsed: 0, bossesBeaten: 0,
    liberated: {},          // provinceId -> [districtIds]
    achievements: {},       // achId -> true
    milestones: [],         // snapshots {label, save}
    position: START_PROVINCE,
  };
}
function loadSave() {
  try {
    const raw = localStorage.getItem(SAVE_KEY);
    if (!raw) return null;
    const s = JSON.parse(raw);
    if (!s || typeof s.name !== "string") return null;
    return s;
  } catch (e) { return null; }
}
function persist() {
  localStorage.setItem(SAVE_KEY, JSON.stringify(save));
}
function snapshotSave(label) {
  const snap = JSON.parse(JSON.stringify(save));
  delete snap.milestones;
  return { label, save: snap };
}

/* ---------------- game state helpers ---------------- */
function liberatedProvinces() {
  // Fully liberated provinces only: a province counts once ALL its
  // district stages are cleared (partial progress does not count).
  return Object.keys(save.liberated).filter((pid) => isProvinceLiberated(pid));
}
function liberatedProvinceCount() {
  return liberatedProvinces().length;
}
function liberatedDistrictCount(excludeBangkok) {
  let n = 0;
  for (const [pid, ds] of Object.entries(save.liberated)) {
    if (excludeBangkok && pid === "bangkok") continue;
    n += ds.length;
  }
  return n;
}
function isProvinceLiberated(pid) {
  return pid in save.liberated &&
    save.liberated[pid].length >= (DISTRICTS[pid] || []).length;
}
function isDistrictLiberated(pid, did) {
  return (save.liberated[pid] || []).includes(did);
}
function isBangkokUnlocked() {
  return liberatedDistrictCount(true) >= PRE_BANGKOK &&
    liberatedProvinceCount() - (isProvinceLiberated("bangkok") ? 1 : 0) >= 76;
}
function frontlineIds() {
  const libs = new Set(liberatedProvinces());
  const out = new Set();
  if (libs.size === 0) { out.add(START_PROVINCE); return out; }
  for (const pid of libs) {
    for (const nb of BY_ID[pid].neighbors) {
      if (!libs.has(nb)) out.add(nb);
    }
  }
  if (!isBangkokUnlocked()) out.delete("bangkok");
  return out;
}
function provinceState(pid) {
  if (isProvinceLiberated(pid)) return "liberated";
  if (pid === "bangkok") return isBangkokUnlocked() ? "frontline" : "bangkok-locked";
  return frontlineIds().has(pid) ? "frontline" : "locked";
}

/* ---------------- paths (choose-province tab + map highlight) ---------------- */
// BFS over the neighbour graph. Returns [fromId, ..., toId] or null.
function bfsPath(fromId, toId) {
  if (!BY_ID[fromId] || !BY_ID[toId]) return null;
  if (fromId === toId) return [fromId];
  const prev = { [fromId]: null };
  const queue = [fromId];
  while (queue.length) {
    const cur = queue.shift();
    for (const nb of BY_ID[cur].neighbors) {
      if (!(nb in prev)) {
        prev[nb] = cur;
        if (nb === toId) {
          const path = [toId];
          let n = cur;
          while (n !== null) { path.unshift(n); n = prev[n]; }
          return path;
        }
        queue.push(nb);
      }
    }
  }
  return null;
}
// Shortest neighbour-path from the nearest liberated province (or the
// starting province when nothing is liberated yet) to the target.
function unlockPathTo(pid) {
  const sources = liberatedProvinces();
  if (sources.length === 0) sources.push(START_PROVINCE);
  const prev = {};
  const queue = [];
  for (const s of sources) { prev[s] = null; queue.push(s); }
  if (pid in prev) return [pid];
  while (queue.length) {
    const cur = queue.shift();
    for (const nb of BY_ID[cur].neighbors) {
      if (!(nb in prev)) {
        prev[nb] = cur;
        if (nb === pid) {
          const path = [pid];
          let n = cur;
          while (n !== null) { path.unshift(n); n = prev[n]; }
          return path;
        }
        queue.push(nb);
      }
    }
  }
  return null;
}
// One canonical answer for "how do I get to pid?" — used by the Choose
// tab list, the path box, and the map highlight, so they never disagree.
// kind: "here" | "liberated" | "play" | "unlock" | "unlock-bangkok"
// steps: province ids in travel order. mustClear: steps that still need
// liberating, in the order they must be cleared (target last).
function computePath(pid) {
  if (!BY_ID[pid] || !save) return null;
  const pos = (save.position && BY_ID[save.position]) ? save.position : START_PROVINCE;
  if (pid === pos) return { kind: "here", steps: [pid], mustClear: [] };
  const state = provinceState(pid);
  if (state === "bangkok-locked") {
    const steps = unlockPathTo(pid);
    const remaining = PROVINCES.filter((p) => p.id !== "bangkok" && !isProvinceLiberated(p.id));
    return { kind: "unlock-bangkok", steps, mustClear: remaining.map((p) => p.id) };
  }
  if (state === "locked") {
    const steps = unlockPathTo(pid);
    const mustClear = (steps || []).filter((id) => id !== steps[0] && !isProvinceLiberated(id));
    return { kind: "unlock", steps, mustClear };
  }
  // liberated or frontline: the route from where the player stands now.
  const steps = bfsPath(pos, pid);
  return { kind: state === "liberated" ? "liberated" : "play", steps, mustClear: [] };
}
// First province on the unlock path that is still occupied — the one the
// player must clear next to get any closer to pid. Null if pid is playable.
function nextBlocker(pid) {
  const path = computePath(pid);
  if (!path || path.kind !== "unlock") return null;
  return path.mustClear[0] || null;
}
function rankKey() {
  const n = liberatedProvinceCount();
  if (n >= 77) return "conqueror";
  if (n >= 76) return "hero";
  if (n >= 60) return "general";
  if (n >= 30) return "colonel";
  if (n >= 15) return "captain";
  if (n >= 5) return "sergeant";
  if (n >= 1) return "recruit";
  return "ordinary";
}
function provinceDisplayName(p) {
  if (LANG === "th") return `${p.name_th} (${p.name_en})`;
  if (LANG === "my") return `${p.name_my} (${p.name_en})`;
  return `${p.name_en} (${p.name_th})`;
}

/* ---------------- HUD / progress ---------------- */
function renderHUD() {
  if (!save) return;
  $("hud-player").textContent = `Commander ${save.name}`;
  $("hud-rank").textContent = t(`rank.${rankKey()}`);
  $("hud-hearts").textContent = `${save.hearts}/${MAX_HEARTS}`;
  $("hud-stars").textContent = save.stars;
  $("hud-coins").textContent = save.coins;
  $("hud-streak").textContent = save.streak;
  $("hud-level").textContent = Math.floor(save.correct / 5) + 1;
  // shop buttons (HUD + practice modal): label + disabled state
  document.querySelectorAll(".buy-heart-btn").forEach((b) => {
    b.textContent = save.hearts >= MAX_HEARTS ? t("shop.heartsFull") : t("shop.buyHeart");
    b.disabled = save.hearts >= MAX_HEARTS || save.coins < HEART_COST;
  });
}
function renderProgress() {
  if (!save) return;
  const d = liberatedDistrictCount(true);
  const p = liberatedProvinceCount() - (isProvinceLiberated("bangkok") ? 1 : 0);
  $("prog-districts").textContent = `${d} / ${PRE_BANGKOK}`;
  $("prog-provinces").textContent = `${p} / 76`;
  $("prog-fill").style.width = `${Math.round((d / PRE_BANGKOK) * 100)}%`;
}
function toast(msg) {
  const el = $("toast");
  el.textContent = msg;
  el.classList.remove("hidden");
  clearTimeout(toast._t);
  toast._t = setTimeout(() => el.classList.add("hidden"), 2600);
}

/* ---------------- panel ---------------- */
function renderPanelEmpty() {
  $("panel-empty").classList.remove("hidden");
  $("panel-province").classList.add("hidden");
  $("panel-hint").textContent = t("map.frontline");
}
function renderPanel(pid) {
  const p = BY_ID[pid];
  if (!p) return;
  selectedProvince = pid;
  const state = provinceState(pid);
  const stages = DISTRICTS[pid] || [];
  const box = $("panel-province");
  $("panel-empty").classList.add("hidden");
  box.classList.remove("hidden");
  let html = `<h2>${esc(provinceDisplayName(p))}</h2>`;
  html += `<p class="muted">${esc(p.region_name[LANG] || p.region_name.en)} · ` +
    `${p.district_count} ${esc(t("province.districts"))} · ` +
    `${stages.length} ${esc(t("province.playable"))}</p>`;
  if (pid === START_PROVINCE) {
    html += `<p class="muted">${esc(t("map.homeVillage"))}: ${esc(START_VILLAGE)}</p>`;
  }
  if (state === "liberated") {
    html += `<p><span class="chip done">${esc(t("map.liberated"))}</span></p>` +
      `<p>${esc(t("province.liberatedMsg"))}</p>`;
  } else if (state === "bangkok-locked") {
    html += `<p><span class="chip locked">${esc(t("map.bangkok"))}</span></p>` +
      `<p>${esc(t("province.bangkokLocked"))}</p>` +
      `<p><b>${esc(t("map.progressDistricts"))}:</b> ` +
      `${liberatedDistrictCount(true)} / ${PRE_BANGKOK}<br>` +
      `<b>${esc(t("map.progressProvinces"))}:</b> ` +
      `${liberatedProvinceCount()} / 76</p>`;
  } else if (state === "locked") {
    html += `<p><span class="chip locked">${esc(t("map.locked"))}</span></p>` +
      `<p>${esc(t("province.lockedMsg"))}</p>` +
      `<p class="muted">${esc(t("map.frontline"))}: ` +
      p.neighbors.filter((nb) => !isProvinceLiberated(nb))
        .map((nb) => esc(BY_ID[nb].name_en)).join(", ") + `</p>`;
  }
  html += `<h3>${esc(t("province.selectDistrict"))}</h3>`;
  stages.forEach((s, idx) => {
    const done = isDistrictLiberated(pid, s.id);
    const playable = state === "frontline" || state === "liberated";
    const unlocked = playable && (idx === 0 || isDistrictLiberated(pid, stages[idx - 1].id));
    const chip = done ? `<span class="chip done">${esc(t("district.cleared"))}</span>`
      : s.is_boss ? `<span class="chip boss">${esc(t("district.bossStage"))}</span>`
      : `<span class="chip">${esc(t("district.tierEasy"))}–${esc(t("district.tierHard"))}</span>`;
    html += `<div class="stage-row ${done ? "done" : unlocked ? "" : "locked"}">` +
      `<div><div class="stage-name">${esc(s.name_en)} (${esc(s.name_th)})</div>` +
      `<div class="stage-meta">${s.tasks} ${esc(t("district.tasks"))} · ` +
      `${esc(t("district.tierEasy"))} ${s.tiers.easy} · ${esc(t("district.tierMedium"))} ${s.tiers.medium} · ${esc(t("district.tierHard"))} ${s.tiers.hard}</div></div>` +
      `<div>${chip}</div></div>`;
    if (unlocked && !done) {
      html += `<button class="btn primary" data-play="${s.id}" style="width:100%;margin-bottom:0.6rem">${esc(t("district.startBtn"))} — ${esc(s.name_en)}</button>`;
    }
  });
  // facts preview: first uncleared (or first) stage's facts
  const preview = stages.find((s) => !isDistrictLiberated(pid, s.id)) || stages[0];
  if (preview) {
    html += `<div class="fact-card"><b>${esc(t("district.didYouKnow"))} — ${esc(preview.name_en)}</b>` +
      preview.facts.map((f) => `<p>${esc(f[LANG] || f.en)}</p>`).join("") + `</div>`;
  }
  box.innerHTML = html;
  box.querySelectorAll("[data-play]").forEach((b) => {
    b.onclick = () => startStage(pid, b.dataset.play);
  });
}

/* ---------------- choose-province tab + path ---------------- */
// One entry point for choosing a province — from the map AND from the
// list. Same selection, same panel, same path, same map highlight.
function selectProvince(pid) {
  if (!BY_ID[pid]) return;
  selectedProvince = pid;
  renderPanel(pid);
  renderPathBox(pid);
  renderChooseList();
  if (mapScene) mapScene.drawMap();
}
function setPanelTab(tab) {
  panelTab = tab;
  $("tab-province").classList.toggle("active", tab === "province");
  $("tab-choose").classList.toggle("active", tab === "choose");
  $("view-province").classList.toggle("hidden", tab !== "province");
  $("view-choose").classList.toggle("hidden", tab !== "choose");
  if (tab === "choose") { renderPathBox(selectedProvince); renderChooseList(); }
}
function pathStepLabel(pid, path) {
  const p = BY_ID[pid];
  const done = isProvinceLiberated(pid);
  const isNext = path.mustClear.length > 0 && pid === path.mustClear[0];
  const cls = done ? "step-done" : isNext ? "step-next" : "";
  const mark = done ? ` ✓ ${esc(t("map.liberated"))}` : "";
  return `<li class="${cls}">${esc(provinceDisplayName(p))}${mark}</li>`;
}
function renderPathBox(pid) {
  const box = $("path-box");
  if (!box) return;
  if (!pid || !BY_ID[pid]) {
    box.innerHTML = `<div class="path-card"><b>${esc(t("panel.tabChoose"))}</b>` +
      `<p class="muted">${esc(t("map.frontline"))}</p></div>`;
    return;
  }
  const path = computePath(pid);
  const p = BY_ID[pid];
  let html = `<div class="path-card">`;
  if (path.kind === "here") {
    html += `<h3>${esc(t("choose.pathHere"))} — ${esc(provinceDisplayName(p))}</h3>`;
  } else if (path.kind === "unlock" || path.kind === "unlock-bangkok") {
    html += `<h3>${esc(t("choose.pathUnlockTitle"))} — ${esc(provinceDisplayName(p))}</h3>`;
    if (path.steps) {
      html += `<ol>${path.steps.map((id) => pathStepLabel(id, path)).join("")}</ol>`;
    }
    if (path.kind === "unlock-bangkok") {
      html += `<p>${esc(t("province.bangkokLocked"))}</p>` +
        `<p><b>${esc(t("choose.pathMustClear"))}:</b> ` +
        `${esc(t("map.progressProvinces"))} ${liberatedProvinceCount()} / 76 · ` +
        `${esc(t("map.progressDistricts"))} ${liberatedDistrictCount(true)} / ${PRE_BANGKOK}</p>`;
    } else if (path.mustClear.length) {
      html += `<p><b>${esc(t("choose.pathMustClear"))}:</b> ` +
        path.mustClear.map((id) => esc(BY_ID[id].name_en)).join(" → ") + `</p>`;
    }
  } else {
    html += `<h3>${esc(t("choose.pathTitle"))} — ${esc(provinceDisplayName(p))}</h3>`;
    if (path.steps && path.steps.length > 1) {
      html += `<ol>${path.steps.map((id) => pathStepLabel(id, path)).join("")}</ol>`;
    } else {
      html += `<p>${esc(t("choose.pathHere"))}</p>`;
    }
  }
  html += `<button class="btn small" id="path-view-btn">${esc(t("choose.viewProvince"))}</button></div>`;
  box.innerHTML = html;
  $("path-view-btn").onclick = () => setPanelTab("province");
}
function chooseRowLockReason(pid) {
  if (pid === "bangkok" && !isBangkokUnlocked()) return t("province.bangkokLocked");
  const blocker = nextBlocker(pid);
  return blocker ? `${t("choose.pathClearedFirst")}: ${BY_ID[blocker].name_en}` : "";
}
function renderChooseList() {
  const list = $("choose-list");
  if (!list || !save) return;
  const q = chooseQuery.trim().toLowerCase();
  const rows = PROVINCES.filter((p) => {
    const state = provinceState(p.id);
    if (chooseFilter === "playable" && !(state === "frontline" || state === "liberated")) return false;
    if (chooseFilter === "locked" && !(state === "locked" || state === "bangkok-locked")) return false;
    if (chooseFilter === "liberated" && state !== "liberated") return false;
    if (q) {
      const hay = `${p.name_en} ${p.name_th} ${p.name_my} ${p.region_name.en}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
  if (!rows.length) {
    list.innerHTML = `<p class="muted">${esc(t("choose.noResults"))}</p>`;
    return;
  }
  list.innerHTML = rows.map((p) => {
    const state = provinceState(p.id);
    const done = (save.liberated[p.id] || []).length;
    const total = (DISTRICTS[p.id] || []).length;
    const chipCls = state === "liberated" ? "done" : state === "frontline" ? "playable" : "locked";
    const chipTxt = state === "bangkok-locked" ? t("map.bangkok")
      : state === "frontline" ? t("choose.playable")
      : t(`map.${state}`);
    const here = save.position === p.id
      ? ` <span class="chip here">${esc(t("choose.youAreHere"))}</span>` : "";
    const reason = (state === "locked" || state === "bangkok-locked")
      ? `<span class="choose-meta">${esc(chooseRowLockReason(p.id))}</span>` : "";
    return `<button class="choose-row ${p.id === selectedProvince ? "selected" : ""} ${state === "locked" || state === "bangkok-locked" ? "locked-row" : ""}" data-prov="${p.id}">` +
      `<span><span class="choose-name">${esc(provinceDisplayName(p))}${here}</span>` +
      `<span class="choose-meta">${esc(p.region_name[LANG] || p.region_name.en)}</span>${reason}</span>` +
      `<span class="choose-right"><span class="chip ${chipCls}">${esc(chipTxt)}</span>` +
      `<span class="choose-prog">${done} / ${total}</span></span></button>`;
  }).join("");
  list.querySelectorAll("[data-prov]").forEach((b) => {
    b.onclick = () => selectProvince(b.dataset.prov);
  });
}

/* ---------------- achievements ---------------- */
const ACHIEVEMENTS = [
  { id: "recruit", need: () => liberatedProvinceCount() >= 1 },
  { id: "sergeant", need: () => liberatedProvinceCount() >= 5 },
  { id: "captain", need: () => liberatedProvinceCount() >= 15 },
  { id: "colonel", need: () => liberatedProvinceCount() >= 30 },
  { id: "general", need: () => liberatedProvinceCount() >= 60 },
  { id: "conqueror", need: () => liberatedProvinceCount() >= 77 },
  { id: "sharpshooter", need: () => save.bestStreak >= 10 },
  { id: "unstoppable", need: () => save.correct >= 100 },
  { id: "scholar", need: () => save.hintsUsed >= 10 },
  { id: "bossHunter", need: () => save.bossesBeaten >= 10 },
  { id: "starCollector", need: () => save.stars >= 25 },
];
function checkAchievements() {
  for (const a of ACHIEVEMENTS) {
    if (!save.achievements[a.id] && a.need()) {
      save.achievements[a.id] = true;
      toast(`★ ${t(`ach.${a.id}`)} — ${t(`ach.${a.id}.desc`)}`);
    }
  }
  persist();
}
function renderAchievements() {
  const list = $("ach-list");
  list.innerHTML = ACHIEVEMENTS.map((a) => {
    const got = !!save.achievements[a.id];
    return `<div class="ach-item ${got ? "earned" : "locked"}">` +
      `<b>${got ? "★ " : ""}${esc(t(`ach.${a.id}`))}</b>` +
      `<small>${esc(t(`ach.${a.id}.desc`))}</small><br>` +
      `<small>${got ? esc(t("ach.earned")) : esc(t("ach.locked"))}</small></div>`;
  }).join("");
}

/* ---------------- Phaser map ---------------- */
// Equirectangular projection (Thailand: lon 97.2–105.6, lat 5.6–20.5).
const LON0 = 97.0, LAT0 = 20.9, MAP_SCALE = 100;
const WORLD_W = 900, WORLD_H = 1580;
function project(lon, lat) {
  return [(lon - LON0) * MAP_SCALE, (LAT0 - lat) * MAP_SCALE];
}
function provincePoints(p) {
  return p.rings.map((ring) => ring.map(([lon, lat]) => {
    const [x, y] = project(lon, lat);
    return new Phaser.Geom.Point(x, y);
  }));
}

const STATE_COLORS = {
  liberated: 0x22c55e,
  frontline: 0xf59e0b,
  occupied: 0x7c3aed,
  locked: 0x475569,
  "bangkok-locked": 0x991b1b,
};
const STATE_FILL_ALPHA = { liberated: 0.95, frontline: 0.95, occupied: 0.85, locked: 0.7, "bangkok-locked": 0.9 };

class MapScene extends Phaser.Scene {
  constructor() { super("Map"); }
  create() {
    this.layer = this.add.container(0, 0);
    this.cameras.main.setBounds(0, 0, WORLD_W, WORLD_H);
    this.cameras.main.setBackgroundColor("#0f172a");
    // drag to pan (a drag must not count as a click on a province)
    this._dragged = false;
    this.input.on("pointerdown", (p) => { this._dragged = false; this._drag = { x: p.x, y: p.y }; });
    this.input.on("pointermove", (p) => {
      if (!this._drag) return;
      const dx = p.x - this._drag.x, dy = p.y - this._drag.y;
      if (Math.abs(dx) + Math.abs(dy) > 6) this._dragged = true;
      if (this._dragged) {
        this.cameras.main.scrollX -= dx / this.cameras.main.zoom;
        this.cameras.main.scrollY -= dy / this.cameras.main.zoom;
        this._drag.x = p.x; this._drag.y = p.y;
      }
      const tip = $("map-tip");
      if (this._hover) {
        tip.style.left = `${p.x + 14}px`;
        tip.style.top = `${p.y + 14}px`;
      }
    });
    this.input.on("pointerup", () => { this._drag = null; });
    this.input.on("wheel", (pointer, _objs, _dx, dy) => {
      const cam = this.cameras.main;
      const nz = Phaser.Math.Clamp(cam.zoom * (dy > 0 ? 0.9 : 1.1), 0.45, 2.4);
      cam.zoomTo(nz, 120);
    });
    this.drawMap();
    this.fitMap();
  }
  fitMap() {
    const el = $("map");
    const zoom = Math.min(el.clientWidth / WORLD_W, el.clientHeight / WORLD_H);
    this.cameras.main.setZoom(zoom);
    this.cameras.main.centerOn(WORLD_W / 2, WORLD_H / 2);
  }
  drawMap() {
    if (!this.layer) return;
    this.layer.removeAll(true);
    const g = this.add.graphics();
    this.layer.add(g);
    for (const p of PROVINCES) {
      const state = provinceState(p.id);
      const polys = provincePoints(p);
      g.fillStyle(STATE_COLORS[state], STATE_FILL_ALPHA[state]);
      g.lineStyle(1.5, 0x0f172a, 0.9);
      for (const pts of polys) {
        g.fillPoints(pts, true);
        g.strokePoints(pts, true);
      }
      // interactive hit area on the largest ring
      const main = polys.reduce((a, b) => (a.length >= b.length ? a : b));
      const poly = new Phaser.Geom.Polygon(main);
      const zone = this.add.zone(0, 0).setInteractive(poly, Phaser.Geom.Polygon.Contains);
      zone._provId = p.id;
      zone.on("pointerover", (ptr) => {
        this._hover = p.id;
        const tip = $("map-tip");
        tip.textContent = provinceDisplayName(p);
        tip.style.left = `${ptr.x + 14}px`;
        tip.style.top = `${ptr.y + 14}px`;
        tip.classList.remove("hidden");
      });
      zone.on("pointerout", () => {
        this._hover = null;
        $("map-tip").classList.add("hidden");
      });
      zone.on("pointerup", () => {
        if (this._dragged) return; // it was a pan, not a click
        selectProvince(p.id);
      });
      this.layer.add(zone);
      // markers at centroid
      const [cx, cy] = project(p.centroid[0], p.centroid[1]);
      if (state === "liberated") {
        this.drawThaiFlag(cx, cy);
      } else if (state === "frontline" || p.id === "bangkok") {
        this.drawUfo(cx, cy, p.id === "bangkok" ? 1.6 : 1);
      }
      if (p.id === selectedProvince) {
        g.lineStyle(3, 0xffffff, 1);
        for (const pts of polys) g.strokePoints(pts, true);
      }
    }
    // highlighted route to the selected province (same path as the
    // Choose tab shows): numbered steps through province centroids.
    if (selectedProvince && save) {
      const path = computePath(selectedProvince);
      const steps = path && path.steps ? path.steps : [];
      if (steps.length > 1) {
        const pts = steps.map((id) => {
          const [x, y] = project(BY_ID[id].centroid[0], BY_ID[id].centroid[1]);
          return [x, y];
        });
        g.lineStyle(4, 0xfacc15, 0.95);
        g.beginPath();
        g.moveTo(pts[0][0], pts[0][1]);
        for (let i = 1; i < pts.length; i++) g.lineTo(pts[i][0], pts[i][1]);
        g.strokePath();
        steps.forEach(([x, y], i) => {
          const num = this.add.text(x, y, String(i + 1), {
            fontSize: "15px", fontStyle: "bold", color: "#0f172a",
            backgroundColor: "#facc15", padding: { x: 6, y: 3 },
          }).setOrigin(0.5);
          this.layer.add(num);
        });
      }
    }
    // character token at current position
    const pos = BY_ID[save.position] || BY_ID[START_PROVINCE];
    const [px, py] = project(pos.centroid[0], pos.centroid[1]);
    this.drawCharacter(px, py - 14);
    const label = this.add.text(px, py - 34, `Commander ${save.name}`, {
      fontSize: "13px", color: "#ffffff", backgroundColor: "rgba(15,23,42,0.85)",
      padding: { x: 6, y: 3 },
    }).setOrigin(0.5);
    this.layer.add(label);
  }
  drawThaiFlag(cx, cy) {
    const w = 26, h = 17, u = h / 6;
    const stripes = [
      [0xa51931, u], [0xf4f5f8, u], [0x2d2a4a, 2 * u], [0xf4f5f8, u], [0xa51931, u],
    ];
    const g = this.add.graphics();
    g.lineStyle(1.5, 0x0f172a, 1);
    g.beginPath(); g.moveTo(cx, cy - h - 8); g.lineTo(cx, cy + 6); g.strokePath();
    let y = cy - h;
    for (const [color, hh] of stripes) {
      g.fillStyle(color, 1);
      g.fillRect(cx, y, w, hh);
      y += hh;
    }
    g.strokeRect(cx, cy - h, w, h);
    this.layer.add(g);
  }
  drawUfo(cx, cy, scale = 1) {
    const g = this.add.graphics();
    g.fillStyle(0x4ade80, 1);
    g.fillEllipse(cx, cy, 30 * scale, 11 * scale);
    g.fillStyle(0xa5f3fc, 1);
    g.fillEllipse(cx, cy - 5 * scale, 14 * scale, 10 * scale);
    g.lineStyle(1.5, 0x166534, 1);
    g.strokeEllipse(cx, cy, 30 * scale, 11 * scale);
    this.layer.add(g);
  }
  drawCharacter(cx, cy) {
    const g = this.add.graphics();
    g.fillStyle(0xfbbf24, 1); // head
    g.fillCircle(cx, cy - 8, 8);
    g.fillStyle(0x2563eb, 1); // body
    g.fillRoundedRect(cx - 8, cy, 16, 18, 4);
    g.fillStyle(0x1e293b, 1); // eyes
    g.fillCircle(cx - 3, cy - 9, 1.4);
    g.fillCircle(cx + 3, cy - 9, 1.4);
    this.layer.add(g);
  }
}

function initMap() {
  const config = {
    type: Phaser.AUTO,
    parent: "map",
    width: $("map").clientWidth || 800,
    height: $("map").clientHeight || 600,
    backgroundColor: "#0f172a",
    scene: MapScene,
    scale: { mode: Phaser.Scale.RESIZE, autoCenter: Phaser.Scale.CENTER_BOTH },
  };
  const game = new Phaser.Game(config);
  game.events.once("ready", () => { mapScene = game.scene.getScene("Map"); });
  window.addEventListener("resize", () => { if (mapScene) mapScene.fitMap(); });
}

/* ---------------- API ---------------- */
async function api(path, method = "GET", body = null) {
  const res = await fetch(path, {
    method,
    headers: body ? { "Content-Type": "application/json" } : {},
    body: body ? JSON.stringify(body) : null,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || `HTTP ${res.status}`);
  }
  return res.json();
}

/* ---------------- play flow ---------------- */
function stageTasks(stage) {
  const tasks = [];
  for (const [tier, count] of Object.entries(stage.tiers)) {
    for (let i = 0; i < count; i++) tasks.push(tier);
  }
  return tasks; // easy first, then medium, then hard
}
function startStage(provId, stageId) {
  const stage = (DISTRICTS[provId] || []).find((s) => s.id === stageId);
  if (!stage) return;
  if (provinceState(provId) === "locked" || provinceState(provId) === "bangkok-locked") {
    toast(t("province.lockedMsg"));
    return;
  }
  play = {
    provId, stage,
    tasks: stageTasks(stage),
    idx: 0, problem: null, problemId: null, currentTier: null,
    submitting: false, // in-flight guard: one submit per problem (see submitAttempt)
  };
  $("practice-title").textContent =
    `${BY_ID[provId].name_en} — ${stage.name_en} (${stage.name_th})` +
    (stage.is_boss ? ` · ${t("district.bossStage")}` : "");
  $("boss-bar").classList.toggle("hidden", !stage.is_boss);
  const fact = stage.facts[Math.floor(Math.random() * stage.facts.length)];
  $("practice-fact").innerHTML =
    `<b>${esc(t("district.didYouKnow"))}</b><p>${esc(fact[LANG] || fact.en)}</p>`;
  $("practice-result").classList.remove("show");
  $("practice-result").innerHTML = "";
  $("practice").classList.remove("hidden");
  nextTask();
}
async function nextTask() {
  if (!play) return;
  if (play.idx >= play.tasks.length) { endStage(true); return; }
  // New problem: the previous problem's submit lock is released here only.
  play.submitting = false;
  play.problem = null;
  play.problemId = null;
  const tier = play.provId === "bangkok" ? "bangkok"
    : play.tasks[play.idx] === "hard" && play.stage.is_boss ? "hard"
    : play.tasks[play.idx];
  play.currentTier = tier;
  $("task-line").textContent = `${t("play.taskOf")} ${play.idx + 1} / ${play.tasks.length}` +
    ` · ${t(`district.tier${tier === "bangkok" ? "Hard" : tier[0].toUpperCase() + tier.slice(1)}`)}`;
  $("practice-hearts").textContent = `♥ ${save.hearts}/${MAX_HEARTS}`;
  $("problem-text").textContent = "…";
  $("attempt").value = "";
  $("attempt").disabled = false;
  $("diagnose-btn").disabled = false;
  updateBossBar();
  try {
    const p = await api("/api/generate", "POST", { tier });
    play.problem = p.problem;
    play.problemId = p.problem_id || null;
    $("problem-text").textContent = prettyProblem(p.problem);
  } catch (e) {
    $("problem-text").textContent = t("common.error");
  }
  renderHUD();
}
function prettyProblem(problem) {
  return problem
    .replace(/\^3/g, "³").replace(/\^2/g, "²")
    .replace(/\*/g, "·");
}
function updateBossBar() {
  if (!play || !play.stage.is_boss) return;
  const remaining = play.tasks.length - play.idx;
  $("boss-fill").style.width = `${(remaining / play.tasks.length) * 100}%`;
}
async function submitAttempt() {
  if (!play || !play.problem) return;
  // Double-submit guard: the Diagnose button is disabled on submit, but
  // the Enter keydown handler bypasses it, so a second Enter while the
  // first diagnosis is still in flight used to re-score the same problem
  // (+10 coins and +1 task index twice). Ignore any further submit for
  // this problem until nextTask() loads the next one.
  if (play.submitting) return;
  const attempt = $("attempt").value.trim();
  if (!attempt) return;
  play.submitting = true;
  $("diagnose-btn").disabled = true;
  $("attempt").disabled = true;
  let result;
  try {
    result = await api("/api/diagnose", "POST", {
      problem: play.problem, attempt,
      problem_id: play.problemId || undefined,
    });
  } catch (e) {
    toast(t("common.error"));
    play.submitting = false;
    $("attempt").disabled = false;
    $("diagnose-btn").disabled = false;
    return;
  }
  // Server-side backstop: a replayed submission for an already-scored
  // problem instance comes back flagged duplicate — never award it twice.
  if (result.duplicate) return;
  const box = $("practice-result");
  box.classList.add("show");
  if (result.is_correct) {
    save.correct += 1;
    save.streak += 1;
    save.bestStreak = Math.max(save.bestStreak, save.streak);
    save.coins += 10;
    let bonus = "";
    if (save.streak > 0 && save.streak % 5 === 0) {
      save.stars += 1;
      save.coins += 25;
      bonus = " — 5-streak bonus: +25 coins and 1 star!";
    }
    const hr = streakHeartReward();
    if (hr.granted) bonus += ` ${t("play.streakHeart")}`;
    else if (hr.full) bonus += ` ${t("shop.heartsFull")}`;
    box.innerHTML = `<div class="celebrate">${esc(t("play.correct"))}</div>` +
      `<p class="center">+10 coins${esc(bonus)}</p>` +
      `<div class="big">${esc(result.correct_factorization)}</div>`;
    checkAchievements();
    persist();
    renderHUD();
    updateBossBar();
    play.idx += 1;
    setTimeout(() => {
      if (play) {
        box.classList.remove("show");
        box.innerHTML = "";
        nextTask();
      }
    }, 1400);
    return;
  }
  save.hearts = Math.max(0, save.hearts - 1);
  save.streak = 0;
  persist();
  renderHUD();
  $("practice-hearts").textContent = `♥ ${save.hearts}/${MAX_HEARTS}`;
  const over = save.hearts === 0;
  box.innerHTML =
    `<span class="chip bad">${esc(t("play.notQuite"))} — ${esc(result.misconception_label || "")}</span>` +
    `<p>${esc(result.explanation)}</p>` +
    `<p class="muted">${esc(t("play.yourExpansion"))}: <code>${esc(result.student_expanded)}</code><br>` +
    `${esc(t("play.originalExpansion"))}: <code>${esc(result.problem_expanded)}</code></p>` +
    `<button id="hint-btn" class="btn ghost">${esc(t("play.hintBtn"))}</button> ` +
    `<button id="answer-btn" class="btn ghost">${esc(t("play.answerBtn"))}</button>` +
    `<div id="hint-box" class="hint-box hidden"><b>${esc(t("play.hintTitle"))}:</b> ${esc(result.hint)}</div>` +
    `<div id="answer-box" class="hidden"><div class="big">${esc(result.correct_factorization)}</div></div>` +
    (over ? `<p class="center"><b>${esc(t("gameover.title"))}</b></p>` : "");
  $("hint-btn").onclick = () => {
    $("hint-box").classList.remove("hidden");
    save.hintsUsed += 1;
    checkAchievements();
  };
  $("answer-btn").onclick = () => $("answer-box").classList.remove("hidden");
  // Wrong answer: the player may retry this same problem, so release the
  // submit lock. (A correct answer keeps it locked until nextTask.)
  play.submitting = false;
  $("attempt").disabled = false;
  $("diagnose-btn").disabled = false;
  if (over) {
    setTimeout(() => {
      if (play && save.hearts === 0) {
        $("practice").classList.add("hidden");
        $("milestone-btn").disabled = save.milestones.length === 0;
        $("gameover-modal").classList.remove("hidden");
      }
    }, 1200);
  }
}
function endStage(cleared) {
  if (!play) return;
  const { provId, stage } = play;
  play = null;
  $("practice").classList.add("hidden");
  if (!cleared) return;
  if (!save.liberated[provId]) save.liberated[provId] = [];
  if (!save.liberated[provId].includes(stage.id)) {
    save.liberated[provId].push(stage.id);
  }
  if (stage.is_boss) save.bossesBeaten += 1;
  save.position = provId;
  let provinceDone = false;
  if (save.liberated[provId].length >= (DISTRICTS[provId] || []).length) {
    provinceDone = true;
    save.milestones.push(snapshotSave(BY_ID[provId].name_en));
    if (save.milestones.length > 5) save.milestones.shift();
  }
  checkAchievements();
  persist();
  renderHUD();
  renderProgress();
  renderPanel(provId);
  renderPathBox(provId);
  renderChooseList();
  if (mapScene) mapScene.drawMap();
  if (provinceDone) {
    $("milestone-saved").textContent = `${t("milestone.saved")} — ${BY_ID[provId].name_en}`;
    $("liberated-modal").classList.remove("hidden");
    if (provId === "bangkok") {
      toast(`★ ${t("ach.conqueror")} — ${t("rank.conqueror")}!`);
    }
  } else {
    toast(`${stage.name_en}: ${t("district.cleared")}`);
  }
}

/* ---------------- modals / intro ---------------- */
function openOverlay(id) { $(id).classList.remove("hidden"); }
function closeOverlay(id) { $(id).classList.add("hidden"); }
document.querySelectorAll("[data-close]").forEach((b) => {
  b.onclick = () => closeOverlay(b.dataset.close);
});
$("ach-btn").onclick = () => { renderAchievements(); openOverlay("ach-modal"); };
$("about-btn").onclick = () => openOverlay("about-modal");
$("reset-btn").onclick = () => {
  if (confirm(t("save.resetConfirm"))) {
    localStorage.removeItem(SAVE_KEY);
    location.reload();
  }
};
$("diagnose-btn").onclick = submitAttempt;
// The button is disabled while a diagnosis is in flight, but a keydown
// listener is not blocked by that — submitAttempt's own guard is the
// authority, this check just avoids a pointless call.
$("attempt").addEventListener("keydown", (e) => { if (e.key === "Enter" && !$("diagnose-btn").disabled) submitAttempt(); });
$("new-problem-btn").onclick = () => { if (play && !play.submitting) nextTask(); };
$("practice-quit").onclick = () => {
  play = null;
  closeOverlay("practice");
  renderHUD();
};
$("milestone-btn").onclick = () => {
  const m = save.milestones[save.milestones.length - 1];
  if (!m) return;
  const keepMilestones = save.milestones;
  save = JSON.parse(JSON.stringify(m.save));
  save.milestones = keepMilestones;
  play = null;
  persist();
  closeOverlay("gameover-modal");
  renderHUD();
  renderProgress();
  renderPanelEmpty();
  renderPathBox(selectedProvince);
  renderChooseList();
  if (mapScene) mapScene.drawMap();
  toast(`${t("milestone.saved")} — ${m.label}`);
};
$("restart-district-btn").onclick = () => {
  closeOverlay("gameover-modal");
  if (!play) return;
  // Fresh attempt at the district: hearts refill to 3 (the shop and the
  // 10-streak reward are how you top up before running out).
  save.hearts = 3;
  play.idx = 0;
  persist();
  renderHUD();
  $("practice").classList.remove("hidden");
  nextTask();
};
document.querySelectorAll(".buy-heart-btn").forEach((b) => { b.onclick = buyHeart; });

const CHARACTERS = [
  { id: "aria", color: "#7c3aed" },
  { id: "boon", color: "#2563eb" },
  { id: "chai", color: "#16a34a" },
  { id: "dao", color: "#d97706" },
];
let pickedChar = "aria";
function renderCharPick() {
  const wrap = $("char-pick");
  wrap.innerHTML = "";
  for (const c of CHARACTERS) {
    const b = document.createElement("button");
    b.className = "char-pick" + (c.id === pickedChar ? " selected" : "");
    b.innerHTML = `<span class="char-token" style="background:${c.color}">${esc(t(`char.${c.id}`)[0])}</span><small>${esc(t(`char.${c.id}`))}</small>`;
    b.onclick = () => { pickedChar = c.id; renderCharPick(); };
    wrap.appendChild(b);
  }
}
function showIntro() {
  const existing = loadSave();
  if (existing) {
    save = existing;
    $("continue-btn").classList.remove("hidden");
    $("player-name").value = existing.name;
    pickedChar = existing.char || "aria";
  }
  renderCharPick();
  buildLangSwitch("intro-lang");
  buildLangSwitch("hud-lang");
  applyI18n();
}
$("start-btn").onclick = () => {
  const name = $("player-name").value.trim();
  if (!name) { $("player-name").focus(); return; }
  save = defaultSave(name, pickedChar);
  persist();
  enterGame();
};
$("continue-btn").onclick = () => {
  save = loadSave() || defaultSave($("player-name").value.trim() || "Player", pickedChar);
  enterGame();
};
function enterGame() {
  $("intro").classList.add("hidden");
  $("hud").classList.remove("hidden");
  $("main").classList.remove("hidden");
  $("tab-province").onclick = () => setPanelTab("province");
  $("tab-choose").onclick = () => setPanelTab("choose");
  $("choose-search").oninput = (e) => { chooseQuery = e.target.value; renderChooseList(); };
  document.querySelectorAll(".choose-filter").forEach((b) => {
    b.onclick = () => {
      chooseFilter = b.dataset.filter;
      document.querySelectorAll(".choose-filter").forEach((x) =>
        x.classList.toggle("active", x === b));
      renderChooseList();
    };
  });
  applyI18n();
  renderPanelEmpty();
  renderPathBox(null);
  renderChooseList();
  initMap();
}

/* ---------------- boot ---------------- */
async function boot() {
  try {
    const [provs, dists, i18n] = await Promise.all([
      fetch("/static/data/provinces.json").then((r) => r.json()),
      fetch("/static/data/districts.json").then((r) => r.json()),
      fetch("/static/data/i18n.json").then((r) => r.json()),
    ]);
    PROVINCES = provs;
    DISTRICTS = dists;
    I18N = i18n;
    BY_ID = Object.fromEntries(PROVINCES.map((p) => [p.id, p]));
    TOTAL_PLAYABLE = Object.values(DISTRICTS).reduce((n, v) => n + v.length, 0);
    PRE_BANGKOK = TOTAL_PLAYABLE - (DISTRICTS.bangkok || []).length;
    if (!I18N[LANG]) LANG = "en";
    showIntro();
  } catch (e) {
    document.body.innerHTML = `<div style="color:#fff;padding:2rem;font-family:system-ui">` +
      `<h1>Factor Tutor</h1><p>Could not load game data. Is the backend running?<br>` +
      `<code>PYTHONPATH=src .venv/bin/python -m uvicorn factortutor.app:app --reload</code></p></div>`;
  }
}
boot();
