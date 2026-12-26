def get_median(numbers):
    numbers = sorted(numbers)
    middle = len(numbers) // 2
    if len(numbers) % 2 == 1:
        return numbers[middle]
    return (numbers[middle - 1] + numbers[middle]) / 2


print("StatLens")
text = input("Enter numbers separated by commas: ")

numbers = []
skipped = []
for item in text.split(","):
    item = item.strip()
    try:
        numbers.append(float(item))
    except ValueError:
        skipped.append(item)

if skipped:
    print("Skipped:", skipped)

if len(numbers) == 0:
    print("No valid numbers found.")
else:
    average = sum(numbers) / len(numbers)
    number_range = max(numbers) - min(numbers)
    median = get_median(numbers)

    if len(numbers) > 1:
        total = 0
        for number in numbers:
            total = total + (number - average) ** 2
        std_dev = (total / (len(numbers) - 1)) ** 0.5
    else:
        std_dev = 0

    print("Numbers:", numbers)
    print("Count:", len(numbers))
    print("Minimum:", min(numbers))
    print("Maximum:", max(numbers))
    print("Range:", number_range)
    print("Average:", average)
    print("Median:", median)
    print("Standard deviation:", round(std_dev, 2))

    if len(numbers) >= 4:
        sorted_numbers = sorted(numbers)
        half = len(sorted_numbers) // 2
        q1 = get_median(sorted_numbers[:half])
        q3 = get_median(sorted_numbers[-half:])
        print("Q1:", q1)
        print("Q3:", q3)

        iqr = q3 - q1
        low = q1 - 1.5 * iqr
        high = q3 + 1.5 * iqr
        outliers = []
        for number in numbers:
            if number < low or number > high:
                outliers.append(number)

        if outliers:
            print("Outliers:", outliers)
        else:
            print("No outliers found.")
    else:
        print("Need at least 4 numbers for quartiles and outliers.")
