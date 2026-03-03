import pandas as pd

def add_features(aliens, battles):

    numeric_cols = [
        "power",
        "combat",
        "speed",
        "durability",
        "intelligence"
    ]

    
    for col in numeric_cols:
        aliens[col] = pd.to_numeric(aliens[col], errors="coerce")

   
    aliens["power_score"] = aliens[numeric_cols].sum(axis=1)

    df = battles.merge(
        aliens,
        left_on="hero_name",
        right_on="name",
        how="left"
    )

    df["win_flag"] = df["battle_outcome"].str.lower().apply(
    lambda x: 1 if x == "win" else 0
    )

    return df