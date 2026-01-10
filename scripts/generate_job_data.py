import os
import numpy as np
import pandas as pd

RNG = np.random.default_rng(2026)


def main(rows: int = 150000) -> None:
    os.makedirs("data/raw", exist_ok=True)

    roles = [
        "Data Analyst", "Business Analyst", "Data Engineer", "Analytics Engineer",
        "Product Analyst", "ML Engineer", "BI Developer", "Data Scientist",
    ]
    levels = ["Junior", "Mid", "Senior", "Lead"]
    work_modes = ["Remote", "Hybrid", "Onsite"]
    locations = ["Bangalore", "Hyderabad", "Pune", "Mumbai", "Delhi", "Chennai", "Remote"]
    companies = ["Fintech", "E-commerce", "SaaS", "Healthcare", "Consulting", "EdTech", "Retail"]
    skills_pool = [
        "SQL", "Python", "Excel", "Power BI", "Tableau", "AWS", "Spark", "dbt",
        "Airflow", "Statistics", "A/B Testing", "Machine Learning", "Snowflake", "Looker",
    ]

    role = RNG.choice(roles, rows)
    level = RNG.choice(levels, rows, p=[0.18, 0.42, 0.30, 0.10])

    base_salary = {
        "Junior": 700000,
        "Mid": 1300000,
        "Senior": 2200000,
        "Lead": 3200000,
    }

    salary = np.array([base_salary[x] for x in level]) + RNG.integers(-250000, 450000, rows)
    salary = salary.clip(450000, 6000000)

    posted_dt = pd.to_datetime(RNG.choice(pd.date_range("2024-01-01", "2026-02-15", freq="D"), rows))
    applicants = RNG.poisson(18, rows) + 1

    def build_skills(r: str) -> str:
        n = int(RNG.integers(4, 8))
        chosen = set(RNG.choice(skills_pool, n, replace=False).tolist())
        if "Analyst" in r:
            chosen.update(["SQL", "Excel"])
        if "Engineer" in r:
            chosen.update(["Python"])
        return ",".join(sorted(chosen))

    skills = [build_skills(r) for r in role]

    df = pd.DataFrame(
        {
            "job_id": np.arange(1, rows + 1),
            "posted_date": posted_dt,
            "role": role,
            "level": level,
            "location": RNG.choice(locations, rows),
            "work_mode": RNG.choice(work_modes, rows, p=[0.34, 0.44, 0.22]),
            "industry": RNG.choice(companies, rows),
            "salary_inr": salary,
            "applicants": applicants,
            "skills": skills,
        }
    )

    # Inject realistic quality issues.
    missing_salary_idx = RNG.choice(df.index, 1800, replace=False)
    df.loc[missing_salary_idx, "salary_inr"] = np.nan
    missing_location_idx = RNG.choice(df.index, 1200, replace=False)
    df.loc[missing_location_idx, "location"] = None

    dup = df.sample(700, random_state=7)
    df = pd.concat([df, dup], ignore_index=True)

    df.to_csv("data/raw/jobs_raw.csv", index=False)
    print(f"Generated {len(df)} raw job postings")


if __name__ == "__main__":
    main()
