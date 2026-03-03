Ben10 Battle Analytics
Project Overview

This project analyzes battle performance data inspired by the Ben 10 universe.

The objective is to simulate a structured data pipeline similar to a real-world Data Analyst / Junior Data Engineer workflow — from raw data ingestion to analytical insight generation.

Datasets

The project uses two main datasets:

1. Alien Dataset

Contains hero-level attributes:

hero_name, power, combat, speed, durability, intelligence,
heat, water, electricity, nature, ice
2. Battle Dataset

Contains battle-level information:

hero_name, villain_name, battle_outcome,
terrain, hero_total_power, villain_total_power
Data Pipeline

The project follows a modular pipeline design:

1. Load Data

Read CSV files using Pandas

Validate dataset structure

Inspect data types and missing values

2. Clean Data

Normalize column names

Remove duplicates

Standardize categorical fields

Handle missing values

3. Feature Engineering

Compute power_score using hero attributes

Merge hero statistics with battle records

Create binary win_flag variable

Prepare dataset for analysis

4. Analysis

Compute win rate per hero

Rank heroes by performance

Calculate correlation between:

power_score ↔ win_flag
Key Results

Correlation between power_score and win_flag:

0.10

This indicates a weak positive relationship.
Raw power alone does not strongly determine victory.

Top 3 heroes by win rate:

1. Upgrade      - 63%
2. Alien X      - 61%
3. Cannonbolt   - 60%
Project Structure
ben10-battle-analytics/
│
├── Data/
│   ├── ben10_aliens_dataset.csv
│   └── ben10_battle_dataset.csv
│
├── Code/
│   ├── Load.py
│   ├── Clean.py
│   ├── Feature_engineering.py
│   ├── Analysis.py
│
├── output/
├── Main.py
└── README.md
Technologies Used

Python

Pandas

NumPy

How to Run
python Main.py
Skills Demonstrated

Data cleaning and preprocessing

Feature engineering

Data merging and transformation

KPI calculation

Correlation analysis

Modular pipeline design