import pandas as pd
from src.cleaner import clean_dataset


def load_raw_df():
    return pd.read_csv("tests/sample_netflix_data.csv")


def test_clean_dataset_adds_duration_numeric():
    df = load_raw_df()
    cleaned_df = clean_dataset(df)

    assert "duration_numeric" in cleaned_df.columns
    assert cleaned_df["duration_numeric"].notna().any()


def test_clean_dataset_fills_missing_values():
    df = load_raw_df()
    cleaned_df = clean_dataset(df)

    assert cleaned_df["country"].isna().sum() == 0
    assert cleaned_df["director"].isna().sum() == 0
    assert cleaned_df["rating"].isna().sum() == 0


def test_clean_dataset_date_conversion():
    df = load_raw_df()
    cleaned_df = clean_dataset(df)

    assert cleaned_df["date_added"].dtype.name.startswith("datetime")
