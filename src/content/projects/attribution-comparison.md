---
title: Attribution model comparison
order: 2
question: How much does each channel's credit change depending on which attribution model you pick, and which model should drive budget?
summary: Seven attribution models (first-touch, last-touch, linear, U-shaped, time-decay, Markov and Shapley) run on the same customer journeys, side by side.
stack: [SQL, dbt, Python, Markov chains, Shapley values]
status: in-progress
repo: ''
docs: ''
demo: ''
dataNote: Journeys come from the Criteo Attribution Modeling for Bidding dataset (CC BY-NC-SA 4.0, anonymised, non-commercial use) and from the touchpoints mart in the measurement warehouse. No employer data is used.
---

## Approach

User-level journeys come from GA4 and AppsFlyer events; Google Ads and Meta Ads supply campaign-level spend only, since ad platforms don't share user paths. Rule-based models are written in SQL as dbt models, so their logic is visible and tested. Markov (removal effect) and Shapley (each channel's average marginal contribution across channel combinations) are computed in Python on the same journeys. Results are written back to Snowflake for the dashboard and the AI agent.

<mark class="ph">[DESCRIBE: journey window, how conversions without touchpoints are handled, how many journeys were used]</mark>

## Key result

<mark class="ph">[CHART FROM REPO: channel credit by model, saved as public/images/attribution-credit.png]</mark>

<mark class="ph">[RESULT FROM REPO: the channel whose credit moves most between last-touch and Shapley, and by how much]</mark>

## What I'd tell a CMO

<mark class="ph">[ONE PARAGRAPH: which model to use for which decision, written after the results are in]</mark>

## Limitations and next steps

- Every attribution model, data-driven ones included, measures correlation along the path, not causation. Incrementality tests (see the MMM project) are the check.
- <mark class="ph">[ADD: limits specific to the dataset once the analysis is done]</mark>
