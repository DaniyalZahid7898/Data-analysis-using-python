import pandas as pd

def clean_data(df):
    """
    Clean the Titanic dataset.
    """
    df = df.drop(columns=["Cabin"])                # Remove high-missing column
    df["Age"].fillna(df["Age"].median(), inplace=True)
    df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)
    df["Fare"].fillna(df["Fare"].median(), inplace=True)
    df["Sex"] = df["Sex"].map({"male": 0, "female": 1})
    df = pd.get_dummies(df, columns=["Embarked"])
    return df

if __name__ == "__main__":
    import data_acquisition
    df = data_acquisition.load_data()
    df_clean = clean_data(df)
    print(df_clean.isnull().sum())