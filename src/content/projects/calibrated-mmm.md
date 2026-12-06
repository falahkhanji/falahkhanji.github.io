---
title: Calibrated MMM and budget allocator
order: 3
question: If next quarter's budget stays the same, how should it be split across channels, and how sure can we be?
summary: Marketing mix models in Robyn and Meridian, with Meridian calibrated by a geo experiment, ending in a budget reallocation with uncertainty ranges. Results are written back to Snowflake for the dashboard.
stack: [R, Robyn, Python, Meridian, Bayesian MMM, Geo-lift]
status: in-progress
repo: ''
docs: ''
demo: ''
dataNote: Uses the simulated weekly dataset shipped with Meta's Robyn package (208 weeks, 6 media channels) and Google Meridian's sample data. The geo experiment used for calibration is simulated. No employer data is used.
---

## Approach

<mark class="ph">[DESCRIBE: adstock and saturation choices, priors, how the geo-lift result became a prior in Meridian, model diagnostics used]</mark>

## Key result

<mark class="ph">[TABLE FROM REPO: current vs recommended spend by channel, with expected change in KPI and its credible interval]</mark>

<mark class="ph">[CHART FROM REPO: response curves by channel, saved as public/images/mmm-response-curves.png]</mark>

## What I'd tell a CMO

<mark class="ph">[ONE PARAGRAPH: the reallocation in plain terms, and which channel should be tested next to narrow the uncertainty]</mark>

## Limitations and next steps

- Simulated data means the model can be checked against a known truth, which is useful for showing method but says nothing about any real business.
- <mark class="ph">[ADD: where Robyn and Meridian disagreed, and why]</mark>
