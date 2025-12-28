import pandas as pd
import pytest
from src.data_loader import load_dataset


def test_load_dataset_success():
    df = load_dataset("tests/sample_netflix_data.csv")

    assert isinstance(df, pd.DataFrame)
    assert df.shape[0] == 4
    assert df.shape[1] == 12


def test_load_dataset_schema():
    df = load_dataset("tests/sample_netflix_data.csv")

    expected_columns = {
        "show_id",
        "type",
        "title",
        "director",
        "cast",
        "country",
        "date_added",
        "release_year",
        "rating",
        "duration",
        "listed_in",
        "description",
    }

    assert set(df.columns) == expected_columns


def test_load_dataset_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_dataset("tests/does_not_exist.csv")
