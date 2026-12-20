# Task 2 Report: Netflix Content Type Analysis Dashboard

**Program:** Auspify Technologies - Data Analysis Using Python Internship
**Student:** Kunal Bagul
**Task:** Task 2 (Easy)

## Objective
Analyze Netflix Movie and TV Show counts using the dataset cleaned in Task 1, compare proportions and create clear visualizations.

## Data and Tools
- Dataset: \`input/netflix_cleaned.csv\` (8,786 titles).
- Python, Pandas, Matplotlib and Seaborn.

## Methodology
1. Loaded and validated the cleaned CSV.
2. Calculated Movie and TV Show totals using Pandas.
3. Calculated percentages for both content categories.
4. Created a bar chart, donut chart and combined analysis dashboard.
5. Exported the numeric results and descriptive findings.

## Results

| Content Type | Titles | Percentage |
|---|---:|---:|
| Movies | 6,123 | 69.69% |
| TV Shows | 2,663 | 30.31% |
| **Total** | **8,786** | **100.00%** |

![Dashboard](../charts/netflix_content_dashboard.svg)

## Findings
- Movies make up **69.69%** of the provided dataset.
- TV Shows make up **30.31%**.
- There are **3,460** more Movie titles than TV Show titles.
- The ratio of Movies to TV Shows is approximately **2.30:1**.

## Conclusion
The provided Netflix dataset is weighted more toward Movies than TV Shows. These title counts may help describe the composition of the provided library, but they cannot establish viewing demand or content popularity.

## Reproducibility
Install the dependencies listed in \`requirements.txt\` and execute \`python task2_content_type_analysis.py\`. The script reproduces the counts and PNG charts.

**Scope:** This dataset is not Netflix's current live catalogue.
