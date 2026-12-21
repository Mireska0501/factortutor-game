"""Build FactorTutor game data from real geography sources.

Sources (all open data, credited in the README and in-game):
- geoBoundaries THA ADM1 (OpenStreetMap/Wambacher, ODbL 1.0):
  77 province polygons; adjacency is computed from REAL shared borders
  (minimum polygon distance < 0.01 degrees ~ 1.1 km, which also joins
  island Phuket to Phang Nga across the ~450 m strait).
- geoBoundaries THA ADM2: 928 district (amphoe/khet) polygons, used only
  for district areas (to order playable districts by city size) and
  cross-checking district counts.
- thailand-geography-json (MIT): province/district names in English and
  Thai, with DOPA province/district codes.

Outputs (written to ../frontend/data/):
- provinces.json: id, codes, names (en/th/my), region, district_count,
  centroid, simplified polygon rings, neighbour ids.
- districts.json: playable district stages per province with names,
  boss flag, task counts, tier splits and "Did you know?" facts.

Run:  python scripts/build_data.py
Requires: shapely (build-time only).
"""

from __future__ import annotations

import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

from shapely.geometry import shape
from shapely.strtree import STRtree

ROOT = Path(__file__).resolve().parent.parent
DATA = Path("/tmp/factortutor-data")
OUT = ROOT / "frontend" / "data"

# ---------------------------------------------------------------------------
# Name / region tables
# ---------------------------------------------------------------------------

# geoBoundaries shapeName -> canonical English name (provinces.json spelling)
ALIASES = {"Phangnga": "Phang Nga", "Lopburi": "Lop Buri"}

# 6-region grouping (NESDC): North 9, Northeast 20, Central 22, East 7,
# West 5, South 14 = 77.
REGION_OF: dict[str, str] = {}
for _n in ["Chiang Mai", "Chiang Rai", "Lampang", "Lamphun", "Mae Hong Son",
           "Nan", "Phayao", "Phrae", "Uttaradit"]:
    REGION_OF[_n] = "North"
for _n in ["Amnat Charoen", "Bueng Kan", "Buri Ram", "Chaiyaphum", "Kalasin",
           "Khon Kaen", "Loei", "Maha Sarakham", "Mukdahan", "Nakhon Phanom",
           "Nakhon Ratchasima", "Nong Bua Lam Phu", "Nong Khai", "Roi Et",
           "Sakon Nakhon", "Si Sa Ket", "Surin", "Ubon Ratchathani",
           "Udon Thani", "Yasothon"]:
    REGION_OF[_n] = "Northeast"
for _n in ["Ang Thong", "Bangkok", "Chai Nat", "Kamphaeng Phet", "Lop Buri",
           "Nakhon Nayok", "Nakhon Pathom", "Nakhon Sawan", "Nonthaburi",
           "Pathum Thani", "Phichit", "Phitsanulok", "Phetchabun",
           "Phra Nakhon Si Ayutthaya", "Samut Prakan", "Samut Sakhon",
           "Samut Songkhram", "Saraburi", "Sing Buri", "Sukhothai",
           "Suphan Buri", "Uthai Thani"]:
    REGION_OF[_n] = "Central"
for _n in ["Chachoengsao", "Chanthaburi", "Chon Buri", "Prachin Buri",
           "Rayong", "Sa Kaeo", "Trat"]:
    REGION_OF[_n] = "East"
for _n in ["Kanchanaburi", "Prachuap Khiri Khan", "Phetchaburi", "Ratchaburi",
           "Tak"]:
    REGION_OF[_n] = "West"
for _n in ["Chumphon", "Krabi", "Nakhon Si Thammarat", "Narathiwat", "Pattani",
           "Phang Nga", "Phatthalung", "Phuket", "Ranong", "Satun", "Songkhla",
           "Surat Thani", "Trang", "Yala"]:
    REGION_OF[_n] = "South"

REGION_NAME = {
    "North": {"en": "North", "th": "ภาคเหนือ", "my": "မြောက်ပိုင်း"},
    "Northeast": {"en": "Northeast", "th": "ภาคตะวันออกเฉียงเหนือ",
                  "my": "အရှေ့မြောက်ပိုင်း"},
    "Central": {"en": "Central", "th": "ภาคกลาง", "my": "အလယ်ပိုင်း"},
    "East": {"en": "East", "th": "ภาคตะวันออก", "my": "အရှေ့ပိုင်း"},
    "West": {"en": "West", "th": "ภาคตะวันตก", "my": "အနောက်ပိုင်း"},
    "South": {"en": "South", "th": "ภาคใต้", "my": "တောင်ပိုင်း"},
}

# Burmese transliterations of the 77 province names (proper nouns).
NAME_MY = {
    "Amnat Charoen": "အမ်နတ် ချာရိုအင်", "Ang Thong": "အန်ထောင်း",
    "Bangkok": "ဘန်ကောက်", "Bueng Kan": "ဘွန်းကန်",
    "Buri Ram": "ဘူရီရမ်", "Chachoengsao": "ချာချောင်းဆောင်",
    "Chai Nat": "ချိုင်နတ်", "Chaiyaphum": "ချိုင်းယာဖုမ်",
    "Chanthaburi": "ချန်ထဘူရီ", "Chiang Mai": "ချင်းမိုင်",
    "Chiang Rai": "ချင်းရိုင်", "Chon Buri": "ချွန်ဘူရီ",
    "Chumphon": "ချွန်ဖွန်", "Kalasin": "ကာလစင်",
    "Kamphaeng Phet": "ကမ်ဖန်ဖတ်", "Kanchanaburi": "ကန်ချနဘူရီ",
    "Khon Kaen": "ခွန်ကန်", "Krabi": "ကရာဘီ",
    "Lampang": "လမ်ပန်း", "Lamphun": "လမ်ဖွန်း",
    "Loei": "လွေ", "Lop Buri": "လုပ်ဘူရီ",
    "Mae Hong Son": "မယ်ဟောင်ဆွန်", "Maha Sarakham": "မဟာ စရခမ်",
    "Mukdahan": "မုဒ်ဒဟန်", "Nakhon Nayok": "နခွန် နယုတ်",
    "Nakhon Pathom": "နခွန် ပထုံ", "Nakhon Phanom": "နခွန် ဖနွမ်",
    "Nakhon Ratchasima": "နခွန် ရာ့ချာစီမာ",
    "Nakhon Sawan": "နခွန် စဝမ်",
    "Nakhon Si Thammarat": "နခွန် စီထမ်မရတ်",
    "Nan": "နန်း", "Narathiwat": "နရာထီဝပ်",
    "Nong Bua Lam Phu": "နှောင်း ဘွာ လမ်ဖူ", "Nong Khai": "နှောင်းခိုင်",
    "Nonthaburi": "နွန်းထဘူရီ", "Pathum Thani": "ပထုန်ထာနီ",
    "Pattani": "ပတ္တာနီ", "Phang Nga": "ဖမ်းငါ",
    "Phatthalung": "ဖတ်ထလွမ်", "Phayao": "ဖရားရောင်",
    "Phetchabun": "ဖက်ချာဘွန်", "Phetchaburi": "ဖက်ချာဘူရီ",
    "Phichit": "ဖီချစ်", "Phitsanulok": "ဖစ်ဆာနုလုပ်",
    "Phra Nakhon Si Ayutthaya": "ဖရာ နခွန် စီ အယုဒ္ဓယ",
    "Phrae": "ဖရေး", "Phuket": "ဖူးခက်",
    "Prachin Buri": "ပရာကျင်း ဘူရီ",
    "Prachuap Khiri Khan": "ပရာချွပ် ခီရီခမ်",
    "Ranong": "ရနောင်း", "Ratchaburi": "ရာ့ချာဘူရီ",
    "Rayong": "ရယောင်း", "Roi Et": "ရွိုင်အက်",
    "Sa Kaeo": "ဆာကယ်", "Sakon Nakhon": "ဆာကွန် နခွန်",
    "Samut Prakan": "စမွတ် ပရာကန်", "Samut Sakhon": "စမွတ် စခွန်",
    "Samut Songkhram": "စမွတ် စွန်ခရမ်", "Saraburi": "စရာဘူရီ",
    "Satun": "စတူးန်", "Si Sa Ket": "စီစကက်",
    "Sing Buri": "စင်ဘူရီ", "Songkhla": "စွန်ခလာ",
    "Sukhothai": "စူခိုထိုင်း", "Suphan Buri": "စူဖန်ဘူရီ",
    "Surat Thani": "စူရတ် ထာနီ", "Surin": "စူရင်း",
    "Tak": "တက်", "Trang": "ထရင်္ဂါ",
    "Trat": "ထရတ်", "Ubon Ratchathani": "အူဘွန် ရာ့ချာထာနီ",
    "Udon Thani": "အူဒွန် ထာနီ", "Uthai Thani": "အူထိုင်းထာနီ",
    "Uttaradit": "အွတ်တရာဒစ်", "Yala": "ယလာ",
    "Yasothon": "ယစိုးထွန်",
}

# Chiang Mai gets a 4th playable district (largest/most famous province in
# the North); this makes the pre-Bangkok total 229 playable districts.
EXTRA_DISTRICT_PROVINCE = "Chiang Mai"

ADJACENCY_THRESHOLD_DEG = 0.01  # ~1.1 km; joins Phuket-Phang Nga (0.0041)
# but not Bangkok-Nakhon Nayok (0.0150) or Samut Prakan-Samut Sakhon (0.0255).
SIMPLIFY_TOLERANCE_DEG = 0.015
COORD_DECIMALS = 3


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def norm_district(name: str) -> str:
    """Canonical district display name: hyphens become spaces
    ('Mueang Phang-Nga' -> 'Mueang Phang Nga')."""
    return re.sub(r"\s+", " ", name.replace("-", " ")).strip()


def squish(name: str) -> str:
    """Comparison key ignoring case, spaces and hyphens."""
    return re.sub(r"[^a-z]", "", name.lower())


# districts.json spellings -> geoBoundaries ADM2 spellings (area lookup only).
ADM2_ALIASES = {
    "ratthewi": "ratchathewi",
    "watthana": "vadhana",
    "kanlayaniwatthana": "galyanivadhana",
    "thapkhlo": "tapkhlo",
}


def rdp(points: list[list[float]], eps: float) -> list[list[float]]:
    """Ramer-Douglas-Peucker polyline simplification."""
    if len(points) < 3:
        return points
    keep = [False] * len(points)
    keep[0] = keep[-1] = True
    stack = [(0, len(points) - 1)]
    while stack:
        a, b = stack.pop()
        ax, ay = points[a]
        bx, by = points[b]
        dx, dy = bx - ax, by - ay
        seg_len2 = dx * dx + dy * dy
        dmax, idx = 0.0, -1
        for i in range(a + 1, b):
            px, py = points[i]
            if seg_len2 == 0:
                d = math.hypot(px - ax, py - ay)
            else:
                t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / seg_len2))
                d = math.hypot(px - (ax + t * dx), py - (ay + t * dy))
            if d > dmax:
                dmax, idx = d, i
        if dmax > eps and idx > 0:
            keep[idx] = True
            stack.append((a, idx))
            stack.append((idx, b))
    return [p for p, k in zip(points, keep) if k]


def simplify_ring(ring: list[list[float]]) -> list[list[float]]:
    # Drop the duplicated closing point, simplify, then re-close.
    pts = [list(map(float, p)) for p in ring[:-1]] if ring[0] == ring[-1] else [list(map(float, p)) for p in ring]
    if len(pts) < 4:
        return [[round(x, COORD_DECIMALS), round(y, COORD_DECIMALS)] for x, y in pts]
    simp = rdp(pts, SIMPLIFY_TOLERANCE_DEG)
    simp = [[round(x, COORD_DECIMALS), round(y, COORD_DECIMALS)] for x, y in simp]
    if simp[0] != simp[-1]:
        simp.append(simp[0])
    return simp


def geom_rings(geom: dict) -> list[list[list[float]]]:
    if geom["type"] == "Polygon":
        return geom["coordinates"]
    if geom["type"] == "MultiPolygon":
        return [ring for poly in geom["coordinates"] for ring in poly]
    raise ValueError(geom["type"])


def main() -> None:
    adm1 = json.load(open(DATA / "tha-adm1-full.geojson"))
    provinces = json.load(open(DATA / "provinces.json"))
    districts = json.load(open(DATA / "districts.json"))
    # districts.json spells it "Phang-Nga"; canonical English is "Phang Nga".
    for p in provinces:
        p["provinceNameEn"] = p["provinceNameEn"].replace("Phang-Nga", "Phang Nga")
    # Canonical district display names: hyphens become spaces.
    for d in districts:
        d["districtNameEn"] = norm_district(d["districtNameEn"])
    by_code = {p["provinceCode"]: p for p in provinces}

    # --- match ADM1 features to provinces by ISO code (TH-<code>) ---
    polys: dict[str, object] = {}
    geoms: dict[str, dict] = {}
    for f in adm1["features"]:
        iso = f["properties"]["shapeISO"]
        code = int(iso.split("-")[1])
        prov = by_code[code]
        name = prov["provinceNameEn"]
        polys[name] = shape(f["geometry"])
        geoms[name] = f["geometry"]
    assert len(polys) == 77, f"expected 77 provinces, got {len(polys)}"
    assert set(REGION_OF) == set(polys), "region table does not cover all provinces"
    assert set(NAME_MY) == set(polys), "Burmese name table does not cover all provinces"

    # --- adjacency from real shared borders (min polygon distance) ---
    names = sorted(polys)
    adjacency: dict[str, list[str]] = {n: [] for n in names}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if polys[a].distance(polys[b]) < ADJACENCY_THRESHOLD_DEG:
                adjacency[a].append(b)
                adjacency[b].append(a)
    for n in adjacency:
        adjacency[n] = sorted(adjacency[n])
    # symmetry + connectivity from Phuket
    for a in adjacency:
        for b in adjacency[a]:
            assert a in adjacency[b], f"asymmetric adjacency {a}--{b}"
    seen = {"Phuket"}
    stack = ["Phuket"]
    while stack:
        cur = stack.pop()
        for nb in adjacency[cur]:
            if nb not in seen:
                seen.add(nb)
                stack.append(nb)
    assert seen == set(names), f"graph not connected from Phuket: {set(names) - seen}"
    print(f"adjacency OK: 77 provinces, connected from Phuket; "
          f"Phuket neighbours: {adjacency['Phuket']}; "
          f"Bangkok neighbours: {adjacency['Bangkok']}")

    # --- district counts per province (authoritative: districts.json) ---
    dist_by_prov: dict[int, list[dict]] = defaultdict(list)
    for d in districts:
        dist_by_prov[d["provinceCode"]].append(d)
    assert len(dist_by_prov) == 77 and sum(len(v) for v in dist_by_prov.values()) == 928

    # --- ADM2 spatial join: district area per (province, district) ---
    adm2 = json.load(open(DATA / "tha-adm2-full.geojson"))
    adm1_shapes = list(polys.values())
    adm1_names = list(polys.keys())
    tree = STRtree(adm1_shapes)
    area_by_key: dict[tuple[str, str], float] = {}
    unmatched_adm2 = []
    for f in adm2["features"]:
        g = shape(f["geometry"])
        rp = g.representative_point()
        hits = [adm1_names[i] for i in tree.query(rp)
                if adm1_shapes[i].contains(rp)]
        dname = f["properties"]["shapeName"]
        if not hits:
            unmatched_adm2.append(dname)
            continue
        area_by_key[(hits[0], squish(dname))] = g.area
    print(f"ADM2 spatial join: {len(area_by_key)} matched, "
          f"{len(unmatched_adm2)} unmatched: {unmatched_adm2[:10]}")

    # --- build province records with simplified polygons ---
    from fact_bank import DISTRICT_FACTS, district_fact, province_fact  # local import

    provinces_out = []
    districts_out: dict[str, list[dict]] = {}
    total_playable = 0
    for name in names:
        prov = by_code[[p["provinceCode"] for p in provinces
                        if p["provinceNameEn"] == name][0]]
        code = prov["provinceCode"]
        poly = polys[name]
        rep = poly.representative_point()
        rings = []
        for ring in geom_rings(geoms[name]):
            s = simplify_ring(ring)
            if len(s) >= 4:
                rings.append(s)
        region = REGION_OF[name]
        prov_districts = dist_by_prov[code]

        # playable districts: capital (boss) + largest by area, with one
        # famous district swapped in when the province has one in the
        # fact bank (so famous places are playable stages).
        def area_of(d: dict) -> float:
            key = squish(d["districtNameEn"])
            return area_by_key.get(
                (name, ADM2_ALIASES.get(key, key)), 0.0)

        # The capital district is the one whose DOPA code ends in 01
        # ("Mueang <Province>" everywhere except Ayutthaya, whose capital
        # is "Phra Nakhon Si Ayutthaya", and Bangkok, whose code 1001 is
        # Phra Nakhon).
        capital = next((d for d in prov_districts
                        if d["districtCode"] % 100 == 1), None)
        assert capital is not None, f"capital district not found: {name}"
        others = sorted((d for d in prov_districts if d is not capital),
                        key=area_of, reverse=True)
        n_playable = 4 if name in (EXTRA_DISTRICT_PROVINCE, "Bangkok") else 3
        chosen = others[:n_playable - 1]
        bank_here = [d for d in others
                     if d["districtNameEn"] in DISTRICT_FACTS]
        if bank_here and not any(d in chosen for d in bank_here):
            # swap the smallest chosen district for the largest famous one
            chosen[-1] = max(bank_here, key=area_of)
        # order easy -> high by area (smallest first), capital/boss last
        ordered = sorted(chosen, key=area_of) + [capital]
        task_counts = {3: [5, 7, 10], 4: [5, 7, 9, 10]}[n_playable]

        stages = []
        for rank, (d, tasks) in enumerate(zip(ordered, task_counts)):
            is_boss = d is capital
            easy = -(-tasks * 40 // 100)  # ceil(40%)
            medium = -(-tasks * 35 // 100)  # ceil(35%)
            hard = tasks - easy - medium
            stages.append({
                "id": slugify(f"{name}-{d['districtNameEn']}"),
                "name_en": d["districtNameEn"],
                "name_th": d["districtNameTh"],
                "is_capital": is_boss,
                "is_boss": is_boss,
                "area_rank": rank,
                "tasks": tasks,
                "tiers": {"easy": easy, "medium": medium, "hard": hard},
                "facts": district_fact(name, prov["provinceNameTh"],
                                       d["districtNameEn"],
                                       d["districtNameTh"],
                                       len(prov_districts), region,
                                       is_boss),
            })
        districts_out[slugify(name)] = stages
        total_playable += len(stages)

        provinces_out.append({
            "id": slugify(name),
            "code": code,
            "name_en": name,
            "name_th": prov["provinceNameTh"],
            "name_my": NAME_MY[name],
            "region": region,
            "region_name": REGION_NAME[region],
            "district_count": len(prov_districts),
            "playable_count": len(stages),
            "centroid": [round(rep.x, 3), round(rep.y, 3)],
            "neighbors": [slugify(n) for n in adjacency[name]],
            "rings": rings,
            "fact": province_fact(name, len(prov_districts), region),
        })

    provinces_out.sort(key=lambda p: p["name_en"])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "provinces.json").write_text(
        json.dumps(provinces_out, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "districts.json").write_text(
        json.dumps(districts_out, ensure_ascii=False, indent=1), encoding="utf-8")
    pre_bangkok = total_playable - len(districts_out["bangkok"])
    print(f"wrote {OUT/'provinces.json'} "
          f"({(OUT/'provinces.json').stat().st_size/1024:.0f} KB) and "
          f"{OUT/'districts.json'} "
          f"({(OUT/'districts.json').stat().st_size/1024:.0f} KB)")
    print(f"playable districts total: {total_playable} "
          f"(pre-Bangkok: {pre_bangkok}, Bangkok: {len(districts_out['bangkok'])})")
    print("sample stage:", json.dumps(districts_out["chiang-mai"][0],
                                       ensure_ascii=False)[:300])


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main()
