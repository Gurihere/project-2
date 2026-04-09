import pandas as pd

# ── Load the dataset ─────────────────────────────────────────────────────────
df = pd.read_csv(r"C:\Users\ASUS\Desktop\COMP 115 test files\COMP PROJECT2\BC census 2016 data (2).csv")

print("=" * 70)
print("COMP 115 – BC 2016 Census: Housing Affordability Analysis")
print("=" * 70)
print(f"\nDataset loaded: {len(df)} Community Health Service Areas (CHSA)")
print(f"Columns: {list(df.columns)}\n")


# ══════════════════════════════════════════════════════════════════════════════
# TASK 1: CHSAs where shelt_rent_30plus_rate > 50%
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 70)
print("TASK 1: CHSAs with shelt_rent_30plus_rate > 50%")
print("=" * 70)

# Filter for areas where more than 50% of renters spend 30%+ of income
# on shelter costs
high_burden = df[df["shelt_rent_30plus_rate"] > 50].copy()

print(f"\nNumber of CHSAs with rate > 50%: {len(high_burden)}\n")

# Display relevant columns for these areas
cols_task1 = [
    "chsa", "pha",
    "shelt_rent_30plus_rate",
    "shelt_rent_subsidized_rate",
    "shelt_rent_mo_cost_mean",
    "shelt_rent_mo_cost_median",
    "income_total_mean",
    "income_total_median"
]

# Sort by shelt_rent_30plus_rate descending for clarity
high_burden_sorted = high_burden[cols_task1].sort_values(
    "shelt_rent_30plus_rate", ascending=False
)

print(high_burden_sorted.to_string(index=False))

# ── Analysis: Are subsidization rates appropriate? ───────────────────────────
print("\n" + "-" * 70)
print("Analysis: Are rental subsidization rates appropriate?")
print("-" * 70)

# Compare high-burden areas to provincial averages
prov_avg_subsidy = df["shelt_rent_subsidized_rate"].mean()
prov_avg_burden  = df["shelt_rent_30plus_rate"].mean()
prov_avg_income  = df["income_total_median"].mean()
prov_avg_rent    = df["shelt_rent_mo_cost_median"].mean()
 
high_avg_subsidy = high_burden["shelt_rent_subsidized_rate"].mean()
high_avg_burden  = high_burden["shelt_rent_30plus_rate"].mean()
high_avg_income  = high_burden["income_total_median"].mean()
high_avg_rent    = high_burden["shelt_rent_mo_cost_median"].mean()

print(f"\n{'Metric':<40} {'Provincial Avg':>15} {'High-Burden Avg':>16}")
print("-" * 72)
print(f"{'Shelter burden rate (%)':<40} {prov_avg_burden:>15.1f} {high_avg_burden:>16.1f}")
print(f"{'Subsidization rate (%)':<40} {prov_avg_subsidy:>15.1f} {high_avg_subsidy:>16.1f}")
print(f"{'Median monthly rent ($)':<40} {prov_avg_rent:>15.0f} {high_avg_rent:>16.0f}")
print(f"{'Median total income ($)':<40} {prov_avg_income:>15.0f} {high_avg_income:>16.0f}")

print("""
Interpretation:
- These high-burden CHSAs have a shelter cost burden rate well above
  the provincial average, meaning a much larger share of renters are
  spending 30%+ of their income on housing.
- Their median incomes tend to be lower than the provincial average,
  while their median rents are comparable or only slightly lower,
  creating a significant affordability gap.
- Despite having greater need, their average subsidization rate is
  comparable to (or lower than) the provincial average.
- Conclusion: The subsidization rates in these areas appear INSUFFICIENT
  and should be adjusted upward to better address the disproportionate
  shelter cost burden faced by renters in these communities.
""")


# ══════════════════════════════════════════════════════════════════════════════
# TASK 2: Do subsidization rates differ across the 5 PHA regions?
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 70)
print("TASK 2: Subsidization rates across Provincial Health Authorities")
print("=" * 70)

# Group by PHA and compute summary statistics for subsidization rate
pha_stats = df.groupby("pha").agg(
    num_chsa=("chsa", "count"),
    subsidy_mean=("shelt_rent_subsidized_rate", "mean"),
    subsidy_median=("shelt_rent_subsidized_rate", "median"),
    subsidy_min=("shelt_rent_subsidized_rate", "min"),
    subsidy_max=("shelt_rent_subsidized_rate", "max"),
    subsidy_std=("shelt_rent_subsidized_rate", "std"),
    burden_mean=("shelt_rent_30plus_rate", "mean"),
    income_median_mean=("income_total_median", "mean")
).reset_index()

print("\nSubsidization rate summary by PHA region:\n")
print(f"{'PHA':<22} {'# CHSA':>6} {'Mean':>7} {'Median':>8} "
      f"{'Min':>6} {'Max':>6} {'Std Dev':>8}")
print("-" * 70)

for _, row in pha_stats.iterrows():
    print(f"{row['pha']:<22} {row['num_chsa']:>6} "
          f"{row['subsidy_mean']:>7.1f} {row['subsidy_median']:>8.1f} "
          f"{row['subsidy_min']:>6.1f} {row['subsidy_max']:>6.1f} "
          f"{row['subsidy_std']:>8.1f}")

# Show burden rate alongside for context
print("\n\nContext: Average shelter burden and income by PHA:\n")
print(f"{'PHA':<22} {'Avg Subsidy Rate':>16} {'Avg Burden Rate':>16} "
      f"{'Avg Median Income':>18}")
print("-" * 75)

for _, row in pha_stats.iterrows():
    print(f"{row['pha']:<22} {row['subsidy_mean']:>15.1f}% "
          f"{row['burden_mean']:>15.1f}% "
          f"${row['income_median_mean']:>16,.0f}")

print("""
Interpretation:
- Subsidization rates DO differ across the five PHA regions.
- Vancouver Coastal has the highest average subsidization rate (13.4%),
  followed by Interior (11.6%), Fraser (10.7%), Northern (10.6%),
  and Vancouver Island (9.3%).
- Vancouver Coastal also has the highest average shelter burden rate
  (43.8%), suggesting its higher subsidization is a response to
  expensive urban housing, though it may still be insufficient.
- Vancouver Island has a high burden rate (41.5%) but the lowest
  subsidization rate (9.3%), indicating a potential mismatch between
  need and support in that region.
- Northern has the lowest burden rate (26.4%) but wide variation in
  subsidization (std dev 9.2), suggesting uneven distribution
  within the region.
- Overall, the variation suggests subsidization rates are not fully
  aligned with regional shelter cost burdens and should be reviewed
  to ensure equitable distribution.
""")

print("=" * 70)
print("End of Analysis")
print("=" * 70)