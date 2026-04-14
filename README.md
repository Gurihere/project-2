# COMP 115 – BC 2016 Census: Housing Affordability Analysis

## Description

This project analyzes housing affordability across British Columbia using the 2016 Census data. The program examines **215 Community Health Service Areas (CHSAs)** to identify regions where renters face disproportionate shelter cost burdens and evaluates whether rental subsidization rates are meeting the needs of those communities.

The analysis addresses two key questions:

1. **Which CHSAs have more than 50% of renters spending 30%+ of their income on housing?** — and are their subsidization rates sufficient?
2. **How do subsidization rates compare across BC's five Provincial Health Authorities (PHAs)?** — and are they aligned with regional need?

## Key Findings

- **18 CHSAs** have a shelter burden rate above 50%, meaning the majority of renters in those areas spend over 30% of their income on rent.
- High-burden areas tend to have **lower median incomes** but **comparable or higher rents**, creating a significant affordability gap.
- Subsidization rates in high-burden areas are **not substantially higher** than the provincial average, suggesting support is **insufficient**.
- **Vancouver Island** stands out with a high burden rate (41.5%) but the **lowest subsidization rate** (9.3%) of any region — a clear mismatch between need and support.
- **Vancouver Coastal** has both the highest burden rate (43.8%) and the highest subsidization rate (13.4%), though it may still fall short.

## Code Overview

The program is written in Python and uses the `pandas` library to load, filter, and summarize the census dataset. Key operations include:

- Loading and inspecting the CSV dataset
- Filtering CHSAs where `shelt_rent_30plus_rate > 50%`
- Comparing provincial averages against high-burden area averages
- Grouping data by Provincial Health Authority to compute summary statistics (mean, median, min, max, standard deviation)
- Printing formatted tables and interpretive conclusions

## Files
1.  `test.py` Main Python script that performs the analysis |
2.  `BC Census 2016 data (2).csv`  Dataset containing housing and income data for 215 CHSAs |

## How to Run

1. Clone or download this repository.
2. Make sure Python and `pandas` are installed:
   ```
   pip install pandas
   ```
3. Place both `test.py` and `BC Census 2016 data (2).csv` in the same folder.
4. Run the program:
   ```
   python test.py
   ```
5. The analysis results will be printed to the terminal.

## License

This project is for educational purposes as part of COMP 115 at Capilano University.
