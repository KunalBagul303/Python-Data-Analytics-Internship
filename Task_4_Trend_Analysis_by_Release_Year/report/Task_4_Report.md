# Task 4 - Trend Analysis by Release Year

**Auspify Technologies - Data Analysis Using Python Internship**  
**Student:** Kunal Bagul | **Level:** Medium

## Objective
Organize the cleaned Netflix dataset by original release year, calculate yearly title counts, find changes across consecutive years, visualize results, and interpret the data.

## Dataset and Methodology
- Dataset: 8,786 titles with 10 columns, cleaned in Task 1.
- Tools: Python, Pandas, Matplotlib, Seaborn.
- Year range: 1925-2021.
- For each calendar year, count unique titles and split into Movies and TV Shows.
- The year-over-year rate is `(current - prior) / prior * 100`, undefined when the preceding count is zero.

## Year-by-Year Results

| Year | Movies | TV Shows | Total | YoY |
|---:|---:|---:|---:|---:|
| 2015 | 396 | 159 | 555 | +58.12% |
| 2016 | 658 | 243 | 901 | +62.34% |
| 2017 | 765 | 265 | 1,030 | +14.32% |
| 2018 | 766 | 378 | 1,144 | +11.07% |
| 2019 | 632 | 397 | 1,029 | -10.05% |
| 2020 | 517 | 436 | 953 | -7.39% |
| 2021 | 277 | 315 | 592 | -37.88% |

## Charts
![Release year trends](../charts/release_year_dashboard.svg)

Running the script creates the full line chart, content-type stacked bars, year-over-year change chart, and PNG dashboard.

## Findings
- The highest number of titles in this dataset have **2018** as their release year (**1,144** titles).
- The number of titles released in 2015 was **555**, rising to **1,144** in 2018.
- The counts were **1,029** in 2019 and **953** in 2020.
- The **592** titles for 2021 should not be compared as if the dataset covered all of 2021.

## Business Interpretation and Limitations
The chart describes the original release years represented in a snapshot of Netflix titles. It does not establish the number of movies Netflix produced in a year, when Netflix added the titles, or worldwide industry output. Sample coverage and 2021 completeness may affect the apparent declines.

## Conclusion
The peak original release year represented in the provided data is 2018. Year-by-year aggregation and visualization are useful exploratory tools, provided the dataset coverage and distinction between original release and platform addition are made clear.

## Reproduce
Install `requirements.txt` and run `python task4_release_year_trends.py`. The cleaned Task 1 dataset is included in the `input` directory.
