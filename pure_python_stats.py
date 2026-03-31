import csv
import math
from collections import Counter
from statistics import median

file_path = "C:/Users/sindy/Downloads/fb_ads_president_scored_anon.csv"
data = []
columns = []

# ── Load the CSV ──────────────────────────────────────────────────────────────
with open(file_path, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    columns = list(reader.fieldnames)
    for row in reader:
        data.append(row)

print("=" * 60)
print("DATASET OVERVIEW")
print("=" * 60)
print(f"Total rows    : {len(data)}")
print(f"Total columns : {len(columns)}")
print()

# ── Helper: try to parse a value as float ─────────────────────────────────────
def to_float(value):
    if value is None:
        return None
    v = value.strip().replace(',', '').replace('$', '')
    if v == '' or v.lower() in ('n/a', 'na', 'null', 'none'):
        return None
    try:
        return float(v)
    except ValueError:
        return None

# ── Helper: infer column type ─────────────────────────────────────────────────
def infer_type(values):
    non_empty = [v for v in values if v and v.strip() != '']
    if not non_empty:
        return 'categorical'
    numeric_count = sum(1 for v in non_empty if to_float(v) is not None)
    if numeric_count / len(non_empty) > 0.5:
        return 'numeric'
    return 'categorical'

# ── Helper: numeric stats ─────────────────────────────────────────────────────
def compute_numeric_stats(values):
    floats = [to_float(v) for v in values]
    valid = [x for x in floats if x is not None]

    if not valid:
        return {
            'count': 0, 'mean': None, 'min': None, 'max': None,
            'std_dev': None, 'median': None
        }

    count = len(valid)
    mean  = sum(valid) / count
    min_v = min(valid)
    max_v = max(valid)
    variance = sum((x - mean) ** 2 for x in valid) / count
    std_dev  = math.sqrt(variance)
    med = median(valid)

    return {
        'count'  : count,
        'mean'   : mean,
        'min'    : min_v,
        'max'    : max_v,
        'std_dev': std_dev,
        'median' : med,
    }

# ── Helper: categorical stats ─────────────────────────────────────────────────
def compute_categorical_stats(values):
    non_empty = [v.strip() for v in values if v and v.strip() != '']
    counter   = Counter(non_empty)

    if not counter:
        return {
            'count': 0, 'unique': 0, 'mode': None,
            'mode_freq': 0, 'top5': []
        }

    mode_val, mode_freq = counter.most_common(1)[0]
    top5 = counter.most_common(5)

    return {
        'count'    : len(non_empty),
        'unique'   : len(counter),
        'mode'     : mode_val,
        'mode_freq': mode_freq,
        'top5'     : top5,
    }

# ── Missing value counts ───────────────────────────────────────────────────────
print("=" * 60)
print("MISSING VALUES PER COLUMN")
print("=" * 60)
missing_counts = {}
for col in columns:
    col_values = [row[col] for row in data]
    missing    = sum(1 for v in col_values if v is None or v.strip() == '')
    missing_counts[col] = missing
    pct = missing / len(data) * 100
    print(f"  {col:<50} {missing:>6} missing  ({pct:.1f}%)")
print()

# ── Per-column analysis ────────────────────────────────────────────────────────
print("=" * 60)
print("PER-COLUMN STATISTICS")
print("=" * 60)

for col in columns:
    col_values = [row[col] for row in data]
    col_type   = infer_type(col_values)

    print(f"\n{'─' * 60}")
    print(f"  Column  : {col}")
    print(f"  Type    : {col_type}")
    print(f"  Missing : {missing_counts[col]}")

    if col_type == 'numeric':
        stats = compute_numeric_stats(col_values)
        print(f"  Count   : {stats['count']}")
        if stats['mean'] is not None:
            print(f"  Mean    : {stats['mean']:.4f}")
            print(f"  Min     : {stats['min']:.4f}")
            print(f"  Max     : {stats['max']:.4f}")
            print(f"  Std Dev : {stats['std_dev']:.4f}")
            print(f"  Median  : {stats['median']:.4f}")
    else:
        stats = compute_categorical_stats(col_values)
        print(f"  Count   : {stats['count']}")
        print(f"  Unique  : {stats['unique']}")
        print(f"  Mode    : {stats['mode']}  (freq: {stats['mode_freq']})")
        print(f"  Top 5 values:")
        for val, freq in stats['top5']:
            pct = freq / len(data) * 100
            print(f"    {str(val):<40} {freq:>6}  ({pct:.1f}%)")

print()
print("=" * 60)
print("ANALYSIS COMPLETE")
print("=" * 60)
