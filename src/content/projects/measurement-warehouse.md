---
title: Marketing measurement warehouse
order: 1
question: How much of the revenue that Google and Meta claim did Stripe actually collect, by channel, campaign and day?
summary: A dbt project that ties every order to one channel with one attribution rule and checks platform claims against Stripe revenue. It runs on Snowflake and DuckDB with the same results, and CI rebuilds it from scratch on every pull request.
stack: [dbt, Snowflake, DuckDB, SQL, Python, MetricFlow, GitHub Actions]
status: live
repo: ''
docs: ''
demo: ''
dataNote: All data is synthetic. Wadi & Weft is a fictional Dubai retailer, and a seeded Python generator in the repo writes every row in the shape of real exports (Google Ads, Meta and Apple Search Ads CSVs, Stripe objects, AppsFlyer reports and the GA4 BigQuery export). Every number on this page describes the simulation, not a real business. No employer data is used.
---

## Approach

Wadi & Weft sells apparel and homeware on the web and in iOS and Android apps, to the UAE and Saudi Arabia. Its team reads return on ad spend off each platform's dashboard, and each platform counts any sale its ads touched, so the dashboards together report more ad-driven sales than the shop made.

<figure class="wf">
<svg viewBox="0 0 1200 392" role="img" aria-labelledby="wf-title wf-desc">
<title id="wf-title">What the warehouse does, from source files to metrics</title>
<desc id="wf-desc">Seven synthetic source files (storefront orders, Stripe payments, Google Ads, Meta Ads and Apple Search Ads exports, AppsFlyer installs and the GA4 export) are loaded into DuckDB locally or Snowflake. dbt builds 16 staging models, then intermediate models for attribution, sessions, FX and net revenue, then 10 marts with enforced contracts including the channel reconciliation. A semantic layer defines 13 metrics, and two planned exposures, a dashboard and an AI agent, read the marts. GitHub Actions rebuilds and tests everything on every pull request and push to main. The generator's answer key feeds tests only.</desc>
<defs><marker id="wf-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="wf-head" d="M 0 0 L 10 5 L 0 10 z" /></marker></defs>
<g class="wf-src"><rect x="10" y="14" width="170" height="34" rx="17" /><text x="26" y="36">Storefront orders</text></g>
<g class="wf-src"><rect x="10" y="58" width="170" height="34" rx="17" /><text x="26" y="80">Stripe payments</text></g>
<g class="wf-src"><rect x="10" y="102" width="170" height="34" rx="17" /><text x="26" y="124">Google Ads exports</text></g>
<g class="wf-src"><rect x="10" y="146" width="170" height="34" rx="17" /><text x="26" y="168">Meta Ads exports</text></g>
<g class="wf-src"><rect x="10" y="190" width="170" height="34" rx="17" /><text x="26" y="212">Apple Search Ads</text></g>
<g class="wf-src"><rect x="10" y="234" width="170" height="34" rx="17" /><text x="26" y="256">AppsFlyer installs</text></g>
<g class="wf-src"><rect x="10" y="278" width="170" height="34" rx="17" /><text x="26" y="300">GA4 export</text></g>
<g class="wf-box wf-1"><rect x="220" y="115" width="140" height="100" rx="12" /><text x="236" y="146" class="wf-t">Load</text><text x="236" y="172" class="wf-s">DuckDB locally</text><text x="236" y="192" class="wf-s">or Snowflake</text></g>
<g class="wf-box wf-2"><rect x="400" y="115" width="150" height="100" rx="12" /><text x="416" y="146" class="wf-t">Staging</text><text x="416" y="172" class="wf-s">16 models, UTC,</text><text x="416" y="192" class="wf-s">duplicates removed</text></g>
<g class="wf-box wf-3"><rect x="590" y="115" width="170" height="100" rx="12" /><text x="606" y="146" class="wf-t">Intermediate</text><text x="606" y="172" class="wf-s">Attribution, sessions,</text><text x="606" y="192" class="wf-s">FX, net revenue</text></g>
<g class="wf-box wf-4 wf-key"><rect x="800" y="115" width="160" height="100" rx="12" /><text x="816" y="146" class="wf-t">Marts</text><text x="816" y="172" class="wf-s">10 with contracts,</text><text x="816" y="192" class="wf-s">incl. reconciliation</text></g>
<g class="wf-box wf-5"><rect x="1000" y="40" width="190" height="100" rx="12" /><text x="1016" y="71" class="wf-t">Semantic layer</text><text x="1016" y="97" class="wf-s">13 metrics: ROAS, CAC,</text><text x="1016" y="117" class="wf-s">over-reporting ratio</text></g>
<g class="wf-box wf-5 wf-plan"><rect x="1000" y="190" width="190" height="100" rx="12" /><text x="1016" y="221" class="wf-t">Exposures</text><text x="1016" y="247" class="wf-s">Dashboard and AI agent</text></g>
<g class="wf-ci"><rect x="220" y="336" width="740" height="44" rx="12" /><text x="590" y="363" text-anchor="middle">GitHub Actions on every pull request: generate, validate, load, lint, dbt build, metrics, 10 analyses</text></g>
<g class="wf-src wf-truth"><rect x="10" y="341" width="170" height="34" rx="17" /><text x="26" y="363">Answer key, tests only</text></g>
<path class="wf-a wf-f" d="M180 31 C 200 31, 200 140, 218 140" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f" d="M180 75 C 200 75, 200 148, 218 148" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f" d="M180 119 C 200 119, 200 156, 218 156" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f" d="M180 163 L 218 163" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f" d="M180 207 C 200 207, 200 172, 218 172" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f" d="M180 251 C 200 251, 200 180, 218 180" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f" d="M180 295 C 200 295, 200 188, 218 188" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f wf-d2" d="M360 165 L 398 165" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f wf-d3" d="M550 165 L 588 165" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f wf-d4" d="M760 165 L 798 165" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f wf-d5" d="M960 150 C 980 150, 978 90, 998 90" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-f wf-d5" d="M960 180 C 980 180, 978 240, 998 240" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-t2" d="M180 358 L 218 358" marker-end="url(#wf-arrow)" />
<path class="wf-a wf-chk" d="M590 334 L 590 217" marker-end="url(#wf-arrow)" />
</svg>
<figcaption>All source data is synthetic. The same models build on DuckDB and Snowflake with matching results.</figcaption>
<style>
.wf svg { width: 100%; height: auto; overflow: visible; }
.wf .wf-src rect { fill: var(--surface); stroke: var(--muted); stroke-width: 1.2; stroke-dasharray: 4 4; }
.wf .wf-src text { fill: var(--ink); font: 600 13.5px var(--font-body); }
.wf .wf-truth rect { stroke: var(--marginal); }
.wf .wf-box rect { fill: var(--surface); stroke: var(--curve); stroke-width: 1.6; }
.wf .wf-key rect { stroke-width: 2.6; }
.wf .wf-plan rect { stroke-dasharray: 6 4; }
.wf .wf-t { fill: var(--ink); font: 700 16px var(--font-display); }
.wf .wf-s { fill: var(--muted); font: 400 12.5px var(--font-body); }
.wf .wf-ci rect { fill: none; stroke: var(--marginal); stroke-width: 1.4; }
.wf .wf-ci text { fill: var(--ink); font: 600 13px var(--font-body); }
.wf .wf-a { fill: none; stroke: var(--muted); stroke-width: 1.6; }
.wf .wf-head { fill: var(--muted); }
.wf .wf-f { stroke-dasharray: 6 7; animation: wf-flow 1.1s linear infinite; }
.wf .wf-d2 { animation-delay: -0.2s; } .wf .wf-d3 { animation-delay: -0.4s; } .wf .wf-d4 { animation-delay: -0.6s; } .wf .wf-d5 { animation-delay: -0.8s; }
.wf .wf-t2 { stroke: var(--marginal); stroke-dasharray: 2 6; animation: wf-flow 2.2s linear infinite; }
.wf .wf-chk { stroke: var(--marginal); animation: wf-pulse 2.4s ease-in-out infinite; }
.wf .wf-box rect, .wf .wf-src rect, .wf .wf-ci rect { animation: wf-lit .6s ease both; }
.wf .wf-1 rect { animation-delay: .2s; } .wf .wf-2 rect { animation-delay: .4s; } .wf .wf-3 rect { animation-delay: .6s; } .wf .wf-4 rect { animation-delay: .8s; } .wf .wf-5 rect { animation-delay: 1s; } .wf .wf-ci rect { animation-delay: 1.2s; }
@keyframes wf-flow { from { stroke-dashoffset: 26; } to { stroke-dashoffset: 0; } }
@keyframes wf-pulse { 0%, 100% { opacity: .45; } 50% { opacity: 1; } }
@keyframes wf-lit { from { opacity: .2; } to { opacity: 1; } }
.wf figcaption { font-size: .85rem; color: var(--muted); margin-top: .75rem; }
@media (prefers-reduced-motion: reduce) { .wf .wf-f, .wf .wf-t2, .wf .wf-chk, .wf rect { animation: none; } }
</style>
</figure>

1. **Stage** 16 sources once each in dbt: renamed, typed, converted to UTC, with ad spend in Fivetran `ad_reporting` column names so native connectors could replace the CSVs later.
2. **Attribute** every order with one rule: the last non-direct visit within 30 days from GA4 sessions, with checkout click ids and UTMs as the fallback. A `match_method` column records which evidence was used.
3. **Reconcile** platform-claimed conversions against Stripe-verified orders and net revenue in `fct_channel_reconciliation`, one row per day and channel. Ten marts carry enforced contracts, and a MetricFlow layer defines 13 metrics including verified ROAS, platform ROAS, CAC and the over-reporting ratio.

<figure>
  <img src="../../images/warehouse-dag.png" alt="dbt lineage from 16 raw sources through staging, intermediate and mart models to two planned exposures" />
  <figcaption>Model lineage from raw sources to marts and the two downstream exposures.</figcaption>
</figure>

### How it is tested

| What | Count |
|---|---|
| dbt checks passing on DuckDB / Snowflake | 220 / 218 (the 2 answer-key tests run on DuckDB only) |
| Data tests, including 3 custom and 2 against the answer key | 182 |
| Unit tests (attribution precedence and FX on the Dubai business date) | 2, covering 14 cases |
| Checks on the generated files before dbt runs | 23 |

CI on GitHub Actions generates the data, loads it into DuckDB, lints the SQL, runs `dbt build`, validates the metrics and runs ten business queries on every pull request and push to main. The same build on Snowflake gave identical row counts in all ten marts and cost under half a credit.

## Key result

| Channel | Purchases the platform claims | Verified web orders | Claimed ÷ verified | Platform ROAS | Verified ROAS |
|---|---:|---:|---:|---:|---:|
| Google Ads | 1,148 | 792 | 1.45 | 6.86 | 4.65 |
| Meta | 612 | 346 | 1.77 | 5.03 | 2.70 |
| Both | 1,760 | 1,138 | 1.547 | | |

In the simulation, the two platforms claim 1.547 times the paid web orders they drove, and Meta's ROAS falls by almost half once Stripe revenue replaces its own count. These are properties of the simulation. The 1.547 matches what the generator built in partly by construction, because both use the same attribution rule; the match shows the pipeline recovers a known rule from messy inputs.

## What I'd tell a CMO

Don't add up the platform dashboards. Here they overstate paid web orders by about half, and the overstatement isn't the same for every channel, so it changes which channel looks best. Budget off one verified number per channel, and treat the platform figures as each vendor's opinion of itself.

## Limitations and next steps

- All data is simulated, so the numbers show what the warehouse can measure, not what any real retailer would find.
- Last non-direct touch is one rule among several. Whether it gives each channel fair credit needs an incrementality test; the attribution comparison and calibrated MMM projects pick that up.
- 323 iOS app orders came from paid installs that AppsFlyer recorded as organic. The warehouse reports what the attribution tool sees and doesn't model that loss.
- Next: BigQuery versions of the cross-database macros, Fivetran connectors in place of the CSV loads, and published dbt docs.
