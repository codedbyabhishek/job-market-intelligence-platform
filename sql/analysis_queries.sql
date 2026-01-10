-- 1. Role demand and salary trend by month
SELECT
  month,
  role,
  COUNT(*) AS total_jobs,
  PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY salary_inr) AS median_salary
FROM clean_jobs
GROUP BY month, role
ORDER BY month, total_jobs DESC;

-- 2. Most competitive roles (high applicants per posting)
SELECT
  role,
  level,
  AVG(applicants) AS avg_applicants,
  AVG(salary_inr) AS avg_salary
FROM clean_jobs
GROUP BY role, level
ORDER BY avg_applicants DESC;

-- 3. Skill demand distribution
WITH exploded AS (
  SELECT
    job_id,
    role,
    TRIM(skill) AS skill
  FROM clean_jobs,
  LATERAL UNNEST(STRING_TO_ARRAY(skills, ',')) AS skill
)
SELECT
  skill,
  role,
  COUNT(*) AS mentions
FROM exploded
GROUP BY skill, role
ORDER BY mentions DESC;
