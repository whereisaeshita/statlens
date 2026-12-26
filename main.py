import csv
import math


def get_average(numbers):
    return sum(numbers) / len(numbers)


def get_median(numbers):
    numbers = sorted(numbers)
    middle = len(numbers) // 2
    if len(numbers) % 2 == 1:
        return numbers[middle]
    return (numbers[middle - 1] + numbers[middle]) / 2


def get_std_dev(numbers):
    if len(numbers) < 2:
        return 0
    average = get_average(numbers)
    total = 0
    for number in numbers:
        total = total + (number - average) ** 2
    return (total / (len(numbers) - 1)) ** 0.5


def get_quartiles(numbers):
    numbers = sorted(numbers)
    half = len(numbers) // 2
    q1 = get_median(numbers[:half])
    q3 = get_median(numbers[-half:])
    return q1, q3


def find_outliers(numbers):
    q1, q3 = get_quartiles(numbers)
    iqr = q3 - q1
    low = q1 - 1.5 * iqr
    high = q3 + 1.5 * iqr
    outliers = []
    for number in numbers:
        if number < low or number > high:
            outliers.append(number)
    return outliers


def show_results(numbers):
    print("Count:", len(numbers))
    print("Minimum:", min(numbers))
    print("Maximum:", max(numbers))
    print("Range:", max(numbers) - min(numbers))
    print("Average:", round(get_average(numbers), 2))
    print("Median:", get_median(numbers))
    print("Standard deviation:", round(get_std_dev(numbers), 2))

    if len(numbers) >= 4:
        q1, q3 = get_quartiles(numbers)
        print("Q1:", q1)
        print("Q3:", q3)
        outliers = find_outliers(numbers)
        if outliers:
            print("Outliers:", outliers)
        else:
            print("No outliers found.")
    else:
        print("Need at least 4 numbers for quartiles and outliers.")


def clean_numbers(items):
    numbers = []
    skipped = []
    for item in items:
        if item is None or item.strip() == "":
            skipped.append("empty")
            continue
        item = item.strip()
        try:
            number = float(item)
        except ValueError:
            skipped.append(item)
            continue
        if math.isfinite(number):
            numbers.append(number)
        else:
            skipped.append(item)
    return numbers, skipped


def get_columns(file_name):
    with open(file_name, encoding="utf-8-sig", errors="replace") as file:
        return csv.DictReader(file).fieldnames


def read_column(file_name, column):
    values = []
    with open(file_name, encoding="utf-8-sig", errors="replace") as file:
        for row in csv.DictReader(file):
            values.append(row[column])
    return values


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
