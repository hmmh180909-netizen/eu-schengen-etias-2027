#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Offline validator for the eu-schengen-etias-2027 dataset (standard library only).

    python3 scripts/validate.py

Checks:
  1. every JSON data file parses and validates against schema/<name>.schema.json
     (a subset of JSON Schema draft 2020-12: type, const, enum, pattern, minimum,
     maximum, minItems, maxItems, required, properties, items)
  2. every source id referenced anywhere in data/*.json exists in data/sources.json
     and no source is unused (except companion entries)
  3. internal consistency: counts, band ordering, 30 = 29 Schengen + Cyprus, etc.
  4. CSV exports have the expected headers and the same row counts as the JSON
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SCHEMA = ROOT / "schema"
fails = []


def err(msg):
    fails.append(msg)


def check_type(value, t):
    if isinstance(t, list):
        return any(check_type(value, x) for x in t)
    if t == "object":
        return isinstance(value, dict)
    if t == "array":
        return isinstance(value, list)
    if t == "string":
        return isinstance(value, str)
    if t == "boolean":
        return isinstance(value, bool)
    if t == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if t == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if t == "null":
        return value is None
    return True


def validate(value, schema, path="$"):
    if "type" in schema and not check_type(value, schema["type"]):
        err("%s: expected type %s, got %s" % (path, schema["type"], type(value).__name__))
        return
    if "const" in schema and value != schema["const"]:
        err("%s: expected const %r, got %r" % (path, schema["const"], value))
    if "enum" in schema and value not in schema["enum"]:
        err("%s: %r not in %s" % (path, value, schema["enum"]))
    if isinstance(value, str) and "pattern" in schema and not re.search(schema["pattern"], value):
        err("%s: %r does not match %s" % (path, value, schema["pattern"]))
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            err("%s: %r < minimum %r" % (path, value, schema["minimum"]))
        if "maximum" in schema and value > schema["maximum"]:
            err("%s: %r > maximum %r" % (path, value, schema["maximum"]))
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                err("%s: missing required property %r" % (path, key))
        for key, sub in schema.get("properties", {}).items():
            if key in value:
                validate(value[key], sub, path + "." + key)
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            err("%s: %d items < minItems %d" % (path, len(value), schema["minItems"]))
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            err("%s: %d items > maxItems %d" % (path, len(value), schema["maxItems"]))
        if "items" in schema:
            for i, item in enumerate(value):
                validate(item, schema["items"], "%s[%d]" % (path, i))


def collect_source_ids(node, out):
    if isinstance(node, dict):
        for k, v in node.items():
            if k in ("sources", "scope_sources", "records_sources", "exemptions_sources") and isinstance(v, list):
                out.update(x for x in v if isinstance(x, str))
            else:
                collect_source_ids(v, out)
    elif isinstance(node, list):
        for x in node:
            collect_source_ids(x, out)


def main():
    sources_doc = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
    source_ids = [s["id"] for s in sources_doc["sources"]]
    if len(source_ids) != len(set(source_ids)):
        err("duplicate source ids in sources.json")
    source_set = set(source_ids)

    files = [("etias", "etias.json"), ("ees", "ees.json"), ("schengen-90-180", "schengen-90-180.json"),
             ("eu261-tiers", "eu261-tiers.json")]
    docs = {}
    validate(sources_doc, json.loads((SCHEMA / "sources.schema.json").read_text(encoding="utf-8")), "sources.json")
    for name, fn in files:
        doc = json.loads((DATA / fn).read_text(encoding="utf-8"))
        docs[name] = doc
        schema = json.loads((SCHEMA / (name + ".schema.json")).read_text(encoding="utf-8"))
        validate(doc, schema, fn)

    # source id references
    used = set()
    for name, fn in files:
        ids = set()
        collect_source_ids(docs[name], ids)
        missing = sorted(ids - source_set)
        if missing:
            err("%s references unknown source ids: %s" % (fn, missing))
        used |= ids
    unused_companion = sorted(s["id"] for s in sources_doc["sources"] if s["type"] == "companion" and s["id"] not in used)
    unused_official = sorted(s["id"] for s in sources_doc["sources"] if s["type"] == "official" and s["id"] not in used)
    if unused_official:
        err("official sources not referenced by any data file: %s" % unused_official)
    # every source must be referenced from sources.json itself only through the files above;
    # companion entries are allowed to be referenced or not.
    _ = unused_companion

    # consistency checks
    et = docs["etias"]
    if et["fee"]["amount"] != 20:
        err("etias fee should be 20")
    if et["countries_requiring_etias_count"] != len(et["countries_requiring_etias"]) or len(et["countries_requiring_etias"]) != 30:
        err("etias countries count mismatch")
    if et["visa_exempt_nationalities_count"] != len(et["visa_exempt_nationalities"]):
        err("etias visa_exempt count mismatch")
    if sum(1 for c in et["countries_requiring_etias"] if c["schengen_member"]) != 29:
        err("ETIAS should cover 29 Schengen countries + Cyprus")
    cy = [c for c in et["countries_requiring_etias"] if c["code"] == "CY"]
    if not cy or cy[0]["schengen_member"]:
        err("Cyprus must be the 30th ETIAS country and not a Schengen member")

    sc = docs["schengen-90-180"]
    if sc["member_count"] != len(sc["members"]) or len(sc["members"]) != 29:
        err("schengen member count mismatch")
    codes = [m["code"] for m in sc["members"]]
    if len(codes) != len(set(codes)):
        err("duplicate Schengen member codes")
    if sum(1 for m in sc["members"] if m["eu_member"]) != 25:
        err("Schengen should have 25 EU members")
    if set(codes) != {c["code"] for c in et["countries_requiring_etias"] if c["schengen_member"]}:
        err("Schengen members and ETIAS Schengen countries differ")
    if sc["rule"]["max_days"] != 90 or sc["rule"]["window_days"] != 180:
        err("90/180 rule values wrong")

    ee = docs["ees"]
    if ee["countries_using_ees_count"] != len(ee["countries_using_ees"]):
        err("EES countries count mismatch")
    if not any(t["type"] == "operational" and t["date"] == ee["operational_since"] for t in ee["timeline"]):
        err("EES operational_since not in timeline")
    if not any(t["type"] == "start" and t["date"] == ee["progressive_start"] for t in ee["timeline"]):
        err("EES progressive_start not in timeline")

    e2 = docs["eu261-tiers"]
    for rg in e2["regimes"]:
        tiers = rg["tiers"]
        if [t["amount"] for t in tiers] != sorted(t["amount"] for t in tiers):
            err("%s tiers not ascending by amount" % rg["id"])
        for t in tiers:
            if t["currency"] != rg["currency"]:
                err("%s tier currency mismatch" % rg["id"])
            if t["distance_km_max"] is not None and t["distance_km_max"] <= t["distance_km_min"]:
                err("%s tier distance range invalid" % rg["id"])
    eu = next(r for r in e2["regimes"] if r["id"] == "eu261")
    if [t["amount"] for t in eu["tiers"]] != [250, 400, 600]:
        err("EU261 amounts should be 250/400/600")
    if eu["amendment_2026_2202"]["applies_from"] != "2027-10-23":
        err("2026/2202 applies from 2027-10-23")
    uk = next(r for r in e2["regimes"] if r["id"] == "uk261")
    if [t["amount"] for t in uk["tiers"]] != [220, 350, 520]:
        err("UK261 amounts should be 220/350/520")

    # CSV parity
    def rows(fn):
        with (DATA / fn).open(encoding="utf-8", newline="") as f:
            return list(csv.reader(f))

    exp = {
        "etias.csv": ["section", "field", "value", "unit", "note", "sources"],
        "ees-timeline.csv": ["date", "type", "event", "sources"],
        "schengen-members.csv": ["country_code", "country", "eu_member", "joined_schengen_year", "full_membership_from", "note", "sources"],
        "eu261-tiers.csv": ["regime", "band", "label", "distance_km_min", "distance_km_max", "amount", "currency", "arrival_delay_trigger_hours",
                            "reduction_50pct_if_arrival_within_hours", "assistance_at_departure_delay_hours", "effective_from", "rule", "sources"],
        "sources.csv": ["id", "title", "publisher", "url", "published", "checked", "type", "note"],
    }
    csv_rows = {}
    for fn, header in exp.items():
        r = rows(fn)
        if r[0] != header:
            err("%s header mismatch: %s" % (fn, r[0]))
        csv_rows[fn] = len(r) - 1
    if csv_rows["ees-timeline.csv"] != len(ee["timeline"]):
        err("ees-timeline.csv row count mismatch")
    if csv_rows["schengen-members.csv"] != len(sc["members"]):
        err("schengen-members.csv row count mismatch")
    if csv_rows["eu261-tiers.csv"] != sum(len(rg["tiers"]) for rg in e2["regimes"]):
        err("eu261-tiers.csv row count mismatch")
    if csv_rows["sources.csv"] != len(source_ids):
        err("sources.csv row count mismatch")
    # CSV source ids resolve
    for fn in ("ees-timeline.csv", "schengen-members.csv", "eu261-tiers.csv"):
        r = rows(fn)
        idx = r[0].index("sources")
        for row in r[1:]:
            for sid in filter(None, row[idx].split(";")):
                if sid not in source_set:
                    err("%s: unknown source id %r" % (fn, sid))

    # README mentions the companion site
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "https://eurocalc-lab.pages.dev/" not in readme:
        err("README.md does not link https://eurocalc-lab.pages.dev/")

    print("sources:", len(source_ids), "| data files: 5 | schemas: 5 | CSV files: 5")
    if fails:
        print("FAIL %d" % len(fails))
        for f in fails[:50]:
            print("  -", f)
        return 1
    print("PASS: all checks green")
    return 0


if __name__ == "__main__":
    sys.exit(main())
