## Student Performance Dataset

A small Python project that generates a synthetic student dataset (`students.csv`) for practising data cleaning and analysis with pandas.

## What it does

- Creates 120 students with: `StudentID`, `Department`, `StudyHours`, `Attendance`, `Marks`
- Marks depend on study hours and attendance, plus some random noise
- Adds deliberate data problems to practise cleaning:
  - 1 missing value (`Marks` of row 5)
  - 1 outlier (`Marks` = 5 for row 10)
  - 1 duplicate row (copy of row 3)

## Requirements

- Python 3.13
- numpy, pandas

```
pip install numpy pandas
```

## Usage

1. Save the script as `make_data.py` (do **not** name it `csv.py` or `pandas.py`, as that conflicts with Python's built-in modules and causes a circular import error).
2. Run it (in IDLE press F5, or `python make_data.py`).
3. `students.csv` is created in the same folder.

## Example: load the data

```python
import pandas as pd

df = pd.read_csv("students.csv")
print(df.head())
print(df.isna().sum())        # missing values
print(df.duplicated().sum())  # duplicate rows
print(df.describe())          # spot outliers
```

## Ideas to practise

- Fill or drop the missing `Marks` value
- Remove the duplicate row with `drop_duplicates()`
- Detect and handle the outlier
- Average marks per department with `groupby`
- Plot study hours vs marks with matplotlib / seaborn
- Train a simple regression model to predict `Marks`
-
