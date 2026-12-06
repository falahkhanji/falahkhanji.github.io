---
title: Marketing measurement warehouse
order: 1
question: Can every channel decision read from one tested, documented source of truth for touchpoints, spend, conversions and customer value?
summary: A dbt project on Snowflake that turns raw GA4 events, multi-channel ad spend and orders into tested marts for attribution, MMM and cohort LTV. CI runs the full build against DuckDB on every pull request.
stack: [dbt, Snowflake, DuckDB, SQL, GitHub Actions, MetricFlow]
status: in-progress
repo: ''
docs: ''
demo: ''
dataNote: GA4 events come from Google's public, obfuscated Google Merchandise Store sample (Nov 2020 to Jan 2021), which contains placeholder values. Ad spend is simulated by a documented generator in the repo, because no public dataset links real user journeys to real spend. No employer data is used.
---

## Approach

In production, Fivetran would extract and load Google Ads, Meta Ads and AppsFlyer into Snowflake, with GA4 raw events arriving through Google's BigQuery export. dbt then does the transformation inside Snowflake, following dbt Labs' three-layer structure, so a broken field has exactly one place to be fixed.

1. **Staging** cleans each source once: GA4 events flattened from nested parameters, Google and Meta spend at day × campaign grain, and orders.
2. **Intermediate** builds sessions, an ordered list of touchpoints before each conversion, and one unioned spend table across channels.
3. **Marts** are what the rest of the stack reads: conversions, daily channel spend, attribution credit by model, and revenue by acquisition cohort.

CAC, ROAS and payback months are defined once in the semantic layer, so the attribution notebook, the MMM, the dashboard and the AI agent all use the same definitions.

<figure>
  <mark class="ph">[DAG IMAGE: export from dbt docs and save as public/images/warehouse-dag.png]</mark>
  <figcaption>Model lineage from raw sources to marts.</figcaption>
</figure>

### How it is tested

| Layer | Example tests |
|---|---|
| Staging | Unique and not-null keys; spend never negative |
| Intermediate | Every touchpoint links to a session; channel values from an approved list |
| Marts | Attribution credit per conversion sums to 1 for every model; cumulative cohort revenue never decreases |
| Logic | Unit test: a three-touch path gets the expected U-shaped weights |

Model contracts lock the column names and types of every mart, so downstream projects fail loudly instead of silently.

## Key result

<mark class="ph">[RESULT FROM REPO: e.g. number of models, number of tests passing, build time on Snowflake and on DuckDB]</mark>

## What I'd tell a CMO

Before arguing about which channel works, agree on one set of numbers. This warehouse is that agreement: every figure in the attribution and MMM work traces back to a tested model with a written definition.

## Limitations and next steps

- The GA4 sample covers three months and is obfuscated, so absolute numbers mean little. The value is in the structure and the tests.
- Spend is simulated. With real platform exports the staging models would read from Fivetran or Airbyte tables instead of the generator.
- Next: an incremental events model, source freshness checks, and exposures pointing at the dashboard and the AI agent.
