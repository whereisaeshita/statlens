from stats import get_average, get_median, get_std_dev, get_quartiles, find_outliers
from reader import clean_numbers, get_columns, read_column


def test_average():
    assert get_average([1, 2, 3, 4, 5]) == 3


def test_median_odd_and_even():
    assert get_median([9, 1, 5]) == 5
    assert get_median([4, 1, 3, 2]) == 2.5


def test_std_dev():
    assert round(get_std_dev([2, 4, 4, 4, 5, 5, 7, 9]), 2) == 2.14
    assert get_std_dev([5]) == 0


def test_quartiles():
    assert get_quartiles([1, 2, 3, 4, 5, 6, 7]) == (2, 6)


def test_outliers():
    assert find_outliers([12, 14, 15, 12, 19, 100, 14, 13]) == [100]
    assert find_outliers([1, 2, 3, 4, 5]) == []


def test_clean_numbers():
    numbers, skipped = clean_numbers(["10", " abc", "", "nan", " 20 "])
    assert numbers == [10, 20]
    assert skipped == ["abc", "empty", "nan"]


def test_spaces_after_commas(tmp_path):
    file = tmp_path / "spaces.csv"
    file.write_text("name, score\nA, 10\nB, 20\n")
    assert get_columns(file) == ["name", "score"]
    assert read_column(file, "score") == ["10", "20"]


def test_sample_file():
    assert "exam_score" in get_columns("sample_data.csv")
    numbers, skipped = clean_numbers(read_column("sample_data.csv", "exam_score"))
    assert len(numbers) == 16
    assert find_outliers(numbers) == [42, 15]
