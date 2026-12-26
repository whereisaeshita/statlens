from stats import get_average, get_median, get_std_dev, get_quartiles, find_outliers
from reader import clean_numbers, get_columns, read_column


def show_line(name, value):
    print(f"{name:<20}{round(value, 2)}")


def show_results(numbers):
    print("-" * 30)
    show_line("Count", len(numbers))
    show_line("Minimum", min(numbers))
    show_line("Maximum", max(numbers))
    show_line("Range", max(numbers) - min(numbers))
    show_line("Average", get_average(numbers))
    show_line("Median", get_median(numbers))
    show_line("Standard deviation", get_std_dev(numbers))

    if len(numbers) >= 4:
        q1, q3 = get_quartiles(numbers)
        show_line("Q1", q1)
        show_line("Q3", q3)
        print("-" * 30)
        outliers = find_outliers(numbers)
        if outliers:
            print("Outliers:", outliers)
        else:
            print("No outliers found.")
    else:
        print("Need at least 4 numbers for quartiles and outliers.")


def analyze(items):
    numbers, skipped = clean_numbers(items)
    if skipped:
        print("Skipped:", skipped)
    if len(numbers) == 0:
        print("No valid numbers found.")
    else:
        show_results(numbers)


print("StatLens")

while True:
    print()
    print("1. Enter numbers")
    print("2. Read a csv file")
    print("3. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        text = input("Enter numbers separated by commas: ")
        analyze(text.split(","))
    elif choice == "2":
        file_name = input("File name: ")
        try:
            columns = get_columns(file_name)
        except OSError:
            print("Could not open that file.")
            continue
        if not columns:
            print("The file is empty.")
            continue
        print("Columns:", ", ".join(columns))
        column = input("Column name: ")
        if column in columns:
            analyze(read_column(file_name, column))
        else:
            print("Column not found.")
    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Please choose 1, 2 or 3.")
