# EU Schengen · ETIAS · EES · EU261 Open Data (2026–2027 rule set)

Open, machine-readable dataset for four EU travel rules that decide **what it costs to enter Europe** and **what an airline owes you when a flight goes wrong**:

- **ETIAS 2027** — fee €20, who pays and who is exempt, validity, the 30 countries requiring it, and the planned start (Q2 2027)
- **EES (Entry/Exit System)** — timeline (12 Oct 2025 progressive start → 10 Apr 2026 fully operational), what it records, who it applies to
- **Schengen 90/180** — the rolling 90-days-in-180 rule, how it is counted, and the 29 Schengen countries
- **EU261 / UK261** — compensation tiers (€250 / €400 / €600 · £220 / £350 / £520), thresholds and the changes in Regulation (EU) 2026/2202 (applies from 23 October 2027)

The same figures power the free calculators at **EuroCalc Lab** — [eurocalc-lab.pages.dev](https://eurocalc-lab.pages.dev/): [Schengen 90/180 day calculator](https://eurocalc-lab.pages.dev/), [EU261 & UK261 calculator](https://eurocalc-lab.pages.dev/eu261/), [ETIAS & city tourist tax calculator](https://eurocalc-lab.pages.dev/etias-cost/). Every number here matches the live pages 1:1.

- **Data checked:** 2026-12-31 (see `checked` on each file and the source list in [`data/sources.json`](data/sources.json))
- **Licenses:** data **CC BY 4.0** · code **MIT**
- **No ads, no affiliate links, no tracking.** The companion site is static HTML with one cookieless Cloudflare Web Analytics beacon.

---

## What's in this repository

```
data/
  etias.json               ETIAS fee, exemptions, validity, 30 countries, 59 visa-exempt nationalities, planned start
  ees.json                 EES timeline, data recorded, countries using the system, exemptions
  schengen-90-180.json     the 90/180 rule, the 29 Schengen countries with the year border controls were lifted, exceptions
  eu261-tiers.json         EU261 and UK261 compensation tiers, thresholds, Regulation (EU) 2026/2202 changes
  sources.json             id → official source (title, publisher, URL, date, checked, note)
  etias.csv                flat export of the ETIAS facts
  ees-timeline.csv         flat export of the EES timeline
  schengen-members.csv     flat export of the 29 Schengen countries
  eu261-tiers.csv          flat export of the EU261 / UK261 tiers
  sources.csv              flat export of the source index
  schema.md                field-by-field schema and notes
schema/
  etias.schema.json              JSON Schema (draft 2020-12)
  ees.schema.json
  schengen-90-180.schema.json
  eu261-tiers.schema.json
  sources.schema.json
scripts/
  validate.py              offline validator: schemas, source-id resolution, counts, CSV/JSON parity
LICENSE                    MIT (code)
LICENSE-DATA.md            CC BY 4.0 (data)
CITATION.cff               citation metadata
datapackage.json           Frictionless Data Package descriptor (resources + schemas)
```

Every fact carries a `sources` array of ids that resolve to `data/sources.json` → an official page on EUR-Lex, the European Commission or the UK CAA / legislation.gov.uk.

---

## Key facts (checked 2026-12-31)

### ETIAS — not yet in operation

| Item | Value | Source |
|---|---|---|
| Fee | **€20** per application (was €7) | Delegated Regulation (EU) 2025/1411, Art. 1 → Reg. (EU) 2018/1240 Art. 18(1) |
| Fee exempt (authorisation still required) | under 18 · above 70 · family members of an EU national who qualify | official ETIAS website |
| Valid for | **3 years** or until the passport expires (whichever comes first) | official ETIAS website |
| Stay | up to 90 days in any 180-day period (Cyprus counted separately) | official ETIAS website |
| Status on 2026-12-31 | **Not in operation** — no applications collected | official ETIAS website |
| Planned start | **second quarter of 2027** (exact date to be announced months ahead) | COM(2026) 682 final (1 Dec 2026), footnote 25 |
| Processing | most within minutes; decision within 4 days; up to 14 days (extra information) or 30 days (interview) | official ETIAS website |
| Countries requiring ETIAS (30) | Austria, Belgium, Bulgaria, Croatia, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Iceland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, Switzerland | official ETIAS website |

ETIAS is **not a visa** and does **not** change the 90/180 rule. Applications will only be accepted via the official ETIAS website or mobile app.

### EES — Entry/Exit System

| Date | Event |
|---|---|
| 2025-07-18 / 2025-07-26 | Regulation (EU) 2025/1534 adopted / enters into force — rules for a 180-day progressive start |
| 2025-07-30 | Commission Implementing Decision (EU) 2025/1544 sets the start date |
| 2025-10-12 | Progressive start of operations |
| 2026-04-09 | End of the progressive period |
| **2026-04-10** | **Fully operational** at all external border crossing points; replaces passport stamping; overstays detected automatically |

- **Records:** name and travel document data, fingerprints and facial image, date and place of entry and exit, refusals of entry.
- **Applies to:** non-EU nationals (visa-required or visa-exempt) travelling for a short stay of up to 90 days in any 180-day period.
- **Countries using the EES (28 as listed officially):** Austria, Belgium, Bulgaria, Croatia, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Iceland, Italy, Latvia, Lithuania, Luxembourg, Malta, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, Switzerland.
- **Not using it:** Cyprus and Ireland (passports still stamped manually). Full exemption list in `data/ees.json`.

### Schengen 90/180 rule

- **At most 90 days in any 180-day period** across the Schengen area (Regulation (EU) 2016/399, Article 6(1)–(2)).
- The count is rolling: for each day of stay look back 180 days and count the days present. **Entry day and exit day both count.** Nothing resets on 1 January.
- **29 members (25 EU + 4 EFTA):** Austria, Belgium, Bulgaria, Croatia, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Iceland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, Switzerland.
- Not in Schengen: Ireland (opt-out) and Cyprus (controls not yet lifted).
- Days under a residence permit or long-stay visa (D), and stays of EU/EEA/Swiss citizens and their family members with a residence card, fall outside the 90/180 limit.

### EU261 — compensation tiers (EUR)

| Band | Distance | Per passenger | Arrival delay that triggers compensation | 50 % reduction if rerouted arrival is within | Care (at departure delay) |
|---|---|---|---|---|---|
| 1 | ≤ 1,500 km | €250 | 3 h | 2 h | 2 h |
| 2 | 1,500–3,500 km (and intra-EU > 1,500 km) | €400 | 3 h | 3 h | 3 h |
| 3 | > 3,500 km | €600 | 3 h | 4 h | 4 h |

- Applies to flights departing an EU airport (any carrier) and flights arriving in the EU on an EU/EEA carrier; the same rules are applied in Iceland, Liechtenstein, Norway (EEA) and Switzerland.
- 50 % reduction: band 1 → €125, band 2 → €200; band 3 → €300 only if the arrival delay does not exceed four hours.
- Refund option when the delay at departure reaches five hours.
- **Regulation (EU) 2026/2202** (OJ 2 Oct 2026) applies from **23 October 2027**. Amounts stay the same; highlights: three-hour arrival-delay rule codified (Art. 6(4)); missed-connection rules (Art. 6b); tarmac-delay disembarkation after 2 hours (Art. 6a); Annex list of extraordinary circumstances with the burden on the carrier (Art. 6c); 14-day cancellation notice (Art. 5(5)); 9-month claim deadline and 30-day airline answer (Art. 7(9)); complaints within 12 months / reply in 1 month (Art. 15a); vouchers optional (Art. 8a). Full list in `data/eu261-tiers.json`.

### UK261 — compensation tiers (GBP)

| Band | Distance | Per passenger | Arrival delay trigger | 50 % reduction (rerouted arrival within) | Care (at departure delay) |
|---|---|---|---|---|---|
| 1 | ≤ 1,500 km | £220 | 3 h | 2 h | 2 h |
| 2 | 1,500–3,500 km | £350 | 3 h | 3 h | 3 h |
| 3 | > 3,500 km | £520 (£260 if arrival is 3–4 h late) | 3 h | 4 h | 4 h |

Source: UK Civil Aviation Authority; retained Regulation (EC) No 261/2004 as amended for the UK (UK261). UK261 has not adopted Regulation (EU) 2026/2202.

---

## Data files

| File | Contents |
|---|---|
| [`data/etias.json`](data/etias.json) | status, planned start, legal framework, fee (€20, previous €7), fee exemptions (3), authorisation rules, processing times, application channels, travel-document rules, the 30 countries requiring ETIAS, the 59 visa-exempt nationalities, update history |
| [`data/ees.json`](data/ees.json) | status, dates, legal framework, 6-point timeline, what it records, scope, the 28 countries using the EES, 10 exemption categories, notes |
| [`data/schengen-90-180.json`](data/schengen-90-180.json) | rule (90 / 180, rolling, entry and exit days count), calculation method, the 29 members (code, EU flag, join year, notes), non-members, exceptions |
| [`data/eu261-tiers.json`](data/eu261-tiers.json) | common rules, EU261 and UK261 regimes, 3 tiers each, scope, the 2026/2202 amendment (dates + 12 changes) |
| [`data/sources.json`](data/sources.json) | 29 sources: id, title, publisher, URL, publication date, checked date, type (official / companion), note |

Field-by-field documentation: [`data/schema.md`](data/schema.md). JSON Schema files: [`schema/`](schema/).

### CSV

| File | Columns |
|---|---|
| `data/etias.csv` | `section, field, value, unit, note, sources` |
| `data/ees-timeline.csv` | `date, type, event, sources` |
| `data/schengen-members.csv` | `country_code, country, eu_member, joined_schengen_year, full_membership_from, note, sources` |
| `data/eu261-tiers.csv` | `regime, band, label, distance_km_min, distance_km_max, amount, currency, arrival_delay_trigger_hours, reduction_50pct_if_arrival_within_hours, assistance_at_departure_delay_hours, effective_from, rule, sources` |
| `data/sources.csv` | `id, title, publisher, url, published, checked, type, note` |

---

## Quick start

```bash
# clone
git clone https://github.com/hmmh180909-netizen/eu-schengen-etias-2027.git
cd eu-schengen-etias-2027

# validate (Python 3.9+, standard library only)
python3 scripts/validate.py
```

```python
import json, urllib.request

base = "https://raw.githubusercontent.com/hmmh180909-netizen/eu-schengen-etias-2027/main/data/"
etias = json.load(urllib.request.urlopen(base + "etias.json"))
print(etias["fee"]["amount"], etias["fee"]["currency"])   # 20 EUR
print(etias["planned_start"]["quarter"])                   # 2027-Q2

tiers = json.load(urllib.request.urlopen(base + "eu261-tiers.json"))
eu = next(r for r in tiers["regimes"] if r["id"] == "eu261")
print([(t["band"], t["amount"]) for t in eu["tiers"]])     # [('1', 250), ('2', 400), ('3', 600)]
```

```bash
# with jq
curl -s https://raw.githubusercontent.com/hmmh180909-netizen/eu-schengen-etias-2027/main/data/eu261-tiers.json | jq '.regimes[] | {id, tiers: [.tiers[] | {band, amount, currency}]}'
curl -s https://raw.githubusercontent.com/hmmh180909-netizen/eu-schengen-etias-2027/main/data/schengen-90-180.json | jq '.member_count'        # 29
```

---

## Sources and accuracy

- Every number was checked on **2026-12-31** against the official source listed for it (EUR-Lex, the European Commission's DG Migration and Home Affairs, the official ETIAS/EES website, the UK CAA and legislation.gov.uk).
- **Status fields matter.** ETIAS is `planned` (not collecting applications); the EES is `fully_operational` since 2026-04-10; Regulation (EU) 2026/2202 is adopted but **applies only from 2027-10-23**, so flights before that date follow the 2004 text.
- Dates shown with a source are the source's own publication date, not the date this repository was edited.
- This is a data summary, not legal, tax or immigration advice. Verify critical details against the official source before relying on them.

## Update policy

- Check the European Commission (DG HOME), EUR-Lex and the official ETIAS/EES websites each quarter, and whenever the Commission announces the ETIAS start date or amends the rules.
- When the ETIAS start date is announced, update `planned_start` (`quarter`, `exact_date`, `date_status`) and `status` in `data/etias.json`.
- When Regulation (EU) 2026/2202 starts to apply (2027-10-23), move the amended text into `current_law` and keep the historical 2004 figures.
- Bump `schema_version` only for breaking schema changes; add the date to `checked`.

## Contributing

Corrections are welcome — open an issue or a pull request.

- Change only the affected fields, keep the source ids valid (`data/sources.json`), and include the **official source URL** you verified against in the PR description.
- Run `python3 scripts/validate.py` before submitting — it checks the schemas, every source-id reference, counts and CSV/JSON parity.

## License

- **Data** (`data/*.json`, `data/*.csv`, `data/schema.md`, `schema/*.json`): [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-DATA.md) — https://creativecommons.org/licenses/by/4.0/
- **Code** (`scripts/validate.py`): [MIT](LICENSE).

Suggested attribution for data use:

> EU travel rules data (ETIAS, EES, Schengen 90/180, EU261/UK261) by **EuroCalc Lab / WiseLab** (https://github.com/hmmh180909-netizen/eu-schengen-etias-2027), licensed under CC BY 4.0 (checked 2026-12-31).

---

## Links

- EuroCalc Lab: https://eurocalc-lab.pages.dev/
- Schengen 90/180 day calculator: https://eurocalc-lab.pages.dev/
- EU261 & UK261 calculator: https://eurocalc-lab.pages.dev/eu261/
- ETIAS & city tourist tax calculator: https://eurocalc-lab.pages.dev/etias-cost/
- Repository: https://github.com/hmmh180909-netizen/eu-schengen-etias-2027
