# Factor Tutor — Liberate Thailand with Math

An alien-invasion educational game: aliens have occupied Thailand's 77
provinces. You are an ordinary student from a tiny village in Phuket.
Your weapon is mathematics — solve polynomial factorizations, level up,
and liberate every province. Bangkok, the final alien stronghold, opens
only after every district in all 76 other provinces is liberated.

Factor Tutor is the playable version of a KMUTT M.Eng. thesis: an adaptive
tutoring system for polynomial factorization using symbolic analysis and
misconception diagnosis (Khaung & Dejdumrong, IV 2026).

## How to run

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
PYTHONPATH=src .venv/bin/python -m uvicorn factortutor.app:app --reload
```

Then open http://127.0.0.1:8000/ and press **Start your journey**.

No secrets, no API keys, no network calls: everything runs locally.
Your progress is saved in the browser's localStorage.

## The game

- **Real map of Thailand** — all 77 provinces drawn from simplified
  [geoBoundaries](https://www.geoboundaries.org/) THA ADM1 polygons, in
  their true geographic positions with real boundaries and coastline.
  Adjacency is computed from real shared borders: you can only advance
  into a province bordering one you have already liberated. No skipping.
  (Phuket joins Phang Nga across the ~450 m strait.)
- **233 playable district stages** (229 outside Bangkok + 4 in Bangkok).
  Each province's stages are its real districts (amphoe/khet, Thai +
  English names), ordered easy → high by city size (district area),
  with Easy/Medium/Hard tiers and 5–10 tasks each. The capital district
  (Mueang) is the boss stage that liberates the province. Chiang Mai has
  a 4th stage because it is the largest northern province.
- **Auto-generated problems** — every problem is generated fresh with
  random coefficients for its tier (Easy: small monic quadratics;
  Medium: mixed signs, difference of squares, common factor; Hard:
  non-monic, perfect squares, larger coefficients; Bangkok: cubic
  three-factor problems). Answers are computed at generation time and
  verified by SymPy expansion, so diagnosis always works.
- **Diagnosis** — wrong attempts are diagnosed into 6 misconception
  types (sign error, wrong factor pair, GCF missed, difference of
  squares, incomplete factorization, not equivalent) with Socratic hints.
- **Geography teaching** — every playable district has a "Did you know?"
  card with 1–3 short facts (landmark, nature, food, festival) in
  English, Myanmar and Thai. 81 of the 233 stages have a district-specific
  fact; the rest use their province's fact plus a generated geographic
  fact (district count + region, built from the real data).
- **Systems** — hearts, coins (+10 correct, +25 and +1 star on a
  5-streak), stars, combo, level-ups, ranks (Ordinary Student → Recruit
  → Sergeant → Captain → Colonel → General → Hero → Conqueror),
  11 achievements, and milestones: liberating a province saves a
  checkpoint; running out of hearts offers "Continue from last
  milestone" — liberated provinces stay liberated.
- **Heart economy** — hearts start at 3 and are capped at 5 (shown as
  ♥ 3/5). Buy a heart anytime for 50 coins with the "Buy heart
  (50 coins)" button in the HUD or the practice screen; every 10
  correct answers in a row grants +1 heart ("10-streak! +1 heart").
  Buying or earning a heart at 5 hearts shows "Hearts full (5/5)".
  Hearts are a persistent resource shared across stages (they are part
  of the save and of milestone snapshots); running out of hearts and
  choosing "Restart this district" refills them to 3 for a fresh
  attempt. The rules live in `src/factortutor/economy.py` and are
  mirrored exactly in `frontend/js/game.js`.
- **Languages** — English is the base language, with a switcher for
  English / Myanmar (Burmese) / Thai everywhere (123 UI strings each).

## Project structure

```
factortutor-game/
├── src/factortutor/
│   ├── core.py        # SymPy diagnosis engine (from polynomial-factorization-tutor)
│   ├── generator.py   # auto-generated problems per tier
│   ├── economy.py     # heart-economy rules (buy 50 coins, 10-streak, cap 5)
│   └── app.py         # FastAPI backend + static frontend
├── frontend/
│   ├── index.html     # game shell (intro, HUD, map, panels, modals)
│   ├── css/style.css
│   ├── js/game.js     # Phaser 3 map + game logic + localStorage save
│   ├── vendor/phaser.min.js   # Phaser 3.80.1 (MIT), vendored for offline play
│   └── data/
│       ├── provinces.json     # 77 provinces: names, regions, neighbours, simplified polygons
│       ├── districts.json     # 233 playable district stages + facts
│       └── i18n.json          # UI strings (en / my / th)
├── scripts/
│   ├── build_data.py  # GeoJSON -> provinces.json + districts.json (reproducible)
│   ├── fact_bank.py   # geography facts (en / th / my)
│   └── headless-harness.js  # Node harness: frontend state machine (run with `node`)
└── tests/             # pytest: generator, diagnosis, data integrity, API, economy
```

## Rebuilding the data

```bash
# downloads geoBoundaries THA ADM1/ADM2 + thailand-geography-json into /tmp
.venv/bin/pip install shapely   # build-time only
.venv/bin/python scripts/build_data.py
```

## Tests

```bash
.venv/bin/python -m pytest tests/ -q
```

## Honest limits

- **Demo, not a certified educational product.** The diagnosis engine is
  the thesis core, but the game wrapper (ranks, coins, milestones) is new
  and has not been evaluated with students.
- **Geography facts are teaching aids**, written from general knowledge
  of Thai geography. The generated facts (district count, region,
  neighbours) are computed from the real data and are accurate; the
  curated landmark/food/festival facts were not individually checked
  against a published source. If a fact is wrong, edit
  `scripts/fact_bank.py` and rebuild.
- **District size is approximated by district area** (from ADM2
  polygons), used to order stages easy → high. Area is a rough proxy for
  city size, not a population ranking.
- **Famous districts are swapped in** as playable stages when a province
  has one in the fact bank, so famous places are playable even when they
  are not among the largest districts by area.
- **Progress is stored in the browser only** (localStorage). Clearing
  browser data erases the save. There is no account, no server-side save.
- The frontend was verified by automated tests, API smoke tests and
  syntax checks; it has not yet had a full human playthrough in a
  browser.

## Credits

- Map polygons: [geoBoundaries](https://www.geoboundaries.org/) THA ADM1,
  OpenStreetMap contributors (ODbL 1.0).
- Province/district names (English + Thai): 
  [thailand-geography-json](https://github.com/thailand-geography-data/thailand-geography-json)
  (MIT).
- District areas: geoBoundaries THA ADM2.
- Game engine: [Phaser 3](https://phaser.io/) (MIT), vendored.
- Diagnosis engine: from
  [polynomial-factorization-tutor](https://github.com/Mireska0501/polynomial-factorization-tutor)
  (thesis core, MIT).
- Thesis: Y. Khaung and N. Dejdumrong, "An Adaptive Tutoring System for
  Polynomial Factorization using Symbolic Analysis and Misconception
  Diagnosis", 30th International Conference on Information Visualisation
  (IV 2026), pp. 249–254.

## License

MIT — Copyright (c) 2026 Ye Khaung. See `LICENSE`.
