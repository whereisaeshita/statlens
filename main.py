print("StatLens")
text = input("Enter numbers separated by commas: ")

numbers = []
for item in text.split(","):
    numbers.append(float(item))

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
