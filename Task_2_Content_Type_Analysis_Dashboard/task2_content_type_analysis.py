"""Auspify internship: Task 2 - Netflix Content Type Analysis Dashboard.

Run from any folder: python task2_content_type_analysis.py
Dependencies: pandas, matplotlib, seaborn
Uses the cleaned output from Task 1 (a local copy is included for convenience).
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import pandas as pd
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "input" / "netflix_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "output"
CHART_DIR = BASE_DIR / "charts"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
CHART_DIR.mkdir(parents=True, exist_ok=True)

NAVY = "#152542"
BLUE = "#3478C0"
TEAL = "#16A5A3"
INK = "#23344F"
MUTED = "#66768B"
BG = "#F5F8FC"

# Step 1: Load the cleaned dataset from Task 1.
df = pd.read_csv(INPUT_FILE)
if "type" not in df.columns:
    raise ValueError("The cleaned Netflix CSV must contain a 'type' column.")
if df["type"].isna().any():
    raise ValueError("The content type column has missing values. Complete Task 1 first.")

# Step 2: Count Movies and TV Shows and calculate their shares.
labels = ["Movie", "TV Show"]
types = df["type"].astype("string").str.strip().str.casefold()
mapping = {"movie": "Movie", "tv show": "TV Show"}
if not types.isin(mapping).all():
    unexpected = sorted(set(types.dropna()) - set(mapping))
    raise ValueError(f"Unexpected content type values: {unexpected}")
counts = types.map(mapping).value_counts().reindex(labels, fill_value=0).astype(int)
total = int(counts.sum())
percentages = counts / total * 100
results = pd.DataFrame({
    "Content Type": labels,
    "Count": [int(counts[label]) for label in labels],
    "Percentage": [round(float(percentages[label]), 2) for label in labels],
})
results.to_csv(OUTPUT_DIR / "content_type_counts.csv", index=False)

# Step 3: Create content distribution charts using Seaborn and Matplotlib.
sns.set_theme(style="white", font="DejaVu Sans")
plt.rcParams.update({"font.family": "DejaVu Sans", "savefig.facecolor": "white"})
colors = [BLUE, TEAL]

fig, ax = plt.subplots(figsize=(9.5, 5.5), dpi=150)
sns.barplot(x=results["Content Type"], y=results["Count"], palette=colors, hue=results["Content Type"], legend=False, ax=ax)
for index, count in enumerate(results["Count"]):
    ax.text(index, count + 105, f"{count:,}  ({results.loc[index, 'Percentage']:.2f}%)",
            fontsize=12, ha="center", weight="bold", color=INK)
ax.set_ylim(0, 7200)
ax.set_ylabel("Number of Netflix titles", fontsize=11, color=INK)
ax.set_xlabel("")
ax.set_title("Netflix Library - Movies vs TV Shows", fontsize=17, weight="bold", color=NAVY, pad=22)
ax.grid(axis="y", alpha=0.14)
sns.despine(ax=ax, left=True)
fig.tight_layout(pad=2)
fig.savefig(CHART_DIR / "movies_vs_tvshows_bar.png", bbox_inches="tight", dpi=180)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 6), dpi=150)
ax.pie(results["Count"], startangle=90, counterclock=False,
       colors=colors, wedgeprops={"width": 0.36, "edgecolor": "white", "linewidth": 4},
       autopct="%1.2f%%", pctdistance=0.81,
       textprops={"color": "white", "fontsize": 12, "weight": "bold"})
ax.text(0, 0.12, f"{total:,}", fontsize=24, weight="bold", ha="center", color=NAVY)
ax.text(0, -0.16, "TOTAL TITLES", fontsize=10, ha="center", color=MUTED)
ax.legend(labels, loc="lower center", bbox_to_anchor=(0.5, -0.09), ncol=2, frameon=False, fontsize=11)
ax.set_title("Content Type Share", fontsize=18, weight="bold", color=NAVY, pad=22)
fig.tight_layout()
fig.savefig(CHART_DIR / "content_type_donut.png", bbox_inches="tight", dpi=180)
plt.close(fig)

# A single-page dashboard with metrics and both comparisons.
fig = plt.figure(figsize=(14, 8.2), dpi=160, facecolor=BG)
ax_bg = fig.add_axes([0, 0, 1, 1])
ax_bg.set_axis_off()
ax_bg.add_patch(FancyBboxPatch((0.025, 0.86), 0.95, 0.105,
                               boxstyle="round,pad=0.012,rounding_size=0.018",
                               transform=ax_bg.transAxes, color=NAVY, ec="none"))
fig.text(0.065, 0.918, "NETFLIX CONTENT ANALYSIS", color="white", fontsize=24, weight="bold", va="center")
fig.text(0.066, 0.883, "Task 2  |  Movies vs TV Shows", color="#C6D9F2", fontsize=11, va="center")

kpis = [("TOTAL TITLES", f"{total:,}", NAVY),
        ("MOVIES", f"{int(counts['Movie']):,}", BLUE),
        ("TV SHOWS", f"{int(counts['TV Show']):,}", TEAL)]
for idx, (caption, value, color) in enumerate(kpis):
    left = 0.035 + idx * 0.314
    ax_bg.add_patch(FancyBboxPatch((left, 0.701), 0.29, 0.126,
                                   boxstyle="round,pad=0.008,rounding_size=0.015",
                                   transform=ax_bg.transAxes, facecolor="white", edgecolor="#DDE6F1"))
    fig.text(left + 0.020, 0.789, caption, fontsize=11, color=MUTED, weight="bold")
    fig.text(left + 0.020, 0.732, value, fontsize=28, color=color, weight="bold")

ax_bg.add_patch(FancyBboxPatch((0.035, 0.212), 0.542, 0.455,
                               boxstyle="round,pad=0.007,rounding_size=0.015",
                               transform=ax_bg.transAxes, facecolor="white", edgecolor="#DDE6F1"))
ax_bg.add_patch(FancyBboxPatch((0.595, 0.212), 0.370, 0.455,
                               boxstyle="round,pad=0.007,rounding_size=0.015",
                               transform=ax_bg.transAxes, facecolor="white", edgecolor="#DDE6F1"))
fig.text(0.060, 0.628, "Titles by Content Type", fontsize=15, weight="bold", color=NAVY)
fig.text(0.621, 0.628, "Proportion of Titles", fontsize=15, weight="bold", color=NAVY)

left_ax = fig.add_axes([0.084, 0.30, 0.44, 0.255], facecolor="white")
values = [int(counts["TV Show"]), int(counts["Movie"])]
left_ax.barh(["TV Shows", "Movies"], values, height=0.47, color=[TEAL, BLUE])
for index, value in enumerate(values):
    left_ax.text(value + 90, index, f"{value:,}", ha="left", va="center", fontsize=13, color=INK, weight="bold")
left_ax.set_xlim(0, 7500)
left_ax.tick_params(axis="y", labelsize=12, length=0, colors=INK)
left_ax.tick_params(axis="x", labelsize=9, colors=MUTED)
left_ax.grid(axis="x", alpha=0.13)
left_ax.set_axisbelow(True)
sns.despine(ax=left_ax, left=True, bottom=True)

pie_ax = fig.add_axes([0.665, 0.286, 0.229, 0.282], facecolor="white")
pie_ax.pie([int(counts["Movie"]), int(counts["TV Show"])],
           startangle=90, counterclock=False, colors=colors,
           wedgeprops={"width": 0.36, "linewidth": 3, "edgecolor": "white"})
pie_ax.text(0, 0, "100%", ha="center", va="center", fontsize=20, weight="bold", color=NAVY)
fig.text(0.670, 0.249, f"Movies  {percentages['Movie']:.2f}%", fontsize=11, weight="bold", color=BLUE)
fig.text(0.820, 0.249, f"TV Shows  {percentages['TV Show']:.2f}%", fontsize=11, weight="bold", color=TEAL)

ax_bg.add_patch(FancyBboxPatch((0.035, 0.06), 0.930, 0.112,
                               boxstyle="round,pad=0.007,rounding_size=0.015",
                               transform=ax_bg.transAxes, facecolor="#E9F2FC", edgecolor="none"))
fig.text(0.061, 0.135, "KEY FINDING", color=NAVY, fontsize=10, weight="bold")
fig.text(0.061, 0.099,
         f"Movies make up {percentages['Movie']:.2f}% of the provided dataset, about {counts['Movie']/counts['TV Show']:.2f}x the number of TV shows.",
         color=INK, fontsize=12)
fig.text(0.035, 0.025, "Source: Auspify internship Netflix dataset  |  Based on Task 1 cleaned CSV", fontsize=9, color=MUTED)
fig.savefig(CHART_DIR / "netflix_content_type_dashboard.png", bbox_inches="tight", dpi=180)
plt.close(fig)

# Step 4 and Step 5: Compare proportions and write the summary.
ratio = counts["Movie"] / counts["TV Show"] if counts["TV Show"] else float("inf")
summary = f"""TASK 2 - NETFLIX CONTENT TYPE ANALYSIS DASHBOARD
================================================
Source: Task 1 cleaned Netflix dataset
Total titles: {total:,}
Movies: {counts['Movie']:,} ({percentages['Movie']:.2f}%)
TV Shows: {counts['TV Show']:,} ({percentages['TV Show']:.2f}%)
Movie / TV Show ratio: {ratio:.2f} : 1

KEY FINDINGS
1. Movies are the majority content type, representing {percentages['Movie']:.2f}% of all records.
2. TV shows account for {percentages['TV Show']:.2f}% of records.
3. The dataset has {int(counts['Movie']-counts['TV Show']):,} more movie titles than TV shows.
4. Movie titles outnumber TV shows by approximately {ratio:.2f} times.

LIMITATION
These results describe the provided CSV only, not Netflix's real-time catalogue.
The data describe content type counts, not viewing popularity or audience demand.

OUTPUTS
- output/content_type_counts.csv
- output/content_type_summary.txt
- charts/movies_vs_tvshows_bar.png
- charts/content_type_donut.png
- charts/netflix_content_type_dashboard.png
"""
(OUTPUT_DIR / "content_type_summary.txt").write_text(summary, encoding="utf-8")
print(summary)
print("Task 2 completed successfully.")
