import pandas as pd
from src.analyzer import (
    content_count,
    top_countries,
    top_genres,
    search_titles,
)


def load_test_df():
    return pd.read_csv("tests/sample_netflix_data.csv")


def test_content_count_returns_expected_keys():
    df = load_test_df()
    result = content_count(df)

    assert "Movie" in result
    assert "TV Show" in result
    assert sum(result.values()) == 4


def test_top_countries_returns_series():
    df = load_test_df()
    result = top_countries(df, top_n=3)

    assert isinstance(result, pd.Series)
    assert len(result) <= 3


def test_top_genres_returns_series():
    df = load_test_df()
    result = top_genres(df, top_n=3)

    assert isinstance(result, pd.Series)
    assert len(result) <= 3


def test_search_titles_exact_match():
    df = load_test_df()

    title_to_search = df.iloc[0]["title"]
    result = search_titles(df, title_to_search)

    assert not result.empty
    assert result.iloc[0]["title"] == title_to_search
