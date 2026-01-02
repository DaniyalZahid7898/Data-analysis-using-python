import os
import pandas as pd

# Absolute path to project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Absolute path to CSV file
DATA_PATH = os.path.join(BASE_DIR, "data", "titanic.csv")

def load_data():
    print("Looking for file at:")
    print(DATA_PATH)
    return pd.read_csv(DATA_PATH)

if __name__ == "__main__":
    df = load_data()
    print(df.head())