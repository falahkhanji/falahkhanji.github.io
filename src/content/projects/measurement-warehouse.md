---
title: Marketing measurement warehouse
order: 1
question: How much of the revenue Google and Meta claim did Stripe actually collect?
summary: In a simulated retailer, Google and Meta claimed 1,760 sales and Stripe collected 1,138. This dbt warehouse finds the gap by channel, campaign and day.
stack: [dbt, Snowflake, DuckDB, SQL, Python, MetricFlow, GitHub Actions]
status: live
repo: ''
docs: ''
demo: ''
dataNote: Synthetic. Wadi & Weft is a fictional Dubai retailer, and a seeded generator writes every row in the shape of real Google, Meta, Apple Search Ads, Stripe, AppsFlyer and GA4 exports. No employer data.
---

<section class="hook bleed" aria-label="Key result">
<div class="hook-big">
<p class="hook-num">1.55&times;</p>
<p class="hook-lab">sales claimed by the ad platforms for every sale Stripe actually collected</p>
</div>
<div class="hook-bars">
<div class="hb-row"><p class="hb-name">Google Ads <b>1.45&times;</b></p>
<div class="hb-bar hb-claim" style="--w:100%"><span>1,148 claimed</span></div>
<div class="hb-bar hb-true" style="--w:69%"><span>792 verified</span></div></div>
<div class="hb-row"><p class="hb-name">Meta <b>1.77&times;</b></p>
<div class="hb-bar hb-claim" style="--w:53.3%"><span>612 claimed</span></div>
<div class="hb-bar hb-true" style="--w:30.1%"><span>346 verified</span></div></div>
</div>
<div class="hook-roas">
<p><span>Meta ROAS</span> <s>5.03</s> <b>2.70</b></p>
<p><span>Google ROAS</span> <s>6.86</s> <b>4.65</b></p>
</div>
<p class="hook-note">Synthetic data from a fictional retailer. Platform-claimed vs Stripe-verified paid web orders.</p>
</section>

<style>
.prose .bleed { width: min(calc(var(--max) - 3rem), calc(100vw - 3rem)); max-width: none; }
.hook { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.6fr); gap: 1.5rem 3rem; align-items: center; background: var(--surface); border: 1px solid var(--line); border-radius: var(--r-lg); padding: 2.25rem; margin: 0 0 2.5rem; }
.hook p { margin: 0; }
.hook-num { font: 800 clamp(4rem, 11vw, 7.5rem)/0.95 var(--font-display); color: var(--marginal); letter-spacing: -0.03em; animation: hk-in .8s ease both; }
.hook-lab { font-size: 1.1rem; color: var(--ink); margin-top: .6rem !important; max-width: 20rem; }
.hook-bars { display: grid; gap: 1.6rem; }
.hb-name { font: 700 1.05rem var(--font-display); margin-bottom: .45rem !important; }
.hb-name b { color: var(--marginal); margin-left: .4rem; }
.hb-bar { width: var(--w); min-width: 9.5rem; height: 2.1rem; border-radius: 6px; margin-top: .35rem; display: flex; align-items: center; padding: 0 .75rem; transform-origin: left; animation: hk-grow 1.1s cubic-bezier(.2,.7,.2,1) both; }
.hb-bar span { font: 600 .92rem var(--font-body); white-space: nowrap; }
.hb-claim { background: var(--marginal-soft); border: 1.5px dashed var(--marginal); }
.hb-true { background: var(--curve); animation-delay: .5s; }
.hb-true span { color: var(--surface); }
.hb-row:nth-child(2) .hb-claim { animation-delay: .3s; } .hb-row:nth-child(2) .hb-true { animation-delay: .8s; }
.hook-roas { grid-column: 1 / -1; display: flex; flex-wrap: wrap; gap: .75rem 2.5rem; border-top: 1px solid var(--line); padding-top: 1.25rem; }
.hook-roas p { font: 700 1.5rem var(--font-display); }
.hook-roas span { font: 600 .9rem var(--font-body); color: var(--muted); margin-right: .4rem; }
.hook-roas s { color: var(--muted); font-weight: 500; margin-right: .3rem; }
.hook-roas b { color: var(--curve); }
.hook-note { grid-column: 1 / -1; font-size: .85rem; color: var(--muted); }
.proof { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1rem; margin: 1.5rem 0; }
.proof div { background: var(--surface); border: 1px solid var(--line); border-radius: var(--r-lg); padding: 1.25rem; }
.proof b { display: block; font: 800 2.2rem/1 var(--font-display); color: var(--curve); margin-bottom: .4rem; }
.proof span { font-size: .95rem; color: var(--muted); }
.steps { list-style: none; padding: 0 !important; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; }
.steps li { border-top: 3px solid var(--curve); padding-top: .75rem; font-size: 1.02rem; }
.steps strong { display: block; font: 700 1.2rem var(--font-display); }
.cmo { font: 600 clamp(1.3rem, 2.6vw, 1.7rem)/1.35 var(--font-display); border-left: 4px solid var(--marginal); padding-left: 1.25rem; margin: 1rem 0 0; }
@keyframes hk-grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
@keyframes hk-in { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: none; } }
@media (max-width: 48rem) { .hook { grid-template-columns: 1fr; padding: 1.5rem; } .proof { grid-template-columns: repeat(2, minmax(0, 1fr)); } .steps { grid-template-columns: 1fr; } }
@media (prefers-reduced-motion: reduce) { .hb-bar, .hook-num { animation: none; } }
</style>

## What I built

<figure class="wf bleed">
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
.wf svg { width: 100%; height: auto; overflow: visible; min-width: 820px; }
.wf { overflow-x: auto; }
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


<ol class="steps bleed">
<li><strong>Stage</strong>16 raw sources cleaned once: typed, deduplicated, in UTC.</li>
<li><strong>Attribute</strong>Every order gets one channel: last non-direct visit within 30 days.</li>
<li><strong>Reconcile</strong>Platform claims vs Stripe revenue, by day, channel and campaign.</li>
</ol>

## Proof it holds up

<div class="proof bleed">
<div><b>220</b><span>dbt tests and checks passing</span></div>
<div><b>2</b><span>warehouses, same answer (DuckDB and Snowflake)</span></div>
<div><b>13</b><span>governed metrics in MetricFlow</span></div>
<div><b>10</b><span>marts with enforced contracts, rebuilt in CI on every pull request</span></div>
</div>

<figure class="bleed">
  <img src="../../images/warehouse-dag.png" alt="dbt lineage from 16 raw sources through staging, intermediate and mart models to two exposures" />
  <figcaption>The full dbt lineage, raw sources to marts.</figcaption>
</figure>

## What I'd tell a CMO

<p class="cmo">Stop adding up platform dashboards. Here they overstate sales by half, and unevenly: Meta looks almost twice as good as it is. Budget off one verified number per channel.</p>

## Limits

- The data is synthetic, and the warehouse uses the same attribution rule the generator used, so 1.55&times; shows the pipeline recovers a known answer. It isn't a market finding.
- Last-touch is one rule. The attribution comparison and calibrated MMM projects test whether it credits channels fairly.
- 323 iOS orders from paid installs show as organic in AppsFlyer. The warehouse reports that as seen and doesn't model the loss.
