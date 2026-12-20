"""Task 3: Country-Wise Netflix Content Analysis (Auspify Technologies).

Run: python task3_country_wise_analysis.py
Requires: pandas, matplotlib, seaborn, numpy.
This analyzes country labels in the supplied cleaned CSV, not live Netflix.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import pandas as pd
import seaborn as sns

BASE = Path(__file__).resolve().parent
OUT = BASE / "output"
CHARTS = BASE / "charts"
OUT.mkdir(exist_ok=True)
CHARTS.mkdir(exist_ok=True)

# 1. Import the dataset. Separate country names (some datasets list many).
df = pd.read_csv(BASE / "input" / "netflix_cleaned.csv")
needed = {"show_id", "country", "type"}
if not needed.issubset(df.columns):
    raise ValueError("Expected show_id, country and type in the cleaned CSV.")
if df["show_id"].duplicated().any():
    raise ValueError("Duplicate show_id values: run Task 1 first.")

countries = df[["show_id", "country", "type"]].copy()
countries["country"] = countries["country"].fillna("Unknown").astype(str)
countries["country"] = countries["country"].str.replace(r"\s+", " ", regex=True).str.strip()
countries["country"] = countries["country"].str.split(",")
countries = countries.explode("country", ignore_index=True)
countries["country"] = countries["country"].str.strip()
countries = countries[countries["country"].ne("")].drop_duplicates(["show_id", "country"])
invalid = countries["country"].str.lower().isin(["unknown", "not given", "none", "n/a"])
unknown = countries.loc[invalid, "show_id"].nunique()
known = countries.loc[~invalid].copy()

# 2. Aggregate title counts and export full country rankings.
counts = (known.groupby("country", as_index=False)["show_id"].nunique()
          .rename(columns={"show_id": "title_count"})
          .sort_values(["title_count", "country"], ascending=[False, True])
          .reset_index(drop=True))
counts.insert(0, "rank", np.arange(1, len(counts)+1))
counts.to_csv(OUT / "country_content_counts.csv", index=False)

# 3. Identify the top ten countries and Movies versus TV Shows.
top10 = counts.head(10)
top10.to_csv(OUT / "top_10_countries.csv", index=False)
types = (known.groupby(["country", "type"])["show_id"].nunique()
         .unstack(fill_value=0).reindex(top10["country"], fill_value=0))
for category in ["Movie", "TV Show"]:
    if category not in types:
        types[category] = 0
types = types[["Movie", "TV Show"]]
types.rename_axis("country").reset_index().to_csv(
    OUT / "top_10_country_content_types.csv", index=False
)

# 4. Visualize rankings and content types.
NAVY, BLUE, TEAL = "#162742", "#3579BE", "#0F9C9B"
sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(10, 6), dpi=170)
v = top10.iloc[::-1]
ax.barh(v["country"], v["title_count"], color=BLUE)
for i, n in enumerate(v["title_count"]):
    ax.text(n+35, i, f"{n:,}", va="center", fontsize=10, weight="bold")
ax.set_xlim(0, v["title_count"].max()*1.17)
ax.set_title("Netflix: Top 10 Country Labels", weight="bold", color=NAVY, fontsize=17)
ax.set_xlabel("Unique titles associated with country")
ax.xaxis.set_major_formatter(ticker.StrMethodFormatter("{x:,.0f}"))
ax.grid(axis="x", alpha=.18)
ax.grid(axis="y", visible=False)
sns.despine(ax=ax, left=True)
fig.tight_layout()
fig.savefig(CHARTS / "top_10_country_ranking.png", dpi=180)
plt.close(fig)

v = types.iloc[::-1]
fig, ax = plt.subplots(figsize=(10, 6), dpi=170)
ax.barh(v.index, v["Movie"], color=BLUE, label="Movies")
ax.barh(v.index, v["TV Show"], left=v["Movie"], color=TEAL, label="TV Shows")
ax.legend(frameon=False)
ax.set_title("Netflix: Movies vs TV Shows by Country", weight="bold",
             color=NAVY, fontsize=17)
ax.set_xlabel("Unique titles")
ax.grid(axis="x", alpha=.18)
ax.grid(axis="y", visible=False)
sns.despine(ax=ax, left=True)
fig.tight_layout()
fig.savefig(CHARTS / "top_10_country_content_types.png", dpi=180)
plt.close(fig)

fig = plt.figure(figsize=(13, 7.5), facecolor="#F4F7FC", dpi=160)
fig.text(.05, .94, "NETFLIX COUNTRY ANALYSIS", fontsize=24,
         weight="bold", color=NAVY)
fig.text(.05, .88, f"{len(df):,} Total Titles", fontsize=15, color=NAVY)
fig.text(.36, .88, f"{known['show_id'].nunique():,} Known-Country Titles",
         fontsize=15, color=BLUE)
fig.text(.76, .88, f"{len(counts)} Countries", fontsize=15, color=TEAL)
ax = fig.add_axes([.25, .19, .68, .60])
ax.barh(top10.iloc[::-1]["country"], top10.iloc[::-1]["title_count"],
        color=[TEAL]+[BLUE]*9)
for i, n in enumerate(top10.iloc[::-1]["title_count"]):
    ax.text(n+40, i, f"{n:,}", fontsize=11, va="center")
ax.set_xlim(0, top10["title_count"].max()*1.19)
ax.xaxis.set_major_formatter(ticker.StrMethodFormatter("{x:,.0f}"))
ax.grid(axis="x", alpha=.20)
ax.grid(axis="y", visible=False)
sns.despine(ax=ax, left=True)
fig.text(.05, .08, f"Top country: {top10.iloc[0]['country']} "
         f"({top10.iloc[0]['title_count']:,} titles)  |  Unknown country: {unknown}",
         color=NAVY, fontsize=13)
fig.savefig(CHARTS / "country_wise_dashboard.png", dpi=180, bbox_inches="tight")
plt.close(fig)

# 5. Summarize data-backed findings.
total_known = int(known["show_id"].nunique())
leader = top10.iloc[0]
share = leader["title_count"] / total_known * 100
summary = (
    "TASK 3 - COUNTRY-WISE NETFLIX CONTENT ANALYSIS\n"
    "==============================================\n"
    f"Total titles: {len(df):,}\n"
    f"Titles with known country: {total_known:,}\n"
    f"Titles with unknown country: {unknown:,}\n"
    f"Distinct known countries: {len(counts)}\n"
    f"Top country: {leader['country']} "
    f"({int(leader['title_count']):,} titles, {share:.2f}% of known titles)\n\n"
    "TOP 10 COUNTRIES\n"
)
for _, row in top10.iterrows():
    summary += f"{int(row['rank']):2}. {row['country']:<22} {int(row['title_count']):>6,}\n"
summary += (
    "\nINTERPRETATION\n"
    "- Unknown country records are excluded from country rankings.\n"
    "- A title listed for multiple countries is counted once in each country.\n"
    "- Country labels do not prove streaming availability or production location.\n"
    "- This dataset is not Netflix's current catalogue.\n"
)
(OUT / "country_analysis_summary.txt").write_text(summary, encoding="utf-8")
print(summary)
print("Task 3 completed successfully.")
