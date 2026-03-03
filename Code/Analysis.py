def compute_win_rate(df):
    win_rate = df.groupby("hero_name").agg(
        total=("win_flag", "count"),
        wins=("win_flag", "sum")
    )

    win_rate["win_rate"] = win_rate["wins"] / win_rate["total"]

    return win_rate.sort_values("win_rate", ascending=False)
def top_powerful_aliens(df):
    return df.groupby("hero_name")["power_score"].mean().sort_values(ascending=False).head(5)
