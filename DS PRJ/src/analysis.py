import pandas as pd

def descriptive_stats(df):
    """
    Generate descriptive statistics.
    """
    return df.describe()

def survival_rate(df):
    """
    Calculate survival rate by gender.
    """
    return df.groupby("Sex")["Survived"].mean()

if __name__ == "__main__":
    import data_acquisition, data_cleaning
    df = data_acquisition.load_data()
    df_clean = data_cleaning.clean_data(df)

    print(descriptive_stats(df_clean))
    print("\nSurvival Rate by Gender:")
    print(survival_rate(df_clean))