from data_loader import load_dataset
from cleaner import clean_dataset
from menu import display_menu, handle_choice


DATA_PATH = "data/netflix_titles.csv"


def main():
    df = load_dataset(DATA_PATH)
    df = clean_dataset(df)

    running = True
    while running:
        choice = display_menu()
        running = handle_choice(choice, df)


if __name__ == "__main__":
    main()
