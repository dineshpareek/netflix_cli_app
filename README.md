# Netflix Content Explorer (CLI)

A command-line application built in Python to explore and analyze Netflix Movies and TV Shows data.

This project demonstrates:

- Clean project structure
- Data cleaning and transformation
- Exploratory data analysis using pandas
- Separation of concerns (data, logic, UI)

## Dataset

Netflix Movies and TV Shows dataset from Kaggle.

## Features

- View total content count
- Compare Movies vs TV Shows
- Search titles by keyword
- Analyze content by country, year, and genre
- View top genres on Netflix

## Keep it minimal. Don’t add libraries you’re not using.

pandas>=2.0.0
numpy>=1.24.0
python-dateutil>=2.8.2
pytest>=7.4.0

pip install -r requirements.txt

That’s it for the CLI version. No plotting libraries yet.

## Project Structure (recap)

netflix_cli_app/
│
├── data/
│ └── netflix_titles.csv
│
├── src/
│ ├── main.py
│ ├── data_loader.py
│ ├── cleaner.py
│ ├── analyzer.py
│ ├── menu.py
│ └── utils.py
│
├── outputs/
│ └── reports.txt
│
└── README.md
