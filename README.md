# Job Market Intelligence Platform

A production-style data project designed to strengthen career profile after a gap.

## Why This Project Helps Your Career
- Shows end-to-end ownership: data generation/ingestion -> ETL -> analytics -> API -> dashboard.
- Demonstrates business impact mindset: hiring trends, salary signals, in-demand skills.
- Gives strong interview story for Data Analyst/Data Engineer/Product Analytics roles.

## Tech Stack
- Python (Pandas, NumPy)
- SQL analytics
- FastAPI (analytics API)
- Streamlit (interactive dashboard)
- Pytest + GitHub Actions CI

## Project Architecture
1. Generate or ingest job posting data.
2. Clean and standardize records in ETL pipeline.
3. Build analytics marts (skills, salaries, locations, role demand).
4. Expose insights via API endpoints.
5. Visualize trends in Streamlit dashboard.

## Quickstart
```bash
python scripts/generate_job_data.py
python src/etl.py
python src/analytics.py
python -m pytest -q
```

## Run API
```bash
uvicorn src.api:app --reload --port 8010
```

## Run Dashboard
```bash
streamlit run app/dashboard.py
```

## Key Outputs
- `data/processed/clean_jobs.csv`
- `data/processed/market_kpis.csv`
- `data/processed/skills_demand.csv`
- `data/processed/salary_benchmarks.csv`

## Resume Bullet Ideas
- Built end-to-end job market intelligence platform analyzing 150K+ postings to identify role, skill, and salary trends.
- Designed ETL + analytics marts and API endpoints to support decision-ready dashboards for career planning.
- Implemented automated testing and CI to ensure data quality and pipeline reliability.

## Portfolio Preview
![Project Preview](assets/project_preview.png)

## Career Recovery Plan
- `/Users/abhishekkumar/Documents/Projects/job-market-intelligence-platform/docs/CAREER_ACTION_PLAN.md`
- `/Users/abhishekkumar/Documents/Projects/job-market-intelligence-platform/docs/INTERVIEW_STORY.md`
