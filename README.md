# Python Data Analytics Internship

Data Analysis Using Python internship tasks for **Auspify Technologies**.

## Task Progress

| Task | Project | Status |
| --- | --- | --- |
| 1 | Netflix Data Cleaning & Preparation | Completed |
| 2 | Content Type Analysis Dashboard | Completed |
| 3 | Country-Wise Netflix Content Analysis | Completed |
| 4 | Trend Analysis by Release Year | Completed |

## Task 1: Netflix Data Cleaning & Preparation

**[Open Task 1](./Task_1_Netflix_Data_Cleaning)**

The project uses Python and Pandas to read the supplied Netflix dataset, handle missing information, clean inconsistent formatting, standardize columns, remove duplicate content entries, and export a cleaned CSV.

### Running Task 1

```bash
cd Task_1_Netflix_Data_Cleaning
python -m pip install -r requirements.txt
python task1_netflix_cleaning.py
```

The input dataset is in `input/netflix_original.csv`. The script writes `output/netflix_cleaned.csv` and `output/cleaning_summary.txt`.

### Results

- Original entries: **8,790**
- Cleaned entries: **8,786**
- Duplicate content entries removed: **4**
- Movies: **6,123**
- TV Shows: **2,663**

**Note:** The statistics describe the provided internship dataset, not Netflix's current catalogue.

## Task 2: Netflix Content Type Analysis Dashboard

**[Open Task 2](./Task_2_Content_Type_Analysis_Dashboard)**

The cleaned Netflix dataset contains **8,786** titles: **6,123 Movies (69.69%)** and **2,663 TV Shows (30.31%)**. Task 2 includes a reproducible Pandas analysis, Seaborn/Matplotlib plots, a dashboard preview, numeric results, and a written report.

### Running Task 2

```bash
cd Task_2_Content_Type_Analysis_Dashboard
python -m pip install -r requirements.txt
python task2_content_type_analysis.py
```

## Task 3: Country-Wise Netflix Content Analysis

**[Open Task 3](./Task_3_Country_Wise_Netflix_Content_Analysis)**

Analyzes country labels from the same Task 1 cleaned dataset. Among **8,786** total titles, **8,499** have a known country and **85** country labels appear. The leading labels are United States (3,240), India (1,056), and United Kingdom (638). Task 3 includes a Python analysis, downloadable data rankings, content-type comparisons, dashboard preview, and a Markdown report.

### Running Task 3

```bash
cd Task_3_Country_Wise_Netflix_Content_Analysis
python -m pip install -r requirements.txt
python task3_country_wise_analysis.py
```

## Task 4: Trend Analysis by Release Year

**[Open Task 4](./Task_4_Trend_Analysis_by_Release_Year)**

Python analysis of titles by original release year, including annual Movie/TV Show counts, year-on-year changes, charts, and a written report. Among 8,786 titles in the supplied dataset, the peak release year is **2018**, with **1,144** titles.

### Running Task 4

```bash
cd Task_4_Trend_Analysis_by_Release_Year
python -m pip install -r requirements.txt
python task4_release_year_trends.py
```

**All four internship tasks are complete.**

## Tools

Python, Pandas, Matplotlib, Seaborn, CSV.

## Author

Kunal Bagul
