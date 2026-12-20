"""Task 4 - Trend Analysis by Release Year | Auspify Technologies.

Analyze original release_year, NOT Netflix date_added. Data: Task 1 cleaned CSV.
Run: python task4_release_year_trends.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import pandas as pd
import seaborn as sns

BASE = Path(__file__).resolve().parent
OUT, CHART = BASE / "output", BASE / "charts"
OUT.mkdir(exist_ok=True)
CHART.mkdir(exist_ok=True)
NAVY, BLUE, TEAL, ORANGE = "#172C4B", "#347AC1", "#0E9F9C", "#F59E42"
sns.set_theme(style="whitegrid")
plt.rcParams.update({"axes.spines.right": False, "axes.spines.top": False})

# Step 1: Load cleaned Netflix CSV from Task 1 and validate fields.
df = pd.read_csv(BASE / "input" / "netflix_cleaned.csv")
if not {"show_id", "type", "release_year"}.issubset(df.columns):
    raise ValueError("Input must have show_id, type and release_year columns.")
if df["show_id"].duplicated().any():
    raise ValueError("Duplicate show IDs: complete Task 1 first.")
df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
if df["release_year"].isna().any() or not df["release_year"].between(1900, 2100).all():
    raise ValueError("Invalid release years found.")
df["release_year"] = df["release_year"].astype(int)
df["type"] = df["type"].astype(str).str.strip()
if not df["type"].isin(["Movie", "TV Show"]).all():
    raise ValueError("Unexpected content types found.")

# Step 2: Count titles, movies and shows for every calendar release year.
first, last = int(df["release_year"].min()), int(df["release_year"].max())
years = pd.Index(range(first, last+1), name="release_year")
by_type = pd.crosstab(df["release_year"], df["type"])
by_type = by_type.reindex(years, fill_value=0)
by_type = by_type.reindex(columns=["Movie", "TV Show"], fill_value=0)
annual = by_type.copy()
annual["Total"] = annual["Movie"] + annual["TV Show"]
annual["YoY_Change"] = annual["Total"].diff()
previous = annual["Total"].shift(1).replace(0, float("nan"))
annual["YoY_Growth_Pct"] = (annual["YoY_Change"]/previous * 100).round(2)
annual.loc[first, ["YoY_Change", "YoY_Growth_Pct"]] = float("nan")
annual.to_csv(OUT / "annual_release_year_trends.csv", index_label="release_year")
recent = annual.loc[2010:last] if last >= 2010 else annual
recent.to_csv(OUT / "recent_release_year_trends.csv", index_label="release_year")

# Step 3: Identify the peak year and the rise or decline in year-on-year counts.
peak_year = int(annual["Total"].idxmax())
peak_count = int(annual.loc[peak_year, "Total"])
plot_data = annual.loc[max(first, 2000):last]

# Step 4: Visualizations: line, movie/show mix, year-on-year, dashboard.
fig, ax = plt.subplots(figsize=(11, 5.6))
ax.plot(plot_data.index, plot_data["Total"], color=BLUE, linewidth=2.8, marker="o")
ax.fill_between(plot_data.index.to_numpy(), plot_data["Total"].to_numpy(), color=BLUE, alpha=.12)
ax.scatter([peak_year], [peak_count], color=ORANGE, s=90, zorder=5)
ax.annotate(f"Peak: {peak_year} ({peak_count:,})", (peak_year, peak_count),
            xytext=(-100, 22), textcoords="offset points", color=NAVY, weight="bold")
ax.set(title="Netflix Titles by Original Release Year", xlabel="Release year",
       ylabel="Titles in provided dataset")
ax.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=12))
fig.tight_layout()
fig.savefig(CHART / "release_year_line_chart.png", dpi=180, bbox_inches="tight")
plt.close(fig)

fig, ax = plt.subplots(figsize=(11, 5.8))
xx = recent.index.to_numpy()
ax.bar(xx, recent["Movie"], label="Movies", color=BLUE, width=.72)
ax.bar(xx, recent["TV Show"], bottom=recent["Movie"], label="TV Shows", color=TEAL, width=.72)
ax.set(title="Movies and TV Shows by Original Release Year",
       xlabel="Release year", ylabel="Title count")
ax.legend(frameon=False)
ax.set_xticks(xx)
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig(CHART / "movies_vs_tvshows_by_year.png", dpi=180, bbox_inches="tight")
plt.close(fig)

growth = recent["YoY_Growth_Pct"].dropna()
fig, ax = plt.subplots(figsize=(11, 5.5))
ax.bar(growth.index, growth.to_numpy(), color=[TEAL if n>=0 else ORANGE for n in growth])
ax.axhline(0, color=NAVY)
ax.set(title="Year-over-Year Change in Title Counts",
       xlabel="Original release year", ylabel="Yearly change (%)")
ax.set_xticks(growth.index)
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig(CHART / "year_over_year_growth.png", dpi=180, bbox_inches="tight")
plt.close(fig)

fig = plt.figure(figsize=(13, 7.8), facecolor="#F5F8FC")
fig.text(.055, .92, "NETFLIX RELEASE YEAR TRENDS", fontsize=24, weight="bold", color=NAVY)
fig.text(.055, .865, "Task 4 | Original release year analysis", fontsize=12)
for i, (label, value, color) in enumerate([
    ("TOTAL TITLES", f"{len(df):,}", NAVY),
    ("PEAK YEAR", str(peak_year), BLUE),
    ("TITLES IN PEAK YEAR", f"{peak_count:,}", TEAL)]):
    x = .055 + i*.315
    fig.text(x, .775, label, weight="bold", color=color, fontsize=12)
    fig.text(x, .719, value, weight="bold", color=color, fontsize=27)
ax = fig.add_axes([.085, .35, .78, .28])
ax.plot(plot_data.index, plot_data["Total"], color=BLUE, linewidth=2.8)
ax.fill_between(plot_data.index.to_numpy(), plot_data["Total"].to_numpy(),
                color=BLUE, alpha=.12)
ax.scatter([peak_year], [peak_count], color=ORANGE, s=80, zorder=5)
ax.set_title("Number of titles by original release year", loc="left")
ax.xaxis.set_major_locator(MaxNLocator(nbins=10, integer=True))
fig.text(.065, .21, f"Peak in supplied data: {peak_year} ({peak_count:,} titles)", fontsize=16, color=NAVY)
fig.text(.065, .15, "Caution: Release year is not the year Netflix added the title.", fontsize=12, color=NAVY)
fig.text(.065, .10, "The dataset ends in 2021; that year may be incomplete.", fontsize=12, color=NAVY)
fig.savefig(CHART / "release_year_dashboard.png", dpi=180, bbox_inches="tight")
plt.close(fig)

# Step 5: Export conclusions and year-on-year growth values.
summary = f"""TASK 4 - TREND ANALYSIS BY RELEASE YEAR
======================================
Total titles: {len(df):,}
Original release-year range: {first}-{last}
Peak release year: {peak_year} ({peak_count:,} titles)

RECENT YEAR COUNTS
"""
for year in range(max(first, 2015), last+1):
    count = int(annual.loc[year, "Total"])
    rate = annual.loc[year, "YoY_Growth_Pct"]
    rate_text = "N/A" if pd.isna(rate) else f"{rate:+.2f}%"
    summary += f"{year}: {count:,} titles; YoY {rate_text}\n"
summary += """
INTERPRETATION AND LIMITATIONS
- These are counts by original release year within the provided CSV.
- Counts do not represent Netflix additions or global content production.
- The 2021 dataset may be incomplete; avoid interpreting it as an industry decline.
"""
(OUT / "release_year_summary.txt").write_text(summary, encoding="utf-8")
print(summary)
print("Task 4 completed successfully.")
