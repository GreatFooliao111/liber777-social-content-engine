#!/usr/bin/env python3
"""
Liber 777 + DK Temporal Calendar Mapper
Maps any Gregorian date to:
  1. Planetary Day of the Week -> Key Scale + Counterbalance Key
  2. Solar Longitude (0-360 deg from March 21 Vernal Equinox) -> 36 Decans (10 deg) & 72 Shem Angels (5 deg)
  3. Seasonal / Religious Festival Anchors (DK Religions & Mythology)
  4. Matching DK Mythology image paths from assets/dk_mythology_manifest.json
"""
import argparse, csv, datetime, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRAPH_PATH = os.path.join(ROOT, "graph/liber_777_graph.json")
MANIFEST_PATH = os.path.join(ROOT, "assets/dk_mythology_manifest.json")
SHEM_CSV_PATH = os.path.join(ROOT, "strategy/shem_angels_psalms.csv")

PLANETARY_DAYS = {
    6: {"day_en": "Sunday",    "day_fa": "یکشنبه",   "planet": "Sun",     "key_scale": "6", "hebrew": "תפארת", "english": "Tiphareth", "balance_with": "Central Harmony (synthesizes 4 & 5)"},
    0: {"day_en": "Monday",    "day_fa": "دوشنبه",   "planet": "Moon",    "key_scale": "9", "hebrew": "יסוד",  "english": "Yesod",     "balance_with": "Key 6 (Tiphareth) / Key 10 (Malkuth)"},
    1: {"day_en": "Tuesday",   "day_fa": "سه‌شنبه",  "planet": "Mars",    "key_scale": "5", "hebrew": "גבורה", "english": "Geburah",   "balance_with": "Key 4 (Chesed / Mercy) -> Key 6 (Tiphareth)"},
    2: {"day_en": "Wednesday", "day_fa": "چهارشنبه", "planet": "Mercury", "key_scale": "8", "hebrew": "הוד",   "english": "Hod",       "balance_with": "Key 7 (Netzach / Victory) -> Key 6 (Tiphareth)"},
    3: {"day_en": "Thursday",  "day_fa": "پنج‌شنبه", "planet": "Jupiter", "key_scale": "4", "hebrew": "חסד",   "english": "Chesed",    "balance_with": "Key 5 (Geburah / Strength) -> Key 6 (Tiphareth)"},
    4: {"day_en": "Friday",    "day_fa": "جمعه",     "planet": "Venus",   "key_scale": "7", "hebrew": "נצח",   "english": "Netzach",   "balance_with": "Key 8 (Hod / Splendor) -> Key 6 (Tiphareth)"},
    5: {"day_en": "Saturday",  "day_fa": "شنبه",     "planet": "Saturn",  "key_scale": "3", "hebrew": "בינה",  "english": "Binah",     "balance_with": "Key 2 (Chokmah / Wisdom) -> Key 1 (Kether)"},
}

SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
]

SEASONAL_ANCHORS = {
    (3, 20): "Vernal Equinox / Nowruz (Aries 0° — Renewal & Aries/Mars Key 15)",
    (3, 21): "Vernal Equinox / Nowruz (Aries 0° — Renewal & Aries/Mars Key 15)",
    (6, 21): "Summer Solstice (Cancer 0° — Peak Solar/Lunar Threshold)",
    (9, 22): "Autumnal Equinox (Libra 0° — Scales of Justice & Ma'at)",
    (12, 21): "Winter Solstice / Shab-e Yalda (Capricorn 0° — Saturn/Binah & Rebirth of Light)",
    (10, 31): "Samhain / Ancestral Threshold (Scorpio — Death/Key 24)",
}

def solar_longitude_approx(d: datetime.date) -> float:
    equinox = datetime.date(d.year, 3, 21)
    days_since = (d - equinox).days % 365
    return (days_since / 365.0) * 360.0

def load_data():
    graph = {}
    if os.path.exists(GRAPH_PATH):
        with open(GRAPH_PATH, encoding="utf-8") as f:
            graph = json.load(f)
    manifest = {}
    if os.path.exists(MANIFEST_PATH):
        with open(MANIFEST_PATH, encoding="utf-8") as f:
            manifest = json.load(f)
    shem = []
    if os.path.exists(SHEM_CSV_PATH):
        with open(SHEM_CSV_PATH, encoding="utf-8") as f:
            shem = list(csv.DictReader(f))
    return graph, manifest, shem

def map_date(d: datetime.date, graph, manifest, shem) -> dict:
    pday = PLANETARY_DAYS[d.weekday()]
    lon = solar_longitude_approx(d)
    decan_idx = min(int(lon // 10), 35)
    shem_idx = min(int(lon // 5), 71)

    sign = SIGNS[decan_idx // 3]
    pos_list = ["Ascendant", "Succedent", "Cadent"]
    pos = pos_list[decan_idx % 3]

    decan_obj = None
    for dec in graph.get("decans", []):
        if dec.get("zodiac_sign") == sign and dec.get("position") == pos:
            decan_obj = dec
            break

    shem_obj = shem[shem_idx] if shem_idx < len(shem) else None

    # Find matching DK images
    ks = pday["key_scale"]
    zks = str(decan_obj.get("zodiac_key_scale", "")) if decan_obj else ""
    egod = (decan_obj.get("egyptian_god", "") if decan_obj else "").lower()

    matched_imgs = []
    for fn, meta in manifest.items():
        lks = meta.get("linked_key_scales", [])
        cap = (meta.get("caption_context", "") + " " + " ".join(meta.get("chapter_titles", []))).lower()
        if (egod and len(egod) > 3 and egod in cap) or (ks in lks) or (zks and zks in lks):
            matched_imgs.append({"path": meta["path"], "titles": meta.get("chapter_titles", []), "width": meta.get("width"), "height": meta.get("height")})
        if len(matched_imgs) >= 4:
            break

    return {
        "date": d.isoformat(),
        "planetary_day": pday,
        "solar_longitude_deg": round(lon, 1),
        "decan_index_1_to_36": decan_idx + 1,
        "decan": decan_obj,
        "shem_angel_1_to_72": shem_obj,
        "seasonal_anchor": SEASONAL_ANCHORS.get((d.month, d.day)),
        "suggested_dk_images": matched_imgs,
    }

def main():
    p = argparse.ArgumentParser(description="Map dates to Liber 777 Key Scales, Decans, Shem Angels & DK Images")
    p.add_argument("--date", default=datetime.date.today().isoformat(), help="YYYY-MM-DD")
    p.add_argument("--days", type=int, default=1, help="Number of consecutive days to map")
    p.add_argument("--out", help="Optional output JSON path")
    args = p.parse_args()

    start = datetime.date.fromisoformat(args.date)
    graph, manifest, shem = load_data()
    items = [map_date(start + datetime.timedelta(days=i), graph, manifest, shem) for i in range(args.days)]
    payload = items[0] if args.days == 1 else {"start_date": args.date, "days": args.days, "schedule": items}

    txt = json.dumps(payload, ensure_ascii=False, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(txt)
        print(f"Wrote {args.days} day(s) to {args.out}")
    else:
        print(txt)

if __name__ == "__main__":
    main()
