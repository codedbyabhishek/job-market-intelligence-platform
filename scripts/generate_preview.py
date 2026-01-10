import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

kpi = pd.read_csv('data/processed/market_kpis.csv')
monthly = pd.read_csv('data/processed/monthly_trend.csv')
skills = pd.read_csv('data/processed/skills_demand.csv').head(10)

fig, axes = plt.subplots(2, 2, figsize=(14, 8))
fig.suptitle('Job Market Intelligence Platform Preview', fontsize=16, fontweight='bold')

axes[0, 0].plot(monthly['month'], monthly['total_jobs'], marker='o')
axes[0, 0].set_title('Monthly Job Posting Trend')
axes[0, 0].tick_params(axis='x', rotation=45)

axes[0, 1].bar(skills['skills'][:8], skills['job_mentions'][:8])
axes[0, 1].set_title('Top Skills Demand')
axes[0, 1].tick_params(axis='x', rotation=35)

axes[1, 0].axis('off')
tbl = axes[1, 0].table(cellText=kpi.round(3).values, colLabels=kpi.columns, cellLoc='center', loc='center')
tbl.auto_set_font_size(False)
tbl.set_fontsize(9)
axes[1, 0].set_title('KPI Snapshot')

axes[1, 1].text(0.02, 0.9, 'Career Value:\n- End-to-end project\n- API + Dashboard\n- 150K+ records\n- ETL + SQL + CI', fontsize=11, va='top')
axes[1, 1].axis('off')

plt.tight_layout()
plt.savefig('assets/project_preview.png', dpi=170)
