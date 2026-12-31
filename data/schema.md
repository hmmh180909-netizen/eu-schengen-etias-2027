# Data schema — EU Schengen · ETIAS · EES · EU261 Open Data v1.0.0

All files are UTF-8. JSON data is licensed **CC BY 4.0** (attribution: *EuroCalc Lab / WiseLab, https://eurocalc-lab.pages.dev/*). Dates are ISO-8601 (`YYYY-MM-DD`); `checked` is the date the value was verified against the official source.

**Source references.** Every `sources` array holds ids that resolve to `data/sources.json` (`id` → `url`, `title`, `publisher`, `published`, `type`). `type` is `official` (an EU or UK institution) or `companion` (the EuroCalc Lab calculator page using the data).

---

## `data/etias.json`

| Field | Type | Description |
|---|---|---|
| `schema_version` | string | `"1.0.0"` |
| `dataset` | string | `"etias"` |
| `title`, `description` | string | dataset title and summary |
| `checked` | date | `"2026-12-31"` |
| `license` | string | `"CC-BY-4.0"` |
| `homepage` | URL | companion calculator page (`https://eurocalc-lab.pages.dev/etias-cost/`) |
| `repository` | URL | this GitHub repository |
| `status` | enum | `planned` · `in_operation` · `suspended` — `planned` on 2026-12-31 |
| `status_note` | string | one-paragraph status statement |
| `planned_start` | object | `quarter` (`"2027-Q2"`), `exact_date` (`null` until announced), `date_status` (`planned_not_announced` · `announced`), `statement`, `basis`, `sources` |
| `legal_framework` | object | `regulation` (Reg. (EU) 2018/1240), `fee_amendment` (Delegated Reg. (EU) 2025/1411), `sources` |
| `fee` | object | `amount` (20), `currency` (`EUR`), `per` (`application`), `previous_amount` (7), `previous_amount_currency`, `legal_basis`, `sources` |
| `fee_exemptions[]` | array | `id` (`age_under_18` · `age_above_70` · `family_member_of_eu_national`), `rule`, `sources` |
| `authorisation` | object | `validity_years` (3), `validity_rule`, `linked_to`, `stay_limit`, `cyprus_rule`, `not_a_visa`, `sources` |
| `processing` | object | `typical`, `decision_within_days` (4), `extended_for_additional_info_days` (14), `extended_for_interview_days` (30), `sources` |
| `application_channels[]` | array | `name`, `url`, `official` |
| `travel_document_rules[]` | array | `rule`, `sources` |
| `countries_requiring_etias_count` | integer | `30` |
| `countries_requiring_etias[]` | array | `code` (ISO 3166-1 alpha-2), `name`, `schengen_member` (false for Cyprus), `note` |
| `visa_exempt_nationalities_count` | integer | `59` |
| `visa_exempt_nationalities[]` | array of string | nationalities/territories that need an ETIAS authorisation (official list) |
| `visa_exempt_note` | string | note on special travel-document conditions |
| `update_history[]` | array | `date`, `change`, `sources` |
| `sources` | array | source ids used by the file |

---

## `data/ees.json`

| Field | Type | Description |
|---|---|---|
| `schema_version`, `dataset` | string | `"1.0.0"`, `"ees"` |
| `title`, `description`, `checked`, `license`, `homepage`, `repository` | — | as above |
| `status` | enum | `planned` · `progressive` · `fully_operational` — `fully_operational` on 2026-12-31 |
| `operational_since` | date | `"2026-04-10"` |
| `progressive_start` | date | `"2025-10-12"` |
| `legal_framework` | object | `regulation` (Reg. (EU) 2017/2226), `progressive_start` (Reg. (EU) 2025/1534), `start_date_decision` (Implementing Decision (EU) 2025/1544), `sources` |
| `timeline[]` | array | `date`, `type` (`legislation` · `decision` · `start` · `milestone` · `operational` · `announcement`), `event`, `sources` |
| `what_it_records[]` | array of string | data recorded in the EES |
| `records_sources` | array | source ids for `what_it_records` |
| `applies_to` | object | `who`, `stay_definition`, `what_is_registered`, `stamping`, `sources` |
| `countries_using_ees_count` | integer | `28` (as listed on the official EES website) |
| `countries_using_ees[]` | array | `code`, `name` |
| `countries_using_ees_note` | string | explains the 28-name list vs. the page's "29 European countries" wording (Liechtenstein not listed) |
| `exemptions[]` | array | `id`, `rule` — 10 exemption categories |
| `exemptions_legal_base` | string | `Article 2(3) of Regulation (EU) 2017/2226` |
| `exemptions_sources` | array | source ids |
| `sources` | array | source ids used by the file |

---

## `data/schengen-90-180.json`

| Field | Type | Description |
|---|---|---|
| `schema_version`, `dataset` | string | `"1.0.0"`, `"schengen-90-180"` |
| `title`, `description`, `checked`, `license`, `homepage`, `repository` | — | as above (`homepage` = `https://eurocalc-lab.pages.dev/`) |
| `rule` | object | `id`, `max_days` (90), `window_days` (180), `area`, `statement`, `calculation_method`, `entry_and_exit_days_count` (true), `resets_on_1_january` (false), `rolling_window` (true), `applies_in`, `legal_basis` (Reg. (EU) 2016/399 Art. 6(1)–(2)), `sources` |
| `member_count` | integer | `29` |
| `members[]` | array | `code`, `name`, `eu_member` (bool), `joined_schengen_year` (year internal border controls were abolished), `full_membership_from` (date or null — Bulgaria and Romania `2025-01-01`), `note`, `sources` |
| `not_in_schengen[]` | array | `code`, `name`, `note`, `sources` — Ireland, Cyprus |
| `exceptions[]` | array | `id`, `rule` — residence permits / long-stay visas, EU citizens and family, Cyprus ETIAS rule |
| `exceptions_sources` | array | source ids |
| `etias_country_count` | integer | `30` |
| `etias_country_note` | string | ETIAS = 29 Schengen + Cyprus; ETIAS does not change 90/180 |
| `calculator_url` | URL | `https://eurocalc-lab.pages.dev/` |
| `sources` | array | source ids used by the file |

`joined_schengen_year` follows the European Commission's "History of Schengen" timeline (the year internal border controls were abolished); `full_membership_from` is added where membership completed later (Bulgaria and Romania: air/sea 31 March 2024, land 1 January 2025).

---

## `data/eu261-tiers.json`

| Field | Type | Description |
|---|---|---|
| `schema_version`, `dataset` | string | `"1.0.0"`, `"eu261-tiers"` |
| `title`, `description`, `checked`, `license`, `homepage`, `repository` | — | as above (`homepage` = `https://eurocalc-lab.pages.dev/eu261/`) |
| `common_rules[]` | array | `id`, `rule`, `sources` — three-hour arrival-delay trigger, extraordinary circumstances, care thresholds, refund after 5 hours, great-circle distance |
| `regimes[]` | array | one object per regime (see below) |
| `sources` | array | source ids used by the file |

### Regime object (`regimes[]`)

| Field | Type | Description |
|---|---|---|
| `id` | enum | `eu261` · `uk261` |
| `name`, `full_name` | string | short and long name |
| `currency` | enum | `EUR` · `GBP` |
| `scope` | string | geographic / carrier scope |
| `scope_sources` | array | source ids |
| `current_law` | object | `instrument`, `applies_to_flights`, `sources` |
| `amendment_2026_2202` | object or null | only for `eu261`: `instrument`, `published` (`2026-10-02`), `entered_into_force` (`2026-10-22`), `applies_from` (`2027-10-23`), `compensation_amounts_unchanged` (true), `sources`, `changes[]` (12 plain-text changes) |
| `tiers[]` | array (3) | `band` (`1`/`2`/`3`), `label`, `distance_km_min`, `distance_km_max` (null = open-ended), `intra_eu_only`, `amount`, `currency`, `arrival_delay_trigger_hours` (3), `reduction_50pct_if_arrival_within_hours` (2/3/4), `assistance_at_departure_delay_hours` (2/3/4), `rule`, `effective_from`, `applies_after_2027`, `amount_if_arrival_3_to_4_hours_late` (UK band 3 only: 260), `sources` |

---

## `data/sources.json`

| Field | Type | Description |
|---|---|---|
| `schema_version`, `title`, `checked`, `note` | — | metadata |
| `sources[]` | array | `id` (snake_case), `title`, `publisher`, `url` (https), `published` (date or null), `checked` (date), `type` (`official` · `companion`), `note` |

---

## CSV exports

| File | One row per | Columns |
|---|---|---|
| `data/etias.csv` | ETIAS fact | `section, field, value, unit, note, sources` |
| `data/ees-timeline.csv` | timeline event | `date, type, event, sources` |
| `data/schengen-members.csv` | Schengen member | `country_code, country, eu_member, joined_schengen_year, full_membership_from, note, sources` |
| `data/eu261-tiers.csv` | compensation tier | `regime, band, label, distance_km_min, distance_km_max, amount, currency, arrival_delay_trigger_hours, reduction_50pct_if_arrival_within_hours, assistance_at_departure_delay_hours, effective_from, rule, sources` |
| `data/sources.csv` | source | `id, title, publisher, url, published, checked, type, note` |

Multiple source ids in a CSV cell are separated by `;`. Empty cells stand for `null`.

---

## Versioning

- `1.0.0` (2026-12-31) — first public release: ETIAS, EES, Schengen 90/180, EU261/UK261 incl. Regulation (EU) 2026/2202.
- Breaking schema changes bump the major version; new fields bump the minor version.
