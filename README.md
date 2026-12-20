# Python Data Analytics Internship

Data Analysis Using Python internship tasks for **Auspify Technologies**.

## Task Progress

| Task | Project | Status |
| --- | --- | --- |
| 1 | Netflix Data Cleaning & Preparation | Completed |
| 2 | Content Type Analysis Dashboard | Planned |
| 3 | Country-Wise Netflix Content Analysis | Planned |
| 4 | Trend Analysis by Release Year | Planned |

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

## Tools

Python, Pandas, CSV.

## Author

Kunal Bagul
