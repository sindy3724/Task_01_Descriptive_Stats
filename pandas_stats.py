
import pandas as pd

file_path = "C:/Users/sindy/Downloads/fb_ads_president_scored_anon.csv"

# ── Load the dataset ──────────────────────────────────────────────────────────
df = pd.read_csv(file_path)

print("=" * 60)
print("DATASET OVERVIEW")
print("=" * 60)
print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
print()

# ── Basic structure ───────────────────────────────────────────────────────────
print("=" * 60)
print("DATA TYPES (dtypes)")
print("=" * 60)
print(df.dtypes)
print()

print("=" * 60)
print("DATASET INFO")
print("=" * 60)
df.info()
print()

# ── Missing values ────────────────────────────────────────────────────────────
print("=" * 60)
print("MISSING VALUES PER COLUMN")
print("=" * 60)
missing = df.isnull().sum()
missing_pct = (missing / len(df)) * 100
missing_df = pd.DataFrame({'Missing Count': missing, 'Missing %': missing_pct.round(1)})
print(missing_df[missing_df['Missing Count'] > 0])
print(f"\nColumns with no missing values: {(missing == 0).sum()}")
print()

# ── Identify numeric vs categorical columns ───────────────────────────────────
numeric_cols = df.select_dtypes(include='number').columns.tolist()
categorical_cols = df.select_dtypes(exclude='number').columns.tolist()

print("=" * 60)
print(f"NUMERIC COLUMNS ({len(numeric_cols)}): {numeric_cols}")
print("=" * 60)
print()
print("=" * 60)
print(f"CATEGORICAL COLUMNS ({len(categorical_cols)}): {categorical_cols}")
print("=" * 60)
print()

# ── Summary statistics: numeric ───────────────────────────────────────────────
print("=" * 60)
print("SUMMARY STATISTICS — NUMERIC COLUMNS (describe)")
print("=" * 60)
print(df[numeric_cols].describe())
print()

# ── Summary statistics: categorical ──────────────────────────────────────────
print("=" * 60)
print("SUMMARY STATISTICS — CATEGORICAL COLUMNS (describe)")
print("=" * 60)
print(df[categorical_cols].describe())
print()

# ── Categorical: value_counts + nunique ──────────────────────────────────────
print("=" * 60)
print("CATEGORICAL COLUMNS — value_counts() & nunique()")
print("=" * 60)
for col in categorical_cols:
    print(f"\n{'─' * 60}")
    print(f"  Column  : {col}")
    print(f"  Unique  : {df[col].nunique()}")
    print(f"  Top 5 values:")
    top5 = df[col].value_counts().head(5)
    for val, count in top5.items():
        pct = count / len(df) * 100
        print(f"    {str(val):<50} {count:>6}  ({pct:.1f}%)")
print()

# ── Numeric: detailed stats ───────────────────────────────────────────────────
print("=" * 60)
print("NUMERIC COLUMNS — DETAILED STATS")
print("=" * 60)
for col in numeric_cols:
    print(f"\n{'─' * 60}")
    print(f"  Column  : {col}")
    print(f"  Count   : {df[col].count()}")
    print(f"  Mean    : {df[col].mean():.4f}")
    print(f"  Min     : {df[col].min():.4f}")
    print(f"  Max     : {df[col].max():.4f}")
    print(f"  Std Dev : {df[col].std(ddof=0):.4f}")   # ddof=0 matches pure Python
    print(f"  Median  : {df[col].median():.4f}")
print()

# ── Comparison with pure Python results ──────────────────────────────────────
print("=" * 60)
print("COMPARISON: PANDAS vs PURE PYTHON (numeric columns)")
print("=" * 60)

# Pure Python results from pure_python_stats.py output
pure_python_results = {
    'illuminating_scam':                        {'mean': 0.0716, 'std_dev': 0.2579, 'median': 0.0},
    'illuminating_election_integrity_Truth':    {'mean': 0.0501, 'std_dev': 0.2181, 'median': 0.0},
    'illuminating_msg_type_advocacy':           {'mean': 0.5486, 'std_dev': 0.4976, 'median': 1.0},
    'illuminating_msg_type_issue':              {'mean': 0.3816, 'std_dev': 0.4858, 'median': 0.0},
    'illuminating_msg_type_attack':             {'mean': 0.2719, 'std_dev': 0.4449, 'median': 0.0},
    'illuminating_msg_type_image':              {'mean': 0.2227, 'std_dev': 0.4161, 'median': 0.0},
    'illuminating_msg_type_cta':                {'mean': 0.5728, 'std_dev': 0.4947, 'median': 1.0},
    'illuminating_cta_subtype_engagement':      {'mean': 0.1249, 'std_dev': 0.3306, 'median': 0.0},
    'illuminating_cta_subtype_fundraising':     {'mean': 0.2285, 'std_dev': 0.4199, 'median': 0.0},
    'illuminating_cta_subtype_voting':          {'mean': 0.1438, 'std_dev': 0.3509, 'median': 0.0},
    'illuminating_topic_covid':                 {'mean': 0.0249, 'std_dev': 0.1557, 'median': 0.0},
    'illuminating_topic_economy':               {'mean': 0.1221, 'std_dev': 0.3274, 'median': 0.0},
    'illuminating_topic_education':             {'mean': 0.0143, 'std_dev': 0.1188, 'median': 0.0},
    'illuminating_topic_environment':           {'mean': 0.0212, 'std_dev': 0.1442, 'median': 0.0},
    'illuminating_topic_foreign_policy':        {'mean': 0.0053, 'std_dev': 0.0724, 'median': 0.0},
    'illuminating_topic_governance':            {'mean': 0.0256, 'std_dev': 0.1581, 'median': 0.0},
    'illuminating_topic_health':                {'mean': 0.1092, 'std_dev': 0.3119, 'median': 0.0},
    'illuminating_topic_immigration':           {'mean': 0.0336, 'std_dev': 0.1801, 'median': 0.0},
    'illuminating_topic_lgbtq_issues':          {'mean': 0.0032, 'std_dev': 0.0567, 'median': 0.0},
    'illuminating_topic_military':              {'mean': 0.0022, 'std_dev': 0.0466, 'median': 0.0},
    'illuminating_topic_race_and_ethnicity':    {'mean': 0.0124, 'std_dev': 0.1108, 'median': 0.0},
    'illuminating_topic_safety':                {'mean': 0.0337, 'std_dev': 0.1805, 'median': 0.0},
    'illuminating_topic_social_and_cultural':   {'mean': 0.1058, 'std_dev': 0.3076, 'median': 0.0},
    'illuminating_topic_technology_and_privacy':{'mean': 0.0012, 'std_dev': 0.0340, 'median': 0.0},
    'illuminating_topic_womens_issue':          {'mean': 0.0809, 'std_dev': 0.2727, 'median': 0.0},
    'illuminating_incivility':                  {'mean': 0.1875, 'std_dev': 0.3903, 'median': 0.0},
}

print(f"\n{'Column':<45} {'Metric':<10} {'Pure Python':>12} {'Pandas':>12} {'Match':>6}")
print("─" * 90)

for col in numeric_cols:
    if col not in pure_python_results:
        continue
    pp = pure_python_results[col]
    pd_mean   = round(df[col].mean(), 4)
    pd_std    = round(df[col].std(ddof=0), 4)
    pd_median = round(df[col].median(), 4)

    for metric, pp_val, pd_val in [
        ('mean',    pp['mean'],    pd_mean),
        ('std_dev', pp['std_dev'], pd_std),
        ('median',  pp['median'],  pd_median),
    ]:
        match = "YES" if abs(pp_val - pd_val) < 0.0001 else "NO"
        print(f"  {col:<43} {metric:<10} {pp_val:>12.4f} {pd_val:>12.4f} {match:>6}")

print()
print("=" * 60)
print("ANALYSIS COMPLETE")
print("=" * 60)

