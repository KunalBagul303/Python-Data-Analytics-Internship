# Task 1 — Netflix Data Cleaning & Preparation

Auspify Technologies — Data Analysis Using Python internship.

## Goal
Use Python and Pandas to import the Netflix dataset, identify missing information, fix whitespace and formatting, standardize `country`, `rating`, and `type`, remove duplicated content, and export a clean CSV.

## Files
- `task1_netflix_cleaning.py`: cleaning program
- `input/netflix_original.csv`: original data
- `output/netflix_cleaned.csv`: cleaned data
- `output/cleaning_summary.txt`: results
- `requirements.txt`: pandas dependency

## Run
```bash
python -m pip install -r requirements.txt
python task1_netflix_cleaning.py
```

## Results
| Metric | Value |
| --- | ---: |
| Original records | 8,790 |
| Cleaned records | 8,786 |
| Duplicate content records removed | 4 |
| Movies | 6,123 |
| TV Shows | 2,663 |

Missing director/country values are marked `Unknown` rather than guessed. The original input is retained.
