# Task 2 - Netflix Content Type Analysis Dashboard

**Auspify Technologies | Data Analysis Using Python Internship**

**Difficulty:** Easy | **Tools:** Python, Pandas, Matplotlib, Seaborn.

## Objective
Analyze the distribution of Movies and TV Shows in the cleaned Netflix data from Task 1. Compare content counts and proportions, create charts, and summarize the findings.

## Results

| Content Type | Count | Share |
|---|---:|---:|
| Movie | 6,123 | 69.69% |
| TV Show | 2,663 | 30.31% |
| **Total** | **8,786** | **100.00%** |

**Key finding:** Movies outnumber TV Shows by **3,460** titles, a ratio of approximately **2.30:1**.

![Content analysis dashboard](charts/netflix_content_dashboard.svg)

## Workflow
1. Load Task 1 cleaned Netflix data.
2. Count Movies and TV Shows.
3. Calculate each content type's percentage.
4. Create a bar chart, donut chart and combined dashboard.
5. Save findings and charts.

## Running the Code

\`\`\`bash
pip install -r requirements.txt
python task2_content_type_analysis.py
\`\`\`

The script reads \`input/netflix_cleaned.csv\` and exports three PNG charts to \`charts/\`, with text and CSV results in \`output/\`.

## Files
- \`task2_content_type_analysis.py\`: Fully reproducible Python source code.
- \`input/netflix_cleaned.csv\`: Input data cleaned in Task 1.
- \`output/content_type_counts.csv\`: Numeric comparison.
- \`output/content_type_summary.txt\`: Key findings.
- \`output/execution_log.txt\`: Output from a successful run.
- \`charts/netflix_content_dashboard.svg\`: GitHub-viewable preview; the Python program generates its own PNG dashboard.
- \`report/Task_2_Report.md\`: Written analysis and conclusions.

The downloadable Task 2 ZIP additionally contains PNG charts, screenshots and a one-page PDF report.

## Limitations
The figures describe **only the provided Netflix internship CSV**, not a live Netflix inventory. Title counts do not measure viewing popularity.

**Author:** Kunal Bagul
