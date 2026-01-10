import os
import pandas as pd


def _explode_skills(df: pd.DataFrame) -> pd.DataFrame:
    skills = df[["job_id", "month", "role", "skills"]].copy()
    skills["skills"] = skills["skills"].str.split(",")
    skills = skills.explode("skills")
    skills["skills"] = skills["skills"].str.strip()
    return skills


def build_outputs(df: pd.DataFrame) -> None:
    os.makedirs("data/processed", exist_ok=True)

    market_kpis = pd.DataFrame(
        {
            "metric": ["total_jobs", "median_salary_inr", "avg_salary_inr", "remote_share", "avg_applicants"],
            "value": [
                len(df),
                float(df["salary_inr"].median()),
                float(df["salary_inr"].mean()),
                float((df["work_mode"] == "Remote").mean()),
                float(df["applicants"].mean()),
            ],
        }
    )

    salary_benchmarks = (
        df.groupby(["role", "level"], as_index=False)
        .agg(median_salary_inr=("salary_inr", "median"), avg_salary_inr=("salary_inr", "mean"), jobs=("job_id", "count"))
        .sort_values(["role", "level"])
    )

    demand_by_location = (
        df.groupby(["location", "role"], as_index=False)
        .agg(jobs=("job_id", "count"), median_salary_inr=("salary_inr", "median"))
        .sort_values("jobs", ascending=False)
    )

    monthly_trend = (
        df.groupby("month", as_index=False)
        .agg(total_jobs=("job_id", "count"), median_salary_inr=("salary_inr", "median"))
        .sort_values("month")
    )

    skills = _explode_skills(df)
    skills_demand = (
        skills.groupby(["skills", "role"], as_index=False)
        .agg(job_mentions=("job_id", "count"))
        .sort_values("job_mentions", ascending=False)
    )

    market_kpis.to_csv("data/processed/market_kpis.csv", index=False)
    salary_benchmarks.to_csv("data/processed/salary_benchmarks.csv", index=False)
    demand_by_location.to_csv("data/processed/demand_by_location.csv", index=False)
    monthly_trend.to_csv("data/processed/monthly_trend.csv", index=False)
    skills_demand.to_csv("data/processed/skills_demand.csv", index=False)


if __name__ == "__main__":
    jobs = pd.read_csv("data/processed/clean_jobs.csv", parse_dates=["posted_date"])
    build_outputs(jobs)
    print("Analytics outputs generated")
