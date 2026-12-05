#!/usr/bin/env python3
"""Build the self-hosted Africa country boundary layer used by the map.

Source: Natural Earth admin-0 countries (public domain).
Keeps only iso3/name properties and rounds coordinates to keep the asset small.
"""
import argparse
import csv
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "geo" / "africa_countries.geojson"
SOURCES = [
    "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson",
    "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_admin_0_countries.geojson",
]
CODE_OVERRIDES = {"SOL": ("SOM", "Somalia")}


def download(url):
    with urllib.request.urlopen(url, timeout=90) as response:
        return json.load(response)


def iso3(props):
    for field in ("ISO_A3", "ISO_A3_EH", "ADM0_A3"):
        value = (props.get(field) or "").strip()
        if value and value != "-99":
            return value
    return ""


def round_coords(value, digits=4):
    if isinstance(value, (int, float)):
        return round(value, digits)
    if isinstance(value, list):
        return [round_coords(item, digits) for item in value]
    return value


def clean_geometry(geometry):
    geometry["coordinates"] = round_coords(geometry["coordinates"])
    return geometry


def merge_features(features):
    grouped = {}
    order = []
    for feature in features:
        code = feature["properties"]["iso3"]
        if code not in grouped:
            grouped[code] = feature
            order.append(code)
            continue
        existing = grouped[code]["geometry"]
        incoming = feature["geometry"]
        existing_polys = existing["coordinates"] if existing["type"] == "MultiPolygon" else [existing["coordinates"]]
        incoming_polys = incoming["coordinates"] if incoming["type"] == "MultiPolygon" else [incoming["coordinates"]]
        grouped[code]["geometry"] = {"type": "MultiPolygon", "coordinates": existing_polys + incoming_polys}
    return [grouped[code] for code in order]


def project_codes():
    path = ROOT / "data" / "curated" / "projects.csv"
    with open(path, newline="", encoding="utf-8") as handle:
        return {row["country_iso3"] for row in csv.DictReader(handle) if row.get("country_iso3")}


def build():
    data = None
    for url in SOURCES:
        try:
            data = download(url)
            print(f"fetched {url}")
            break
        except Exception as exc:  # pragma: no cover - network fallback
            print(f"warning: {url} failed: {exc}", file=sys.stderr)
    if data is None:
        raise SystemExit("could not download Natural Earth boundaries")

    wanted = project_codes()
    features = []
    for feature in data.get("features", []):
        props = feature.get("properties", {})
        code = iso3(props)
        if not code:
            continue
        if props.get("CONTINENT") != "Africa" and code not in wanted:
            continue
        name = props.get("NAME") or props.get("ADMIN") or code
        if code in CODE_OVERRIDES:
            code, name = CODE_OVERRIDES[code]
        features.append({
            "type": "Feature",
            "properties": {"iso3": code, "name": name},
            "geometry": clean_geometry(feature["geometry"]),
        })

    features = merge_features(features)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"type": "FeatureCollection", "features": features}, separators=(",", ":")), encoding="utf-8")
    return features


def check(features=None):
    if features is None:
        payload = json.loads(OUT.read_text(encoding="utf-8"))
        features = payload.get("features", [])
    available = {feature["properties"]["iso3"] for feature in features}
    missing = sorted(project_codes() - available)
    print(f"{len(features)} boundary features, {OUT.stat().st_size if OUT.exists() else 0} bytes")
    if missing:
        print("missing project countries:", " ".join(missing))
        return 1
    print("all project countries covered")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Build/check the Africa country boundary asset")
    parser.add_argument("--check", action="store_true", help="verify the existing asset covers all project countries")
    args = parser.parse_args()
    if args.check:
        raise SystemExit(check())
    features = build()
    raise SystemExit(check(features))


if __name__ == "__main__":
    main()
