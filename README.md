# Project Ben10 Battle Analytics

## Project Overview

Ben10 Battle Analytics is a data pipeline project designed to simulate a real-world analytical workflow. The project processes structured battle data inspired by the Ben 10 universe and transforms raw CSV datasets into analytical insights.

The objective is to build a modular ETL-style pipeline that performs data loading, cleaning, transformation, feature engineering, and statistical analysis to evaluate hero battle performance.

---

## Alien Dataset

The first dataset contains hero-level attributes stored in CSV format.

Each file contains metadata about a hero and their abilities.

Sample Data Columns:
```
hero_name, power, combat, speed, durability, intelligence,
heat, water, electricity, nature, ice
```

---

## Battle Dataset

The second dataset contains battle-level records in CSV format.

Each record represents a battle between a hero and a villain.

Sample Data Columns:
```
hero_name, villain_name, battle_outcome,
terrain, hero_total_power, villain_total_power
```

---

## Schema for Battle Performance Analysis

#### Fact Table
battle_records - records associated with battle events.

Columns for the table:
```
hero_name, villain_name, terrain,
hero_total_power, villain_total_power,
battle_outcome, win_flag
```

#### Dimension Tables

##### heroes
```
hero_name, power, combat, speed,
durability, intelligence,
heat, water, electricity, nature, ice,
power_score
```

---

## Data Pipeline

#### Load Data
- Read CSV files using Pandas
- Validate dataset structure
- Inspect data types and missing values

#### Clean Data
- Normalize column names
- Remove duplicates
- Standardize categorical fields
- Handle missing values

#### Feature Engineering
- Compute power_score using hero attributes
- Merge hero statistics with battle records
- Create binary win_flag variable
- Prepare dataset for analysis

#### Analysis
- Compute win rate per hero
- Rank heroes by performance
- Calculate correlation between:
```
power_score ↔ win_flag
```

---

## Key Results

Correlation between power_score and win_flag:
```
0.10
```

This indicates a weak positive relationship. Raw power alone does not strongly determine victory.

Top 3 heroes by win rate:
```
Upgrade - 63%
Alien X - 61%
Cannonbolt - 60%
```

---

## Project Structure
```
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
```

---

## How to Run

Create required environment and install dependencies:
```
pip install pandas numpy
```

Run the pipeline:
```
python Main.py
```

---

## Technologies Used

- Python
- Pandas
- NumPy