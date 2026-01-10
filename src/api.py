from fastapi import FastAPI
import pandas as pd

app = FastAPI(title="Job Market Intelligence API", version="1.0.0")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/kpis")
def kpis() -> list[dict]:
    df = pd.read_csv("data/processed/market_kpis.csv")
    return df.to_dict(orient="records")


@app.get("/top-skills")
def top_skills(limit: int = 15) -> list[dict]:
    df = pd.read_csv("data/processed/skills_demand.csv")
    return df.head(limit).to_dict(orient="records")


@app.get("/salary-benchmarks")
def salary_benchmarks(role: str | None = None) -> list[dict]:
    df = pd.read_csv("data/processed/salary_benchmarks.csv")
    if role:
        df = df[df["role"].str.lower() == role.lower()]
    return df.to_dict(orient="records")
