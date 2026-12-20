# Task 3 - Country-Wise Netflix Content Analysis

**Auspify Technologies - Data Analysis Using Python Internship**  
**Difficulty:** Medium | **Author:** Kunal Bagul

## Objective
Analyze the country labels in the Netflix dataset cleaned in Task 1. Produce rankings, visualizations and concise insights.

![Country Dashboard](charts/country_wise_dashboard.svg)

## Results
| Metric | Value |
|---|---:|
| Titles | 8,786 |
| Titles with known country | 8,499 |
| Unknown country | 287 |
| Countries | 85 |
| Top country | United States (3,240 titles) |

## Run the Python Project

```bash
python -m pip install -r requirements.txt
python task3_country_wise_analysis.py
```

The script reads `input/netflix_cleaned.csv` and generates charts and CSV/text reports automatically.

## Files
- `task3_country_wise_analysis.py`: Runnable Pandas, Matplotlib and Seaborn source code.
- `input/netflix_cleaned.csv`: Cleaned dataset from Task 1.
- `output/country_content_counts.csv`: Full ranked country list.
- `output/top_10_countries.csv`: Top ten ranking.
- `output/top_10_country_content_types.csv`: Movie and TV Show comparison.
- `output/country_analysis_summary.txt`: Key findings.
- `report/Task_3_Report.md`: Written report.
- `charts/country_wise_dashboard.svg`: Visual preview for GitHub.

**Download package:** The complete Task 3 ZIP supplied in ChatGPT also includes the original Python-generated PNG charts, PDF report and screenshots.

**Note:** These are country labels from the internship dataset, not verified current Netflix streaming availability.
