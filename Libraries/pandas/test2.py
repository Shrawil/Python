import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Karan", "Sneha", "Vivek", "Zoya"],
    "Dept": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "Salary": [45000, 62000, 38000, 71000, 54000, 67000],
    "Age": [24, 29, 22, 35, 41, 31],
}

emp = pd.DataFrame(data)

# 1. Print the shape, the column names, and the dtypes.
print("Shape:", emp.shape)
print("Columns:", list(emp.columns))
print("Dtypes:\n", emp.dtypes)

# 2. Print only the Name and Salary columns.
print("Name and Salary:\n", emp[["Name", "Salary"]])

# 3. Print the row for Vivek using loc (the index is the default 0 to 5), then print the cell holding Sneha's Age using iloc.
print("Vivek's row:\n", emp.loc[4])
print("Sneha's age:", emp.iloc[3, 3])

# 4. Add a column Tax equal to 10% of the salary.
emp["Tax"] = emp["Salary"] * 0.10

# 5. Add a boolean column Senior that is True when Age is greater than 30.
emp["Senior"] = emp["Age"] > 30

# 6. Print the employees in IT earning more than 40000.
print("IT earning > 40000:\n", emp[(emp["Dept"] == "IT") & (emp["Salary"] > 40000)])

# 7. Print the employees who are in HR or Finance using isin.
print("HR or Finance:\n", emp[emp["Dept"].isin(["HR", "Finance"])])

# 8. Print the whole table sorted by Salary from highest to lowest.
sorted_emp = emp.sort_values("Salary", ascending=False)
print("Sorted by salary:\n", sorted_emp)

# 9. Print the Name and Salary of only the top 3 earners. (Hint: sort first, then head.)
print("Top 3 earners:\n", sorted_emp[["Name", "Salary"]].head(3))

# 10. Bonus: explain in a comment why emp[emp["Dept"] == "IT" and emp["Age"] > 25] fails, and write the correct version.
# `and` needs ONE True/False, but a column comparison produces a whole Series
# of booleans, so Python raises "truth value of a Series is ambiguous".
# `&` works element-by-element, and each condition needs its own parentheses.
print(emp[(emp["Dept"] == "IT") & (emp["Age"] > 25)])