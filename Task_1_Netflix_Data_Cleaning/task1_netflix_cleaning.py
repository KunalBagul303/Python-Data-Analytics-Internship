"""Task 1 (Easy): Netflix Data Cleaning & Preparation.

Source: Netflix dataset provided with the Auspify Technologies internship task.
Run: python task1_netflix_cleaning.py
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "input" / "netflix_original.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# STEP 1 - Load the given CSV dataset with Pandas.
df = pd.read_csv(INPUT_FILE)
original_rows = len(df)
original_columns = len(df.columns)
original_nulls = int(df.isna().sum().sum())
exact_duplicates = int(df.duplicated().sum())

# STEP 2 - Identify real nulls and missing-information placeholders.
# The input uses "Not Given" instead of blank cells in two important fields.
missing_markers = {"", "not given", "n/a", "na", "null", "none"}
placeholder_counts = {}
for column in ["director", "country"]:
    values = df[column].astype("string").str.strip().str.casefold()
    placeholder_counts[column] = int(values.isin(missing_markers).sum())

# STEP 3 - Correct extra whitespace and inconsistent text formatting.
text_columns = df.select_dtypes(include=["object", "string"]).columns
whitespace_cells = 0
for column in text_columns:
    before = df[column].astype("string")
    after = before.str.replace(r"\s+", " ", regex=True).str.strip()
    whitespace_cells += int((before != after).fillna(False).sum())
    df[column] = after

# Standardize missing information without inventing country or director names.
for column in ["director", "country"]:
    is_missing = df[column].isna() | df[column].str.casefold().isin(missing_markers)
    df.loc[is_missing, column] = "Unknown"

# Standardize content type, rating and the date format.
df["type"] = df["type"].str.casefold().map(
    {"movie": "Movie", "tv show": "TV Show"}
).fillna(df["type"])
df["rating"] = df["rating"].str.upper()
df["date_added"] = pd.to_datetime(
    df["date_added"], format="%m/%d/%Y", errors="coerce"
).dt.strftime("%Y-%m-%d")
df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce").astype("Int64")

# STEP 4 - Remove repeated content records, ignoring their unique show_id values.
# Different show_ids can refer to exactly the same title and metadata.
content_columns = [column for column in df.columns if column != "show_id"]
content_duplicates = int(df.duplicated(subset=content_columns).sum())
df = df.drop_duplicates(subset=content_columns, keep="first").reset_index(drop=True)

# STEP 5 - Export cleaned data and a short data-quality summary.
OUTPUT_FILE = OUTPUT_DIR / "netflix_cleaned.csv"
df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

final_nulls = int(df.isna().sum().sum())
movies = int(df["type"].eq("Movie").sum())
tv_shows = int(df["type"].eq("TV Show").sum())
unknown_directors = int(df["director"].eq("Unknown").sum())
unknown_countries = int(df["country"].eq("Unknown").sum())

summary = f"""TASK 1 - NETFLIX DATA CLEANING & PREPARATION
==================================================
Source dataset: Netflix titles (provided CSV)
Rows before cleaning: {original_rows:,}
Columns: {original_columns}
Actual empty/null cells before cleaning: {original_nulls:,}
'Not Given'/missing director entries before cleaning: {placeholder_counts['director']:,}
'Not Given'/missing country entries before cleaning: {placeholder_counts['country']:,}
Exact duplicate rows (including show_id): {exact_duplicates:,}
Duplicate content entries (excluding show_id): {content_duplicates:,}
Whitespace-formatted cells corrected: {whitespace_cells:,}
Rows after cleaning: {len(df):,}
Rows removed as duplicate content: {original_rows - len(df):,}
Remaining empty/null cells: {final_nulls:,}
Directors recorded as Unknown: {unknown_directors:,}
Countries recorded as Unknown: {unknown_countries:,}
Movies: {movies:,}
TV Shows: {tv_shows:,}
Date format: YYYY-MM-DD

Cleaning choices:
- Missing director/country labels are changed from 'Not Given' to 'Unknown'.
- Unknown entries are NOT guessed or replaced with invented values.
- Text whitespace and category formatting are standardized.
- Duplicate titles are removed ONLY when all other content fields match.
- Unique show_id values of retained records are preserved.
- The input dataset is kept separately and is never overwritten.

Cleaned data: output/netflix_cleaned.csv
"""
(OUTPUT_DIR / "cleaning_summary.txt").write_text(summary, encoding="utf-8")

print(summary)
print("CLEANED DATASET - FIRST 5 ROWS")
print(df.head(5).to_string(index=False))
print("\nTask 1 completed successfully.")