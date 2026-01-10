import pandas as pd
from src.etl import clean_jobs


def test_clean_jobs_fixes_missing_and_deduplicates():
    df = pd.DataFrame(
        {
            "job_id": [1, 1, 2],
            "posted_date": ["2025-01-01", "2025-01-01", "2025-01-02"],
            "role": ["Data Analyst", "Data Analyst", "Data Engineer"],
            "level": ["Mid", "Mid", "Senior"],
            "location": [None, None, "Bangalore"],
            "work_mode": ["Remote", "Remote", "Hybrid"],
            "industry": ["SaaS", "SaaS", "Fintech"],
            "salary_inr": [None, None, 2000000],
            "applicants": [10, 10, 15],
            "skills": ["SQL,Python", "SQL,Python", "SQL,Spark"],
        }
    )

    out = clean_jobs(df)
    assert len(out) == 2
    assert out["location"].isna().sum() == 0
    assert out["salary_inr"].isna().sum() == 0
    assert "application_pressure" in out.columns
