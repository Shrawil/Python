# Grouping and Aggregation

import pandas as pd

df = pd.DataFrame({
    "Name":   ["Aman", "Riya", "Karan", "Sneha", "Vivek", "Zoya"],
    "Dept":   ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "Salary": [45000, 62000, 38000, 71000, 54000, 67000],
    "Age":    [24, 29, 22, 35, 41, 31],
})

# Quick count
print(df["Dept"])
print(df["Dept"].unique())
print(df["Dept"].nunique())
print(df["Dept"].value_counts())

# Group By 
print(df.groupby("Dept")["Salary"].sum())
print(df.groupby("Dept")["Salary"].agg(["min", "max", "mean", "median"]))
print(df.groupby("Dept").agg(
    avg_salary = ("Salary", "mean"),
    oldest = ("Age", "max"),
    youngest = ("Age", "min"),
))
