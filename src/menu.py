from utils import print_header, safe_int_input
import analyzer


def display_menu() -> int:
    print_header("Netflix Content Explorer")
    print("1. View content count")
    print("2. View content by year")
    print("3. Top countries")
    print("4. Top genres")
    print("5. Search title")
    print("6. Exit")

    return safe_int_input("Choose an option: ")


def handle_choice(choice: int, df):
    if choice == 1:
        result = analyzer.content_count(df)
        print(result)

    elif choice == 2:
        print(analyzer.content_by_year(df))

    elif choice == 3:
        print(analyzer.top_countries(df))

    elif choice == 4:
        print(analyzer.top_genres(df))

    elif choice == 5:
        keyword = input("Enter title keyword: ")
        print(analyzer.search_titles(df, keyword)[["title", "type", "release_year"]])

    elif choice == 6:
        print("Exiting application.")
        return False

    else:
        print("Invalid choice.")

    return True
