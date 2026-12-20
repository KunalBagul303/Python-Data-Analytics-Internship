# Task 3 Report - Country-Wise Netflix Content Analysis

**Auspify Technologies | Data Analysis Using Python Internship**  
**Student:** Kunal Bagul  
**Level:** Medium

## Objective
Rank the countries assigned to titles in the cleaned Netflix CSV, visualize country-wise distribution, and summarize findings.

## Methodology
1. Loaded the Task 1 cleaned dataset (8,786 titles) using Pandas.
2. Standardized country labels and separated multiple countries per title when listed.
3. Excluded `Unknown` values from country rankings without guessing missing countries.
4. Counted unique titles per country and identified the top ten.
5. Created a country ranking chart, Movie vs TV Show comparison and dashboard.
6. Exported the counts and summarized the insights.

## Results
- **8,786** titles processed.
- **8,499** titles have an identified country.
- **287** titles have country `Unknown`.
- **85** unique known country labels appear in the dataset.
- **United States** leads the ranking with **3,240** titles (38.12% of known-country titles).

### Top 10 Countries

| Rank | Country | Titles |
|---:|---|---:|
| 1 | United States | 3,240 |
| 2 | India | 1,056 |
| 3 | United Kingdom | 638 |
| 4 | Pakistan | 420 |
| 5 | Canada | 271 |
| 6 | Japan | 259 |
| 7 | South Korea | 214 |
| 8 | France | 213 |
| 9 | Spain | 182 |
| 10 | Mexico | 138 |

![Country analysis chart](../charts/country_wise_dashboard.svg)

## Findings
The United States is the most common country label, followed by India (1,056 titles) and the United Kingdom (638 titles). Rankings are based on the country values in the supplied CSV, rather than real-time Netflix title availability.

## Interpretation and Limitations
A country label is **not** evidence of current streaming availability, production investment, or the definitive production country. Some datasets may list more than one country for a title; counting titles once per listed country means country-level totals can exceed the count of unique titles. The results apply only to the provided dataset.

## Conclusion
The supplied Netflix dataset has a strong concentration of US-associated titles, with India and the UK occupying the next two ranks. This analysis provides a reproducible basis for further country-level reporting.
