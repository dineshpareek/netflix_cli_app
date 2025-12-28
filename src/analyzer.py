import pandas as pd


def content_count(df: pd.DataFrame) -> dict:
    return df["type"].value_counts().to_dict()


def content_by_year(df: pd.DataFrame) -> pd.Series:
    return df["release_year"].value_counts().sort_index()


def top_countries(df: pd.DataFrame, top_n: int = 10) -> pd.Series:
    return (
        df["country"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(top_n)
    )


def top_genres(df: pd.DataFrame, top_n: int = 10) -> pd.Series:
    return (
        df["listed_in"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(top_n)
    )


def search_titles(df: pd.DataFrame, keyword: str) -> pd.DataFrame:
    return df[df["title"].str.contains(keyword, case=False, na=False)]
