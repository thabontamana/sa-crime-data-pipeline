# SA Crime Data Pipeline

A Python project that cleans, validates and analyses South African Police Service (SAPS) quarterly crime statistics. AWS deployment is planned as the next stage.

## Data source
SAPS Crime Statistics, 2nd quarter 2026/2027 (July to September), station-level release. Published at https://www.saps.gov.za/services/crimestats.php. The raw Excel file is not stored in this repo.

## What the project does
1. **Loads** the "RAW Data" sheet (about 55,800 rows, one row per police station and crime type).
2. **Cleans** it: skips title rows, renames columns, converts counts to numbers, keeps station-level rows only (51,656 rows), and checks for missing values and duplicates (none found).
3. **Removes double counting.** The file mixes individual offences with category totals and sub-categories. I kept only the 17 community-reported serious crimes plus 4 police-detected offences, so nothing is counted twice.
4. **Validates** the result against SAPS's own "17 community-reported serious crimes" total. It matches exactly for every year from 2022 to 2026.
5. **Analyses** trends and produces charts.

## Key findings (July to September)
- Community-reported serious crime fell **11.2%** nationally between 2022 (402,510 cases) and 2026 (357,531 cases).
- Among individual offences recorded in 2026, drug-related crime (61,011), theft not mentioned elsewhere (58,847) and common assault (45,861) were the highest.
- Drug-related crime and drunk driving are detected through police action, so those figures reflect policing activity as well as crime levels.
- These are recorded cases. A decline may reflect fewer crimes, fewer reports, or both.

## Files
- `clean_data.py`: loads and cleans the raw Excel data
- `check_crimes.py`: lists every crime category to find roll-up rows
- `fix_crimes.py`: removes double counting and validates against the SAPS total
- `analysis.py`: trend analysis and charts
- `chart1_national_trend.png`, `chart2_provinces.png`, `chart3_kzn_stations.png`

## How to run
Download the SAPS Excel file into a `data` folder, then:

    pip install pandas openpyxl matplotlib
    python clean_data.py
    python fix_crimes.py
    python analysis.py

## Tools
Python, pandas, matplotlib, Git and GitHub.

## Next steps
- Add earlier quarters for longer trends
- Deploy on AWS (S3, Lambda and Athena) as a serverless pipeline
- Add a station-level dashboard

## Author
Thabo Ntamana. BA Criminology graduate, AWS Certified Cloud Practitioner, Google Data Analytics and Cybersecurity certified.