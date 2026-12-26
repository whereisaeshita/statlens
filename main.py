print("StatLens")
text = input("Enter numbers separated by commas: ")

numbers = []
for item in text.split(","):
    numbers.append(float(item))

average = sum(numbers) / len(numbers)
number_range = max(numbers) - min(numbers)

print("Numbers:", numbers)
print("Count:", len(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Range:", number_range)
print("Average:", average)
