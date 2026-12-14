# SaaS License & Cost Intelligence

**Smarter IT Spending, Better Access Governance.**

![Illustrative synthetic dashboard preview](docs/dashboard-preview.svg)

Interactive Streamlit proof of concept reviewing SaaS seat assignment, observed 30-day usage and renewal dates using synthetic or user-supplied CSV data. It produces deterministic review recommendations and a transparent potential-savings estimate. It does **not** connect to identity providers, execute license changes, or claim realized savings.

[![Tests](https://github.com/shahidalparvezmalik/saas-license-cost-intelligence/actions/workflows/tests.yml/badge.svg)](https://github.com/shahidalparvezmalik/saas-license-cost-intelligence/actions/workflows/tests.yml)

## What it demonstrates

- CSV-based SaaS subscription inventory and validation
- Usage and renewal-window rules with configurable assumptions
- Explainable per-application potential savings estimate
- Executive KPIs, usage/cost charts, human review queue and CSV export
- Synthetic demo data, automated tests, Docker packaging, and CI workflow

## Architecture

![Prototype data flow and human decision gate](docs/architecture.svg)

CSV input flows through schema/value checks and deterministic review rules into a local dashboard. Recommendations are not executed. No live identity integrations or approval service are implemented.

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate   # Windows: .venv\\Scripts\\activate
pip install -e '.[test]'
streamlit run app.py
```

The app loads `data/demo_inventory.csv` by default. Upload a CSV using these required columns:

| Field | Meaning |
|---|---|
| `application`, `department` | App and owning department |
| `assigned_seats` | Assigned/purchased seats in the sample inventory |
| `active_users_30d` | Users observed active in the prior 30 days |
| `annual_cost_per_seat` | Annualized seat cost (USD in demo) |
| `renewal_date` | Contract renewal date (`YYYY-MM-DD`) |

Set the analysis date, renewal horizon and low-utilization threshold in the sidebar. For repeatable sample calculations use analysis date **2026-12-14**, renewal horizon **90 days** and utilization threshold **50%**. On this synthetic dataset, the output estimate is **$30,624**; this is illustrative only, not measured or realized saving.

## Estimate and limitations

`potential annual savings = max(assigned seats − active users in prior 30 days, 0) × annual cost per seat`

This opportunity estimate assumes annual per-seat pricing and that seats above observed active usage could be reviewed. It excludes contract minimums, tiered pricing, taxes, shared/service accounts, leave, seasonal usage, retention requirements, reassignment restrictions, implementation costs and business criticality. Different source data, analysis dates or windows can change the result. Validate contracts, telemetry and business need before decisions.

The queue recommends human review only. No automated deprovisioning, identity integration or approval workflow is implemented. The app has no authentication layer; do not expose it with sensitive data. Do not upload confidential, personal or employer data to a public demo.

## Docker

```bash
docker build -t saas-license-cost-intelligence .
docker run --rm -p 8501:8501 saas-license-cost-intelligence
```

Then open `http://localhost:8501`.

## Tests and CI

```bash
pytest
```

GitHub Actions runs tests on pushes and pull requests. A local test pass does not imply that remote CI has completed successfully.

### Automate GitHub Topics

The `Sync repository topics` workflow applies this repository's topic list when manually dispatched. One-time setup:

1. Create a fine-grained token scoped only to this repository with **Administration: Read and write** permission.
2. Add it under **Settings → Secrets and variables → Actions** as `REPO_SETTINGS_TOKEN`.
3. Run **Actions → Sync repository topics → Run workflow**.

The workflow passes the token only through the `GH_TOKEN` environment variable to GitHub CLI. **Never commit the token, paste it into source code, or print it in logs.** After the last required topic update, revoke the token in GitHub **Settings → Developer settings → Fine-grained tokens** and remove the `REPO_SETTINGS_TOKEN` repository secret. If future updates are needed, create a fresh narrowly scoped token and repeat the setup.

## Status and license

**Prototype status:** local demo with synthetic data and automated tests. No production deployment, live integrations, or realized business outcomes claimed.

MIT License; see `LICENSE`.
