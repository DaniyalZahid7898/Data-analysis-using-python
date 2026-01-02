import matplotlib.pyplot as plt
import seaborn as sns

def plot_survival_by_sex(df):
    sns.barplot(x="Sex", y="Survived", data=df)
    plt.title("Survival Rate by Sex")
    plt.xlabel("Sex (0=Male, 1=Female)")
    plt.ylabel("Survival Rate")
    plt.show()

if __name__ == "__main__":
    import data_acquisition, data_cleaning
    df = data_acquisition.load_data()
    df_clean = data_cleaning.clean_data(df)
    plot_survival_by_sex(df_clean)