import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input dataset
DATA_PATH = BASE_DIR / "dataset" / "retail_sales_dataset.csv"

# Output cleaned dataset
OUTPUT_PATH = BASE_DIR / "output" / "reports" / "cleaned_retail_sales.csv"


def clean_data():

    # Load original dataset
    df = pd.read_csv(DATA_PATH)

    print("Original Dataset Shape:", df.shape)

    # Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Check duplicate records
    print("\nDuplicate Records:", df.duplicated().sum())

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Remove duplicate records
    df.drop_duplicates(inplace=True)

    # Remove rows with missing values
    df.dropna(inplace=True)

    # Save cleaned dataset
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print("\nData Cleaning Completed!")
    print("Cleaned Dataset Shape:", df.shape)
    print("Cleaned Dataset Saved At:", OUTPUT_PATH)


if __name__ == "__main__":
    clean_data()