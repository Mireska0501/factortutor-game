"""Data-integrity tests for the FactorTutor game data.

Verifies the real geography: 77 provinces, adjacency from real shared
borders (symmetric and connected from Phuket), playable districts with
facts in all 3 languages, and the Bangkok unlock condition.
"""

import json
from collections import deque
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "frontend" / "data"

PROVINCES = json.loads((DATA / "provinces.json").read_text(encoding="utf-8"))
DISTRICTS = json.loads((DATA / "districts.json").read_text(encoding="utf-8"))
I18N = json.loads((DATA / "i18n.json").read_text(encoding="utf-8"))
BY_ID = {p["id"]: p for p in PROVINCES}


def test_77_provinces():
    assert len(PROVINCES) == 77
    ids = {p["id"] for p in PROVINCES}
    assert "bangkok" in ids and "phuket" in ids
    assert len(ids) == 77  # unique ids


def test_province_names_in_english_and_thai():
    for p in PROVINCES:
        assert p["name_en"].strip()
        assert p["name_th"].strip()
        assert p["name_my"].strip()
        assert p["code"] and isinstance(p["code"], int)
        assert p["region"] in {"North", "Northeast", "Central", "East", "West", "South"}


def test_district_counts_sum_to_928():
    assert sum(p["district_count"] for p in PROVINCES) == 928


def test_adjacency_symmetric():
    for p in PROVINCES:
        for nb in p["neighbors"]:
            assert nb in BY_ID, f"unknown neighbour {nb} of {p['id']}"
            assert p["id"] in BY_ID[nb]["neighbors"], (
                f"asymmetric adjacency: {p['id']} -> {nb} but not back"
            )


def test_adjacency_connected_from_phuket():
    seen = {"phuket"}
    queue = deque(["phuket"])
    while queue:
        cur = queue.popleft()
        for nb in BY_ID[cur]["neighbors"]:
            if nb not in seen:
                seen.add(nb)
                queue.append(nb)
    assert seen == set(BY_ID), f"unreachable from Phuket: {set(BY_ID) - seen}"


def test_phuket_only_borders_phang_nga():
    assert BY_ID["phuket"]["neighbors"] == ["phang-nga"]


def test_bangkok_neighbors():
    assert set(BY_ID["bangkok"]["neighbors"]) == {
        "chachoengsao", "nakhon-pathom", "nonthaburi",
        "pathum-thani", "samut-prakan", "samut-sakhon",
    }


def test_polygons_have_real_coordinates():
    for p in PROVINCES:
        assert p["rings"], f"{p['id']} has no rings"
        pts = [pt for ring in p["rings"] for pt in ring]
        assert len(pts) >= 10, f"{p['id']} polygon too small"
        lons = [pt[0] for pt in pts]
        lats = [pt[1] for pt in pts]
        assert 97.0 <= min(lons) <= max(lons) <= 106.0
        assert 5.0 <= min(lats) <= max(lats) <= 21.0
        cx, cy = p["centroid"]
        assert min(lons) <= cx <= max(lons)
        assert min(lats) <= cy <= max(lats)


def test_playable_district_totals():
    total = sum(len(v) for v in DISTRICTS.values())
    assert total == 233
    assert sum(len(v) for k, v in DISTRICTS.items() if k != "bangkok") == 229
    assert len(DISTRICTS["bangkok"]) == 4


def test_every_province_has_playable_districts():
    for p in PROVINCES:
        stages = DISTRICTS[p["id"]]
        assert 3 <= len(stages) <= 4, f"{p['id']} has {len(stages)} stages"
        bosses = [s for s in stages if s["is_boss"]]
        assert len(bosses) == 1, f"{p['id']} must have exactly one boss stage"
        assert bosses[0] is stages[-1], f"{p['id']} boss must be the last stage"


def test_district_tasks_and_tiers():
    for pid, stages in DISTRICTS.items():
        for s in stages:
            assert 5 <= s["tasks"] <= 10, f"{pid}/{s['name_en']} tasks={s['tasks']}"
            assert sum(s["tiers"].values()) == s["tasks"]
            assert set(s["tiers"]) == {"easy", "medium", "hard"}
            assert all(v >= 1 for v in s["tiers"].values())


def test_district_names_real():
    for pid, stages in DISTRICTS.items():
        for s in stages:
            assert s["name_en"].strip()
            assert s["name_th"].strip()
            assert s["id"].startswith(pid + "-")


def test_every_stage_has_facts_in_all_languages():
    for pid, stages in DISTRICTS.items():
        for s in stages:
            assert 1 <= len(s["facts"]) <= 3, f"{pid}/{s['name_en']}"
            for f in s["facts"]:
                assert set(f) == {"en", "th", "my"}, f"{pid}/{s['name_en']}: {f}"
                for lang in ("en", "th", "my"):
                    assert f[lang].strip(), f"{pid}/{s['name_en']} empty {lang} fact"


def test_every_province_has_a_fact():
    for p in PROVINCES:
        assert p["fact"]["en"].strip()
        assert p["fact"]["th"].strip()
        assert p["fact"]["my"].strip()


def test_bangkok_unlock_condition():
    """Bangkok opens only when all 229 non-Bangkok stages are cleared."""
    from factortutor.app import PRE_BANGKOK_PLAYABLE

    assert PRE_BANGKOK_PLAYABLE == 229
    # 76 other provinces must be fully liberated first.
    assert len(PROVINCES) - 1 == 76


def test_i18n_key_parity():
    keys_en = set(I18N["en"])
    assert len(keys_en) >= 60
    for lang in ("my", "th"):
        missing = keys_en - set(I18N[lang])
        extra = set(I18N[lang]) - keys_en
        assert not missing, f"{lang} missing keys: {sorted(missing)}"
        assert not extra, f"{lang} extra keys: {sorted(extra)}"


def test_start_village_is_in_phuket():
    stages = DISTRICTS["phuket"]
    assert stages[0]["name_en"] in {"Kathu", "Thalang", "Mueang Phuket"}
