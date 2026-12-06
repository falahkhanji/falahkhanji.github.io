---
title: AI agent on the marketing data (MCP)
order: 5
question: Can anyone on the marketing team ask the dashboard "where should next week's budget go?" in plain English and get an answer that only uses numbers the data supports?
summary: An MCP server exposes the Snowflake marts and MMM outputs behind the dashboard as tools, so a Claude-based agent can answer the team's questions with the same numbers the dashboard shows, recommend budget moves, and refuse to go beyond the evidence.
stack: [Python, Anthropic SDK, MCP, Claude, dbt semantic layer]
status: in-progress
repo: ''
docs: ''
demo: ''
dataNote: The agent reads only the dashboard's data (the outputs of the warehouse, attribution and MMM projects), which runs on public and simulated data. No employer data is used.
---

## Approach

<mark class="ph">[DESCRIBE: the MCP tools exposed (e.g. get_channel_spend, get_response_curve, get_metric), and how metric definitions come from the semantic layer]</mark>

### Guardrails

<mark class="ph">[DESCRIBE: what the agent refuses to do, how it cites the tool output behind each number, and how it handles questions outside the data]</mark>

## Key result

<mark class="ph">[DEMO: 30-second screen recording link; add it as `demo` in this file's front matter]</mark>

## What I'd tell a CMO

<mark class="ph">[ONE PARAGRAPH: what this saves the team each week, and where a human still has to decide]</mark>

## Limitations and next steps

- <mark class="ph">[ADD after building]</mark>
