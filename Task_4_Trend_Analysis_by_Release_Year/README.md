# Task 4 - Trend Analysis by Release Year

**Auspify Technologies - Data Analysis Using Python Internship**  
**Difficulty:** Medium | **Author:** Kunal Bagul

## Objective

Count the titles associated with each **original release year** in the Netflix CSV cleaned in Task 1, identify growth and decline in this sample and present charts and insights.

![Release-year trend dashboard](charts/release_year_dashboard.svg)

## Results

| Metric | Value |
| --- | ---: |
| Total titles | 8,786 |
| Original release years | 1925-2021 |
| Peak year | **2018** |
| Peak year titles | **1,144** |
| Titles released in 2019 | 1,029 |
| Titles released in 2020 | 953 |
| Titles released in 2021 | 592 (dataset may be incomplete) |

## Run

```bash
python -m pip install -r requirements.txt
python task4_release_year_trends.py
```

The script reads `input/netflix_cleaned.csv` and produces yearly summary CSV files and PNG charts.

## Files

- `task4_release_year_trends.py` - executable analysis code.
- `input/netflix_cleaned.csv` - original cleaned input from Task 1.
- `output/annual_release_year_trends.csv` - all years, content types, changes, and growth.
- `output/recent_release_year_trends.csv` - recent year comparison.
- `output/release_year_summary.txt` - main findings.
- `report/Task_4_Report.md` - full English report.
- `charts/release_year_dashboard.svg` - chart preview viewable directly on GitHub.
- `requirements.txt` - required Python libraries.
- `run_task4_windows.bat` - optional Windows launch helper.

The downloadable ZIP accompanying this project includes additional PNG charts, two-page PDF report and screenshots.

### Interpretation caution
This dataset groups records by **original release year**, not the date Netflix added them. The sample is not Netflix's complete global production record, and its 2021 coverage may be incomplete.
