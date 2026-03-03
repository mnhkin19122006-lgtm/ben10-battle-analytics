import os
from Code.Load import load_data
from Code.Clean import clean_data
from Code.Feature_engineering import add_features
from Code.Analysis import compute_win_rate

def main():
    # Step 1: Load data
    aliens, battles = load_data()

    # Step 2: Clean data
    aliens, battles = clean_data(aliens, battles)

   # Step 3: Feature Engineering
    print("Battle columns:", battles.columns)
    df = add_features(aliens, battles)
   # Step 4 : Analysis
    correlation = df[["power_score", "win_flag"]].corr()
    print("\nCorrelation between power_score and win_flag:")
    print(correlation)

    win_rate = compute_win_rate(df)

    os.makedirs("output", exist_ok=True)

    win_rate.to_csv("output/win_rate.csv")

    print("\nTop 5 Win Rate:")
    print(win_rate.head())


if __name__ == "__main__":
    main()