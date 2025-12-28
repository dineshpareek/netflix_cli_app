import pandas as pd


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and preprocess Netflix dataset.

    - Convert date_added to datetime
    - Extract numeric duration
    - Handle missing values
    - Normalize text columns

    Args:
        df (pd.DataFrame): Raw dataset

    Returns:
        pd.DataFrame: Cleaned dataset
    """
    df = df.copy()

    # Date conversion
    df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

    # Handle missing values
    df["country"] = df["country"].fillna("Unknown")
    df["director"] = df["director"].fillna("Not Available")

    # Duration extraction
    df["duration_numeric"] = (
        df["duration"]
        .str.extract(r"(\d+)")
        .astype("float")
    )

    # Normalize text
    df["type"] = df["type"].str.strip()
    df["rating"] = df["rating"].fillna("Unrated")

    return df
