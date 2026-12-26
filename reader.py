import csv
import math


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
        return csv.DictReader(file, skipinitialspace=True).fieldnames


def read_column(file_name, column):
    values = []
    with open(file_name, encoding="utf-8-sig", errors="replace") as file:
        for row in csv.DictReader(file, skipinitialspace=True):
            values.append(row[column])
    return values
