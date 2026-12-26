from stats import get_average, get_median, get_std_dev, get_quartiles, find_outliers
from reader import clean_numbers, get_columns, read_column


def make_line(name, value):
    return f"{name:<20}{round(value, 2)}"


def make_report(title, numbers):
    lines = []
    lines.append("Results for " + title)
    lines.append("-" * 30)
    lines.append(make_line("Count", len(numbers)))
    lines.append(make_line("Minimum", min(numbers)))
    lines.append(make_line("Maximum", max(numbers)))
    lines.append(make_line("Range", max(numbers) - min(numbers)))
    lines.append(make_line("Average", get_average(numbers)))
    lines.append(make_line("Median", get_median(numbers)))
    lines.append(make_line("Standard deviation", get_std_dev(numbers)))

    if len(numbers) >= 4:
        q1, q3 = get_quartiles(numbers)
        lines.append(make_line("Q1", q1))
        lines.append(make_line("Q3", q3))
        lines.append("-" * 30)
        outliers = find_outliers(numbers)
        if outliers:
            lines.append("Outliers: " + str(outliers))
        else:
            lines.append("No outliers found.")
    else:
        lines.append("Need at least 4 numbers for quartiles and outliers.")

    return "\n".join(lines)


def save_report(report):
    try:
        with open("report.txt", "a", encoding="utf-8") as file:
            file.write(report + "\n\n")
        print("Saved to report.txt")
    except OSError:
        print("Could not save the report.")


def analyze(title, items):
    numbers, skipped = clean_numbers(items)
    if skipped:
        print("Skipped:", skipped)
    if len(numbers) == 0:
        print("No valid numbers found.")
        return

    report = make_report(title, numbers)
    print()
    print(report)
    print()
    answer = input("Save this report? (y/n): ")
    if answer.strip().lower() == "y":
        save_report(report)


print("StatLens")

while True:
    print()
    print("1. Enter numbers")
    print("2. Read a csv file")
    print("3. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        text = input("Enter numbers separated by commas: ")
        analyze("typed numbers", text.split(","))
    elif choice == "2":
        file_name = input("File name: ").strip()
        try:
            columns = get_columns(file_name)
        except OSError:
            print("Could not open that file.")
            continue
        if not columns:
            print("The file is empty.")
            continue
        print("Columns:", ", ".join(columns))
        column = input("Column name: ").strip()
        if column in columns:
            analyze(column, read_column(file_name, column))
        else:
            print("Column not found.")
    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Please choose 1, 2 or 3.")
