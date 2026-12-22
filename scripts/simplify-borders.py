#!/usr/bin/env python3
"""Simplify Cliopatria and Natural Earth geometries for a world-scale year map.

Cliopatria is CC BY 4.0. This script keeps polity names, year ranges, grouping,
and Wikidata ids, drops unused fields, simplifies rings, and rounds coordinates.
Natural Earth 110m land is public domain and is copied as a compact coastline.
"""
from __future__ import annotations

import json
import math
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC_CLIOPATRIA = os.environ.get("CLIOPATRIA_GEOJSON", "/tmp/mapdata/cliopatria.geojson")
SRC_LAND = os.environ.get("NE_LAND_GEOJSON", "/tmp/mapdata/ne_110m_land.geojson")
OUT_BORDERS = os.path.join(ROOT, "data", "borders.json")
OUT_LAND = os.path.join(ROOT, "data", "land.json")

EPSILON = 0.18  # degrees; world-map scale, not a survey
ROUND = 2


def dist_point_seg(p, a, b):
    ax, ay = a
    bx, by = b
    px, py = p
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)
    t = 0 if t < 0 else 1 if t > 1 else t
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def douglas_peucker(points, eps):
    if len(points) <= 2:
        return points
    stack = [(0, len(points) - 1)]
    keep = [False] * len(points)
    keep[0] = keep[-1] = True
    while stack:
        start, end = stack.pop()
        max_d = -1
        idx = None
        a, b = points[start], points[end]
        for i in range(start + 1, end):
            d = dist_point_seg(points[i], a, b)
            if d > max_d:
                max_d = d
                idx = i
        if idx is not None and max_d > eps:
            keep[idx] = True
            stack.append((start, idx))
            stack.append((idx, end))
    return [points[i] for i, flag in enumerate(keep) if flag]


def clean_ring(ring, eps):
    if not ring:
        return None
    pts = []
    for lon, lat, *_ in ring:
        p = (round(float(lon), ROUND), round(float(lat), ROUND))
        if not pts or pts[-1] != p:
            pts.append(p)
    if len(pts) >= 2 and pts[0] != pts[-1]:
        pts.append(pts[0])
    if len(pts) < 4:
        return None
    simplified = douglas_peucker(pts, eps)
    if simplified[0] != simplified[-1]:
        simplified.append(simplified[0])
    if len(simplified) < 4:
        return None
    return [[p[0], p[1]] for p in simplified]


def encode_ring(points):
    """Delta-encode a ring as hundredths of a degree: lon0, lat0, dlon, dlat, ..."""
    out = []
    prev_lon = prev_lat = 0
    for i, (lon, lat) in enumerate(points):
        ilon = int(round(lon * 100))
        ilat = int(round(lat * 100))
        if i == 0:
            out.extend([ilon, ilat])
        else:
            out.extend([ilon - prev_lon, ilat - prev_lat])
        prev_lon, prev_lat = ilon, ilat
    return out


def polygons_from_geom(geom):
    if geom["type"] == "Polygon":
        return [geom["coordinates"]]
    if geom["type"] == "MultiPolygon":
        return geom["coordinates"]
    return []


def simplify_geom(geom, eps):
    out = []
    for poly in polygons_from_geom(geom):
        rings = []
        for i, ring in enumerate(poly):
            cleaned = clean_ring(ring, eps if i == 0 else eps * 1.2)
            if cleaned:
                rings.append(cleaned)
        if rings:
            out.append(rings)
    return out


def display_name(name):
    if name.startswith("(") and name.endswith(")"):
        return name[1:-1]
    return name


def group_name(props):
    member = (props.get("MemberOf") or "").strip()
    if member:
        # Some rows store "A;B". Use the first grouping label.
        first = member.split(";")[0].strip()
        return display_name(first)
    return display_name(props["Name"])


def should_keep(props, names_in_year_cache=None):
    name = props.get("Name") or ""
    # Overlay wrappers duplicate member polygons. Keep them only when they
    # are the sole geometry for that grouping; that is decided later.
    return props.get("Type") == "POLITY" and name.strip()


def main():
    if not os.path.exists(SRC_CLIOPATRIA):
        sys.exit("Missing Cliopatria GeoJSON at " + SRC_CLIOPATRIA)
    if not os.path.exists(SRC_LAND):
        sys.exit("Missing Natural Earth land GeoJSON at " + SRC_LAND)

    with open(SRC_CLIOPATRIA, encoding="utf-8") as f:
        raw = json.load(f)

    features = []
    wrappers = []
    for feat in raw["features"]:
        props = feat["properties"]
        if not should_keep(props):
            continue
        geom = simplify_geom(feat["geometry"], EPSILON)
        if not geom:
            continue
        rec = {
            "n": display_name(props["Name"]),
            "raw": props["Name"],
            "g": group_name(props),
            "f": int(props["FromYear"]),
            "t": int(props["ToYear"]),
            "w": props.get("Wikidata") or "",
            "p": geom,
        }
        if props["Name"].startswith("("):
            wrappers.append(rec)
        else:
            features.append(rec)

    # Keep a wrapper only if no member of that group exists in an overlapping span.
    members_by_group = {}
    for rec in features:
        members_by_group.setdefault(rec["g"], []).append(rec)

    kept_wrappers = 0
    for wrap in wrappers:
        members = members_by_group.get(wrap["g"], [])
        overlap = any(not (m["t"] < wrap["f"] or m["f"] > wrap["t"]) for m in members)
        if not overlap:
            features.append(wrap)
            kept_wrappers += 1

    features.sort(key=lambda r: (r["f"], r["n"]))
    for rec in features:
        rec["p"] = [[encode_ring(ring) for ring in poly] for poly in rec["p"]]
        rec.pop("raw", None)

    years = set()
    for rec in features:
        years.add(rec["f"])
        years.add(rec["t"])

    out = {
        "source": "Cliopatria, Seshat Global History Databank",
        "license": "CC BY 4.0",
        "citation": "Bennett, J. S. et al. Cliopatria - A geospatial database of world-wide political entities from 3400BCE to 2024CE. Scientific Data (2025).",
        "changes": "Simplified for world-scale display, coordinates rounded to 0.01 degree and delta-encoded as integers, overlay wrappers dropped when member polygons exist, unused fields removed.",
        "encoding": "Each ring is [lon0, lat0, dlon, dlat, ...] in hundredths of a degree.",
        "minYear": -3400,
        "maxYear": 2024,
        "features": features,
    }
    os.makedirs(os.path.dirname(OUT_BORDERS), exist_ok=True)
    with open(OUT_BORDERS, "w", encoding="utf-8") as f:
        json.dump(out, f, separators=(",", ":"), ensure_ascii=False)

    with open(SRC_LAND, encoding="utf-8") as f:
        land_raw = json.load(f)
    land_polys = []
    for feat in land_raw["features"]:
        land_polys.extend(simplify_geom(feat["geometry"], 0.12))
    land = {
        "source": "Natural Earth 110m land",
        "license": "Public domain",
        "changes": "Simplified and coordinates rounded for world-scale display.",
        "polygons": land_polys,
    }
    with open(OUT_LAND, "w", encoding="utf-8") as f:
        json.dump(land, f, separators=(",", ":"), ensure_ascii=False)

    print("features", len(features), "wrappers kept", kept_wrappers)
    print("borders bytes", os.path.getsize(OUT_BORDERS))
    print("land bytes", os.path.getsize(OUT_LAND))


if __name__ == "__main__":
    main()
