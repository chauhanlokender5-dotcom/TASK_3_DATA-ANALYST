# TASK3_DA_repo — Data Analyst Portfolio Project

Professional Data Analyst deliverable including dataset, notebooks, dashboard, tests, and BI mockups.

## Features
- Realistic Superstore-style dataset (2000 rows) — `dataset/sales_data.csv`
- Starter and advanced analyses — `notebooks/`
- Streamlit dashboard — `dashboard/streamlit_app.py`
- Power BI & Tableau mockup screenshots — `powerbi_tableau/`
- Unit tests & CI workflow
- Documentation: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `LICENSE`

## Screenshots
Monthly sales trend:
![monthly](dashboard/monthly_sales.png)

Top categories:
![topcats](dashboard/top_categories.png)

Profit distribution:
![profit](dashboard/profit_distribution.png)

Power BI mockup:
![powerbi](powerbi_tableau/powerbi_dashboard.png)

Tableau mockup:
![tableau](powerbi_tableau/tableau_dashboard.png)

## Quick start (PC-friendly)
1. Clone repo
2. Create virtualenv: `python -m venv venv && source venv/bin/activate` (Windows: `venv\Scripts\activate`)
3. Install deps: `pip install -r dashboard/requirements.txt`
4. Run Streamlit: `streamlit run dashboard/streamlit_app.py`

## Tests
Run `pytest`

---
Generated on 2025-09-27
