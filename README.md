# StatLens

StatLens is a small Python program that shows basic statistics for a list of numbers and finds outliers (values that are far away from the rest). The numbers can be typed in or read from a CSV file.

## Features

- Type numbers or read a column from a CSV file
- Shows count, minimum, maximum, range, average, median and standard deviation
- Shows quartiles (Q1 and Q3) and finds outliers
- Tells you which values were skipped because they are not numbers
- Can save the results in `report.txt`

## Technologies used

- Python 3 (only the standard library is needed to run it)
- pytest for the tests

## How to run

```bash
git clone https://github.com/whereisaeshita/statlens.git
cd statlens
python main.py
```

## Example

Choose option 2, then enter `sample_data.csv` and `exam_score`:

```text
Results for exam_score
------------------------------
Count               16
Minimum             15.0
Maximum             99.0
Range               84.0
Average             78.38
Median              83.5
Standard deviation  20.98
Q1                  78.5
Q3                  88.5
------------------------------
Outliers: [42.0, 15.0]
```

## How outliers are found

Q1 is the median of the lower half of the numbers and Q3 is the median of the upper half. The IQR is Q3 - Q1. A number is an outlier if it is below Q1 - 1.5 x IQR or above Q3 + 1.5 x IQR.

## Files

- `main.py` - menu, results and saving the report
- `stats.py` - calculations
- `reader.py` - reads the CSV and cleans the values
- `test_stats.py` - tests
- `sample_data.csv` - example data

## Running the tests

```bash
pip install pytest
python -m pytest
```

## Known limitations

- It analyzes one column at a time
- Quartiles can be a little different from Excel because there is more than one way to calculate them
- If two columns have the same name, only the last one is used
- Numbers with commas inside, like 1,000, are not supported when typing
- Extremely large numbers (like 1e200) can crash the program

## Future improvements

- Analyze all columns at once
- Draw a simple chart
- Compare two columns
