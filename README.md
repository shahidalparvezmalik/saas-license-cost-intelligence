# SaaS License & Cost Intelligence

**Smarter IT Spending, Better Access Governance.**

Interactive Streamlit proof of concept reviewing SaaS seat assignment, observed 30-day usage and renewal dates with synthetic or user-supplied CSV data. It produces deterministic recommendations and a transparent potential-savings estimate. It does **not** connect to identity providers, execute license changes, or claim realized savings.

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate   # Windows: .venv\\Scripts\\activate
pip install -e '.[test]'
streamlit run app.py
```

Use `data/demo_inventory.csv` or upload a CSV with these required columns:

| Field | Meaning |
|---|---|
| `application`, `department` | App and owning department |
| `assigned_seats` | Purchased/assigned seats in inventory |
| `active_users_30d` | Users observed active in preceding 30 days |
| `annual_cost_per_seat` | Annualized seat cost (USD in demo) |
| `renewal_date` | Date in `YYYY-MM-DD` format |

The analysis date, renewal horizon and low-utilization threshold can be adjusted. Demo data is synthetic.

## Estimate and limitations

`potential annual savings = max(assigned seats − active users in prior 30 days, 0) × annual cost per seat`

This is an **opportunity estimate**, not forecast or realized saving. It assumes per-seat annual cost and that seats above observed active use could be reviewed. It excludes contract minimums, tiered pricing, taxes, shared/service accounts, leave, seasonal usage, retention requirements, reassignment restrictions, implementation costs and business criticality. Different windows or source data can change the output. Validate contracts, telemetry and business need before decisions.

The review queue is for human review only. No automated deprovisioning, identity integration or approval workflow is implemented. Do not upload confidential, personal or employer data to a public demo.

## Verification

```bash
pytest
```

Prototype status: local demo and automated tests; no production deployment or live integrations claimed.

## License

MIT. See `LICENSE`.
