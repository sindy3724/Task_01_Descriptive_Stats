# Task_01_Descriptive_Stats

## Project Description

This project explores 246,745 Facebook ad purchases from the 2024 U.S. 
Presidential election using two independent Python scripts. The goal is to 
compute descriptive statistics on a real-world political advertising dataset 
first using only Python's standard library, then using Pandas — and to compare 
what each approach reveals.

## Dataset

**Source:** [Google Drive — 2024 Facebook Political Ads](https://drive.google.com/drive/folders/1e9FnDRyA-MWt_wLQHCctS5Dw60iC87oW?usp=sharing)

1. Download `fb_ads_president_scored_anon.csv` from the link above
2. Place it in your local Downloads folder or any folder of your choice
3. Update the `file_path` variable at the top of each script to match your path

**Do not commit the dataset file to the repository.**

## How to Run

### Phase 1 — Pure Python (no dependencies)
```
python pure_python_stats.py
```

### Phase 2 — Pandas
Install dependencies first:
```
pip install -r requirements.txt
```
Then run:
```
python pandas_stats.py
```

## Repository Structure
```
Task_01_Descriptive_Stats/
├── pure_python_stats.py   
├── pandas_stats.py        
├── README.md              
├── FINDINGS.md            
├── COMPARISON.md          
└── requirements.txt       
```

## Summary of Findings

- **246,745 ads** across **40 columns** spanning the full 2024 election cycle
- **Kamala Harris's page** ran the most ads — 22.5% of the entire dataset
- Ad creation **peaked on October 27, 2024**, just 9 days before Election Day
- **54.9%** of ads were advocacy messages; **27.2%** were attack ads
- **18.8%** of ads were flagged for incivility — roughly 1 in 5
- **Economy and health** were the most common policy topics
- Nearly **30% of ads mentioned no candidate** directly

See [FINDINGS.md] for the full narrative and 
[COMPARISON.md] for the approach comparison.

## Comparison of Approaches

Both scripts produced identical results across all 26 numeric columns — 
78 out of 78 comparisons matched. Pure Python forced explicit decisions about 
type inference and missing value handling that Pandas handles silently.
See [COMPARISON.md] for the full reflection.