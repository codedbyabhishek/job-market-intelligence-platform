import os
import pandas as pd


def clean_jobs(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates(subset=["job_id"]).copy()
    df["location"] = df["location"].fillna("Unknown")

    median_salary = df["salary_inr"].median()
    df["salary_inr"] = df["salary_inr"].fillna(median_salary)

    df = df[df["salary_inr"] > 0].copy()
    df["posted_date"] = pd.to_datetime(df["posted_date"])
    df["month"] = df["posted_date"].dt.to_period("M").astype(str)
    df["application_pressure"] = (df["applicants"] / (df["salary_inr"] / 100000)).round(2)
    return df


def run() -> None:
    os.makedirs("data/processed", exist_ok=True)
    raw = pd.read_csv("data/raw/jobs_raw.csv")
    clean = clean_jobs(raw)
    clean.to_csv("data/processed/clean_jobs.csv", index=False)
    print("ETL completed: clean_jobs.csv created")


if __name__ == "__main__":
    run()
