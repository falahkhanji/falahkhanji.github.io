---
title: Marketing measurement warehouse
order: 1
question: How much of the revenue Google and Meta claim did Stripe actually collect?
summary: A dbt warehouse that reconciles ad-platform conversion claims against payment-verified orders, by channel, campaign and day. Built and validated on a simulated retailer with a known answer.
stack: [dbt, Snowflake, DuckDB, SQL, Python, MetricFlow, GitHub Actions]
status: live
repo: 'https://github.com/falahkhanji/marketing-measurement-warehouse'
docs: ''
demo: ''
app: 'https://marketing-measurement-dashboard.streamlit.app/'
dataNote: Synthetic. Wadi & Weft is a fictional Dubai retailer, and a seeded generator writes every row in the shape of real Google, Meta, Apple Search Ads, Stripe, AppsFlyer and GA4 exports. No employer data.
---

## Summary

1. For every 100 paid web orders Google Ads and Meta reported, Stripe verified 65. The combined over-reporting ratio is 1.547.
2. The gap differs by channel. Google Ads over-reports by 1.45&times; and Meta by 1.77&times;, so Meta's ROAS falls from 5.03 to 2.70 on verified revenue while Google's falls from 6.86 to 4.65.
3. The warehouse recovers the simulation's known answer exactly and gives identical results on DuckDB and Snowflake.

<figure class="bleed fig">
<div class="cmp" role="img" aria-label="Bar chart. Google Ads: 1,148 claimed, 792 verified. Meta: 612 claimed, 346 verified.">
<div class="cmp-row"><p class="cmp-ch">Google Ads</p>
<div class="cmp-bars"><div class="cmp-bar claim" style="--w:100%"></div><span>1,148 claimed</span>
<div class="cmp-bar ver" style="--w:69%"></div><span>792 verified</span></div><p class="cmp-r">1.45&times;</p></div>
<div class="cmp-row"><p class="cmp-ch">Meta</p>
<div class="cmp-bars"><div class="cmp-bar claim" style="--w:53.3%"></div><span>612 claimed</span>
<div class="cmp-bar ver" style="--w:30.1%"></div><span>346 verified</span></div><p class="cmp-r">1.77&times;</p></div>
</div>
<figcaption><b>Figure 1.</b> Paid web orders claimed by each platform against orders verified in Stripe, full simulation period. Synthetic data.</figcaption>
</figure>

## Problem

Wadi & Weft sells on the web and in iOS and Android apps in the UAE and Saudi Arabia. Its team reads ROAS from each platform's dashboard. Each platform credits itself for any sale its ads touched, so the dashboards together report more ad-driven sales than the business made, and budget follows the inflated numbers.

## Definitions

| Term | Meaning on this page |
|---|---|
| Claimed conversions | Purchases a platform attributes to its own ads in its reporting export |
| Verified order | A paid web order with a successful Stripe charge, attributed to that channel by the warehouse |
| Attribution rule | Last non-direct GA4 session within 30 days of the order; checkout click ids and UTMs as fallback |
| Over-reporting ratio | Claimed conversions divided by verified orders |
| Platform ROAS / verified ROAS | Revenue the platform reports, or Stripe net revenue, divided by ad spend |

## Method

<figure class="bleed fig">
<ol class="flow">
<li><b>Source exports</b><span>7 systems: storefront, Stripe, Google Ads, Meta, Apple Search Ads, AppsFlyer, GA4</span></li>
<li><b>Staging</b><span>16 models, one per source table. Typed, deduplicated, UTC</span></li>
<li><b>Attribution</b><span>One channel per order, with the evidence used recorded</span></li>
<li><b>Reconciliation</b><span>10 marts with enforced contracts, by day, channel and campaign</span></li>
<li><b>Metrics</b><span>13 MetricFlow metrics, including verified ROAS and CAC</span></li>
</ol>
<figcaption><b>Figure 2.</b> Pipeline overview. The same dbt project runs on DuckDB locally and on Snowflake.</figcaption>
</figure>

1. Load the raw exports unchanged into DuckDB or Snowflake. Ad spend uses Fivetran `ad_reporting` column names so native connectors can replace the files later.
2. Stage each source once: rename, cast, convert to UTC and remove duplicates.
3. Attribute every order with one rule. A `match_method` column records whether a gclid, fbclid, UTM, GA4 client id or AppsFlyer id decided the channel, so any channel's credit can be audited.
4. Reconcile claimed conversions against verified orders and net revenue in `fct_channel_reconciliation`, one row per day and channel.

## Validation

| Check | Result |
|---|---|
| Known answer: the generator writes the true channel of every order to a file the models never read | Warehouse ratio 1.547 equals the generator's 1.547 |
| Cross-warehouse: full build on DuckDB and on Snowflake | Identical row counts in all 10 marts, same ratio |
| dbt tests | 220 passing on DuckDB, 218 on Snowflake (2 answer-key tests run on DuckDB only) |
| Unit tests on attribution precedence and FX on the Dubai business date | 14 cases passing |
| CI | Every pull request regenerates the data, lints the SQL and rebuilds from scratch on GitHub Actions |

The known-answer match is partly by construction: the generator and the warehouse use the same attribution rule. It shows the pipeline recovers a rule correctly from messy, duplicated, multi-timezone inputs. It does not show that the rule credits channels fairly.

## Results

| Channel | Claimed | Verified | Ratio | Platform ROAS | Verified ROAS |
|---|---:|---:|---:|---:|---:|
| Google Ads | 1,148 | 792 | 1.45 | 6.86 | 4.65 |
| Meta | 612 | 346 | 1.77 | 5.03 | 2.70 |
| Both | 1,760 | 1,138 | 1.547 | | |

These are properties of the simulation, not findings about a real business.

The same figures are served by a [Streamlit dashboard](https://marketing-measurement-dashboard.streamlit.app/) on the marts, with date and channel filters. Its tabs cover reconciliation by channel, weekly trends, campaigns and the attribution audit trail. A CI test renders the app and checks that its headline ratio equals the warehouse's.

<figure class="bleed fig">
  <video class="tour" autoplay muted loop playsinline preload="metadata" poster="../../images/dashboard-tour.jpg" aria-label="Screen recording of the Streamlit dashboard moving through its Reconciliation, Trend, Campaigns and Attribution audit tabs">
    <source src="../../images/dashboard-tour.mp4" type="video/mp4" />
  </video>
  <script>if (matchMedia('(prefers-reduced-motion: reduce)').matches) document.querySelectorAll('video.tour').forEach(v => { v.removeAttribute('autoplay'); v.pause(); v.controls = true; });</script>
  <figcaption><b>Figure 3.</b> The Streamlit dashboard: reconciliation, weekly trend, campaigns and attribution audit. Synthetic data. <a href="https://marketing-measurement-dashboard.streamlit.app/">Open the live dashboard</a>.</figcaption>
</figure>

## Recommendation

Don't sum platform dashboards. Fund channels on one verified number per channel, and treat platform-reported ROAS as each vendor's view of itself. Because over-reporting differs by channel, it changes the ranking as well as the totals.

## Limitations

- All data is synthetic.
- Last non-direct touch is one rule among several. The [attribution comparison](../attribution-comparison) shows how much the answer changes under seven others. Whether any rule credits channels fairly needs incrementality testing.
- 323 iOS app orders came from paid installs that AppsFlyer recorded as organic. The warehouse reports what the attribution tool sees and doesn't model that loss.

## Appendix: model lineage

<figure class="bleed fig">
  <img src="../../images/warehouse-dag.png" alt="dbt lineage from 16 raw sources through staging, intermediate and mart models to two exposures" />
  <figcaption><b>Figure 4.</b> Full dbt lineage from raw sources to marts and exposures.</figcaption>
</figure>

<style>
.prose .bleed { width: min(calc(var(--max) - 3rem), calc(100vw - 3rem)); max-width: none; }
.prose .fig { margin: 2rem 0 2.5rem; }
.prose .fig figcaption { font-size: .9rem; }
.prose .fig figcaption b { color: var(--ink); }
.prose video.tour { display: block; width: 100%; height: auto; border: 1px solid var(--line); border-radius: var(--r-lg); background: var(--surface); }
.prose table { font-size: .95rem; }
.cmp { border-top: 2px solid var(--ink); border-bottom: 1px solid var(--line); padding: 1.25rem 0; display: grid; gap: 1.5rem; }
.cmp-row { display: grid; grid-template-columns: 9rem minmax(0, 1fr) 5rem; gap: 1.25rem; align-items: center; }
.cmp-row p { margin: 0; }
.cmp-ch { font: 600 1.05rem var(--font-body); }
.cmp-r { font: 700 1.5rem var(--font-display); text-align: right; }
.cmp-bars { display: grid; grid-template-columns: minmax(0, 1fr) 8.5rem; gap: .4rem .9rem; align-items: center; }
.cmp-bars span { font-size: .95rem; color: var(--muted); font-variant-numeric: tabular-nums; }
.cmp-bar { width: var(--w); height: 1.4rem; border-radius: 3px; }
.cmp-bar.claim { background: var(--line); border: 1px solid var(--muted); }
.cmp-bar.ver { background: var(--curve); }
.flow { list-style: none; padding: 0 !important; margin: 0; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 2rem; counter-reset: f; }
.flow li { position: relative; background: var(--surface); border: 1px solid var(--line); border-top: 3px solid var(--curve); border-radius: 6px; padding: 1rem; margin: 0; }
.flow li:not(:last-child)::after { content: ''; position: absolute; right: -1.6rem; top: 50%; border: .45rem solid transparent; border-left: .6rem solid var(--muted); transform: translateY(-50%); }
.flow b { display: block; font: 700 1.1rem var(--font-display); margin-bottom: .35rem; }
.flow span { font-size: .93rem; color: var(--muted); line-height: 1.45; }
@media (max-width: 56rem) {
  .flow { grid-template-columns: 1fr; gap: 1.4rem; }
  .flow li:not(:last-child)::after { right: auto; left: 1.5rem; top: auto; bottom: -1.25rem; transform: none; border: .4rem solid transparent; border-top: .55rem solid var(--muted); }
  .cmp-row { grid-template-columns: 1fr auto; }
  .cmp-bars { grid-column: 1 / -1; grid-row: 2; grid-template-columns: minmax(0, 1fr) 7.5rem; }
}
</style>
