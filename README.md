# Warehouse Tool Rollout and Adoption Tracker

Synthetic learning project built to practise Vestiaire Collective process and tools engineering work. All data is synthetic, no employer data is used and nothing here is production software.

## Purpose

Plans tool rollout by hub with readiness checks, training completion, adoption rates and support ticket trends, producing a clear go or no go view.

## Stack

Python, Slack, Confluence, Sheets, Change Management

## Run

```bash
python3 main.py
python3 -m pytest -q
```

## Design notes

- Small pure Python modules with dataclasses, so logic is testable without external services.
- Configuration lives in config.json and mirrors the thresholds used in the sample run.
- Outputs are plain text summaries designed to map to Jira tickets, Confluence pages, Sheets tables and Slack updates.
- Process documentation, acceptance criteria and KPI definitions are described in ARCHITECTURE.md.
