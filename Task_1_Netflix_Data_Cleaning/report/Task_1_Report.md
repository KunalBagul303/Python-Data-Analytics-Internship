# Task 1 — Netflix Data Cleaning & Preparation

**Auspify Technologies · Data Analysis Using Python Internship**

## Objective
Prepare the provided Netflix dataset for reporting and further analysis.

## Method
1. Imported 8,790 rows and 10 columns using Pandas.
2. Inspected empty values and placeholder labels such as `Not Given`.
3. Trimmed inconsistent whitespace; removed duplicate content records while preserving the original data.
4. Standardized `type`, `rating`, dates, and missing country/director labels.
5. Exported the clean data to `output/netflix_cleaned.csv`.

## Results
| Metric | Result |
| --- | ---: |
| Original records | 8,790 |
| Final records | 8,786 |
| Duplicates removed | 4 |
| Director placeholders originally present | 2,588 |
| Country placeholders originally present | 287 |
| Formatting inconsistencies corrected | 9 |
| Movies | 6,123 |
| TV Shows | 2,663 |

The final file has no Pandas null values. Missing descriptive information has **not** been guessed: records with unavailable country or director labels use `Unknown`.

## Reproduce
```bash
pip install -r requirements.txt
python task1_netflix_cleaning.py
```

Inspect `output/cleaning_summary.txt` and `output/netflix_cleaned.csv` for the results.

## Conclusion
The Netflix dataset is cleaner, consistent, and ready for the following content type, country, and release year analyses. Findings apply only to the provided dataset, not the current Netflix catalogue.
