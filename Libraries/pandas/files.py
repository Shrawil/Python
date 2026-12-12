import pandas as pd

emp = {
    "Name": ["A", "B", "C", "D"],
    "Age": [42, 33, 35, 45],
    "Dept": ["IT", "Finance", "IT", "HR"],
    "Salary": [50000, 45000, 62000, 35000]
}

emp_df = pd.DataFrame(emp)

# To create csv file out of a dataframe.
emp_df.to_csv("emp.csv", index=False)

df = pd.read_csv("students.csv")
print(df)
print(df.isna()) # Return True if a value is NAN and False if value is not NAN.
print(df.notna()) # Return True if a value is not NAN and False if value is NAN.
print(df.isna().sum()) # Return total number of NAN in each row.
print(df["Name"].isna().sum()) # Returns total number of NAN in a given row.

print(df.dropna()) # Drops all rows with NAN value.
print(df.dropna(subset=["Marks"])) # Drop rows with Marks is NAN.
print(df.dropna(how="all")) # Drop rows where EVERYTHING is NAN.

print(df)
df["Marks"] = df["Marks"].fillna(0)
df["City"] = df["City"].fillna("HouseLess")
df["Marks"] = df["Marks"].astype(int)
print(df)