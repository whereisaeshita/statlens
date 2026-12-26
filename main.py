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

    numbers.sort()
    middle = len(numbers) // 2
    if len(numbers) % 2 == 1:
        median = numbers[middle]
    else:
        median = (numbers[middle - 1] + numbers[middle]) / 2

    print("Numbers:", numbers)
    print("Count:", len(numbers))
    print("Minimum:", min(numbers))
    print("Maximum:", max(numbers))
    print("Range:", number_range)
    print("Average:", average)
    print("Median:", median)
