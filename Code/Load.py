import pandas as pd

def load_data():
    aliens = pd.read_csv("Data/ben10_aliens_dataset.csv")
    battles = pd.read_csv("Data/ben10_battle_dataset.csv")
    return aliens, battles