import pandas as pd
import numpy as np

series = pd.Series([10,20,30,40])

print(series)
print(series.values)
print(series.dtypes)
print(series.index)

marks = pd.Series([85, 92, 78], index=["Maths", "Python", "DBMS"])
print(marks["Maths"])
print(marks["Python"])
print(marks["DBMS"])
print(marks[["Maths", "Python"]])

data = {"Maths":85, "Python":92, "DBMS":78}
marks = pd.Series(data)

print(marks.loc["Maths"])
print(marks.iloc[0])

print(marks.mean())
print(marks.describe())
print(marks.max())
print(marks.head(1))
print(marks.tail(1))