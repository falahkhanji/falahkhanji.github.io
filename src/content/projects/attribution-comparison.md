---
title: Attribution model comparison
order: 2
question: Does the attribution model you pick change where you'd put the budget?
summary: Eight attribution models run on the same 1,774 verified web orders from the measurement warehouse, compared by channel, by Meta campaign type and by lookback window.
stack: [Python, SQL, dbt, DuckDB, Markov chains, Shapley values]
status: live
repo: 'https://github.com/falahkhanji/marketing-measurement-warehouse/tree/main/analyses/attribution_comparison'
docs: ''
demo: ''
dataNote: Synthetic. The orders and visits come from the measurement warehouse, where a seeded generator writes every row for Wadi & Weft, a fictional Dubai retailer. No employer data.
---

## Summary

1. Inside Meta, the model decides the answer on a 30-day lookback. First touch puts prospecting ahead of retargeting on ROAS, 2.14 to 0.55. Last non-direct puts retargeting ahead, 6.46 to 1.30.
2. Between platforms, the ranking holds. Google Ads has a higher ROAS than Meta under all eight models, but brand search carries much of that lead. Without it, last non-direct gives 2.80 to 2.70.
3. The lookback window can change the answer too, mostly under first touch. At 7 days the ranking inside Meta no longer flips: retargeting leads under first touch as well, 2.79 to 1.82.
4. 990 of the 1,774 orders had a single visit, so a credit rule has nothing to split on them.

<figure class="bleed fig">
<div class="ab" role="img" aria-label="Bar chart of Meta ROAS. First touch: prospecting 2.14, retargeting 0.55. Last non-direct: prospecting 1.30, retargeting 6.46.">
<div class="ab-row"><p>First touch</p>
<div class="ab-bars"><div class="ab-bar pro" style="--w:33.2%"></div><span>2.14 prospecting</span>
<div class="ab-bar ret" style="--w:8.5%"></div><span>0.55 retargeting</span>
</div></div>
<div class="ab-row"><p>Last non-direct</p>
<div class="ab-bars"><div class="ab-bar pro" style="--w:20.2%"></div><span>1.30 prospecting</span>
<div class="ab-bar ret" style="--w:100.0%"></div><span>6.46 retargeting</span>
</div></div>
</div>
<figcaption><b>Figure 1.</b> Verified ROAS of Meta's web campaigns under two rules, 30-day lookback. The orders and the spend are the same in both. Synthetic data.</figcaption>
</figure>

## Problem

The [measurement warehouse](../measurement-warehouse) matches each web order to a successful Stripe charge, which is what "verified" means here, then gives it to one channel with one rule, last non-direct touch. That leaves open how much of the result comes from the rule, and whether another reasonable rule would move the budget somewhere else.

## Method

Each order's path is every GA4 visit by the same browser in the 30 days before the order. Every model except Markov then splits one order's credit, and its net revenue, across that path. Markov works on totals across all paths.

| Model | How it splits an order |
|---|---|
| First touch, last touch | All credit to the first or the last visit |
| Last non-direct | All credit to the last visit that wasn't direct. The warehouse's rule |
| Linear | Equal credit to every visit |
| Time decay | More credit to recent visits, with a 7-day half-life |
| Position 40/20/40 | 40% to the first visit, 40% to the last, 20% shared by the rest |
| Markov | Share of conversions lost when a channel is removed, using paths that converted and paths that didn't |
| Shapley | A channel's average marginal contribution across combinations of channels |

ROAS is credited net revenue divided by web campaign spend. Markov's ROAS assumes the same average order value for every channel. Direct visits count as touches in every model except last non-direct.

## Validation

| Check | Result |
|---|---|
| Last non-direct against the warehouse | Same channel on all 1,774 orders, including 792 for Google and 346 for Meta. Five orders with no recorded visit take the warehouse's channel |
| Second implementation written separately from the same specification | Same orders and ROAS for all eight models |
| Shapley shortcut against a full calculation over every channel combination | Identical |
| First orders only: 57 repeat orders by returning customers removed | Google stays ahead in all eight models, and the Meta ranking still flips |
| Direct visits ignored when another channel is on the path | Google stays ahead in all eight models, and the Meta ranking still flips |

## Results

| Model | Google orders | Meta orders | Google ROAS | Meta ROAS |
|---|---:|---:|---:|---:|
| First touch | 949 | 215 | 5.56 | 1.71 |
| Last touch | 696 | 278 | 4.08 | 2.18 |
| Last non-direct | 792 | 346 | 4.65 | 2.70 |
| Linear | 803 | 256 | 4.70 | 2.03 |
| Time decay | 772 | 265 | 4.53 | 2.09 |
| Position 40/20/40 | 815 | 249 | 4.77 | 1.97 |
| Markov | 671 | 303 | 3.99 | 2.41 |
| Shapley | 800 | 253 | 4.67 | 2.00 |

Google's ROAS depends heavily on brand search, which mostly reaches people already looking for the shop. The table below splits it out for six of the eight models, because Markov and Shapley were run by channel only. Google stays ahead in all six, narrowly under last touch and last non-direct.

| Rule | Google brand search | Google without brand | Meta |
|---|---:|---:|---:|
| First touch | 15.65 | 3.61 | 1.71 |
| Position 40/20/40 | 14.38 | 2.92 | 1.97 |
| Linear | 14.16 | 2.87 | 2.03 |
| Time decay | 13.92 | 2.71 | 2.09 |
| Last touch | 13.44 | 2.27 | 2.18 |
| Last non-direct | 14.21 | 2.80 | 2.70 |

Within Meta, prospecting is one Advantage+ Shopping campaign, which also reaches some past visitors, and retargeting is two abandoned-cart campaigns. Only first touch favours prospecting. The other five rules favour retargeting, and all five give credit to later visits, which is where retargeting appears. So their agreement says little about whether retargeting works.

<figure class="bleed fig">
<p class="key"><span><i class="pro"></i>Prospecting</span><span><i class="ret"></i>Retargeting</span></p>
<div class="scroll"><svg class="db" viewBox="0 0 680 314" role="img" aria-label="ROAS of prospecting and retargeting under six rules. Only first touch puts prospecting ahead."><line class="g" x1="170.0" x2="170.0" y1="8" y2="288"/><text class="t" x="170.0" y="308" text-anchor="middle">0</text><line class="g" x1="240.0" x2="240.0" y1="8" y2="288"/><text class="t" x="240.0" y="308" text-anchor="middle">1</text><line class="g" x1="310.0" x2="310.0" y1="8" y2="288"/><text class="t" x="310.0" y="308" text-anchor="middle">2</text><line class="g" x1="380.0" x2="380.0" y1="8" y2="288"/><text class="t" x="380.0" y="308" text-anchor="middle">3</text><line class="g" x1="450.0" x2="450.0" y1="8" y2="288"/><text class="t" x="450.0" y="308" text-anchor="middle">4</text><line class="g" x1="520.0" x2="520.0" y1="8" y2="288"/><text class="t" x="520.0" y="308" text-anchor="middle">5</text><line class="g" x1="590.0" x2="590.0" y1="8" y2="288"/><text class="t" x="590.0" y="308" text-anchor="middle">6</text><line class="g" x1="660.0" x2="660.0" y1="8" y2="288"/><text class="t" x="660.0" y="308" text-anchor="middle">7</text><text class="r" x="0" y="44.0">First touch</text><line class="k" x1="208.4" x2="320.1" y1="39.0" y2="39.0"/><circle class="pro" cx="320.1" cy="39.0" r="7"/><text class="v" x="320.1" y="27.0" text-anchor="middle">2.14</text><circle class="ret" cx="208.4" cy="39.0" r="7"/><text class="v" x="208.4" y="27.0" text-anchor="middle">0.55</text><text class="r" x="0" y="90.0">Position 40/20/40</text><line class="k" x1="278.4" x2="388.1" y1="85.0" y2="85.0"/><circle class="pro" cx="278.4" cy="85.0" r="7"/><text class="v" x="278.4" y="73.0" text-anchor="middle">1.55</text><circle class="ret" cx="388.1" cy="85.0" r="7"/><text class="v" x="388.1" y="73.0" text-anchor="middle">3.12</text><text class="r" x="0" y="136.0">Linear</text><line class="k" x1="278.5" x2="401.5" y1="131.0" y2="131.0"/><circle class="pro" cx="278.5" cy="131.0" r="7"/><text class="v" x="278.5" y="119.0" text-anchor="middle">1.55</text><circle class="ret" cx="401.5" cy="131.0" r="7"/><text class="v" x="401.5" y="119.0" text-anchor="middle">3.31</text><text class="r" x="0" y="182.0">Time decay</text><line class="k" x1="268.8" x2="443.6" y1="177.0" y2="177.0"/><circle class="pro" cx="268.8" cy="177.0" r="7"/><text class="v" x="268.8" y="165.0" text-anchor="middle">1.41</text><circle class="ret" cx="443.6" cy="177.0" r="7"/><text class="v" x="443.6" y="165.0" text-anchor="middle">3.91</text><text class="r" x="0" y="228.0">Last touch</text><line class="k" x1="238.1" x2="550.0" y1="223.0" y2="223.0"/><circle class="pro" cx="238.1" cy="223.0" r="7"/><text class="v" x="238.1" y="211.0" text-anchor="middle">0.97</text><circle class="ret" cx="550.0" cy="223.0" r="7"/><text class="v" x="550.0" y="211.0" text-anchor="middle">5.43</text><text class="r" x="0" y="274.0">Last non-direct</text><line class="k" x1="261.3" x2="622.3" y1="269.0" y2="269.0"/><circle class="pro" cx="261.3" cy="269.0" r="7"/><text class="v" x="261.3" y="257.0" text-anchor="middle">1.30</text><circle class="ret" cx="622.3" cy="269.0" r="7"/><text class="v" x="622.3" y="257.0" text-anchor="middle">6.46</text></svg></div>
<figcaption><b>Figure 2.</b> Verified ROAS of Meta prospecting and retargeting under six rules, 30-day lookback. Markov and Shapley were run by channel only. Synthetic data.</figcaption>
</figure>

### Lookback window

Meta ROAS, prospecting to retargeting, with only the visits from the last 7, 14 or 30 days:

| Lookback | First touch | Last non-direct | Ranking flips |
|---|---|---|---|
| 7 days | 1.82 to 2.79 | 1.23 to 6.32 | No |
| 14 days | 2.02 to 1.34 | 1.29 to 6.43 | Yes |
| 30 days | 2.14 to 0.55 | 1.30 to 6.46 | Yes |

First touch means the first visit inside the window. A 7-day window often cuts off the visit that brought someone in, so retargeting becomes the first touch: it gets 99 orders under that rule at 7 days and 18 at 30. Google stays ahead of Meta in all eight models at every window.

These are properties of the simulation, not findings about a real business.

## Recommendation

Choose the model by the decision it feeds.

| Decision | What to use |
|---|---|
| Bids inside one platform | That platform's own attribution |
| Prospecting or retargeting | First touch and last non-direct together, then a holdout test before moving money |
| Budget across channels | Marketing mix modelling, calibrated with experiments |
| Board reporting | One fixed rule on verified orders |

Set the lookback window before comparing rules. Two rules that disagree show where a holdout is most needed. Two that agree still don't prove the ads work, so run one before moving the money either way.

## Limitations

- All data is synthetic, and the generator labels each order's true channel with last non-direct touch. The comparison shows how far the models disagree. It can't show which one is most accurate.
- The flip inside Meta is partly built in. The generator sends retargeting almost entirely to people who have already visited, so first touch rarely credits it. The generator also sets how soon people return, so the window where the flip disappears won't carry over to a real account.
- First touch credits retargeting with only 18 orders at 30 days, so the 0.55 is a rough figure.
- ROAS here is an average over the whole period. A budget decision depends on what the next dirham would return, which these figures don't show.
- Only site visits count. Ad views get no credit, which works against Meta.
- GA4 logins aren't recorded, so a returning customer is only visible through an earlier web order in the data.
- 632 orders fall too early in the data for a full 30-day history, so their first visit may be missing.
- Every attribution model describes the path to an order. None of them shows what would have happened without the ads.

<style>
.prose .bleed { width: min(calc(var(--max) - 3rem), calc(100vw - 3rem)); max-width: none; }
.prose .fig { margin: 2rem 0 2.5rem; }
.prose .fig figcaption b { color: var(--ink); }
.ab { border-top: 2px solid var(--ink); border-bottom: 1px solid var(--line); padding: 1.25rem 0; display: grid; gap: 1.75rem; }
.ab-row { display: grid; grid-template-columns: 9rem minmax(0, 1fr); gap: 1.25rem; align-items: center; }
.ab-row p { margin: 0; font: 600 1.05rem var(--font-body); }
.ab-bars { display: grid; grid-template-columns: minmax(0, 1fr) 9.5rem; gap: .4rem .9rem; align-items: center; }
.ab-bars span { font-size: .95rem; color: var(--muted); font-variant-numeric: tabular-nums; }
.ab-bar { width: var(--w); height: 1.4rem; border-radius: 0 4px 4px 0; }
.ab-bar.pro, .key .pro { background: var(--curve); }
.ab-bar.ret, .key .ret { background: var(--marginal); }
.key { display: flex; gap: 1.5rem; margin: 0 0 .5rem; font-size: .95rem; }
.key span { display: inline-flex; align-items: center; gap: .5rem; }
.key i { width: .8rem; height: .8rem; border-radius: 50%; }
.scroll { overflow-x: auto; }
.db { display: block; width: 100%; min-width: 34rem; max-width: 56rem; height: auto; }
.db text { font-family: var(--font-body); fill: var(--ink); }
.db .r { font-size: 14px; font-weight: 500; }
.db .v { font-size: 13px; font-weight: 600; }
.db .t { font-size: 12px; fill: var(--muted); }
.db .g { stroke: var(--line); stroke-width: 1; }
.db .k { stroke: var(--muted); stroke-width: 2; opacity: .5; }
.db circle { stroke: var(--paper); stroke-width: 2; }
.db .pro { fill: var(--curve); }
.db .ret { fill: var(--marginal); }
@media (max-width: 56rem) {
  .ab-row { grid-template-columns: 1fr; gap: .5rem; }
  .ab-bars { grid-template-columns: minmax(0, 1fr) 8.5rem; }
}
</style>
