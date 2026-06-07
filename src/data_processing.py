
import pandas as pd

def clean_data(df):
    """
    Remove duplicate rows from the dataset.
    """
    return df.drop_duplicates()

if __name__ == "__main__":
    df = pd.read_csv("data/dataset.csv")

    cleaned_df = clean_data(df)

    print("Original Shape:", df.shape)
    print("Cleaned Shape:", cleaned_df.shape)
