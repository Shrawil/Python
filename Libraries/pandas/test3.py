import pandas as pd

df = pd.read_csv("students.csv")
print(df)

# Read the file into df. Print head() and info().
print(df.head())
print(df.info())

# Print the number of missing values in each column.
print(df.isna().sum())

# Print the rows where Marks is missing.
print(df[df["Marks"].isna()])

# Print how many duplicate rows exist, then remove them (reassign df).
print(df.duplicated().sum())
print(df.drop_duplicates())

# Fill missing Marks with the mean of Marks, 
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
print(df)
# missing Attendance with the median of Attendance,
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].median())
print(df) 
# and missing City with "Unknown". 
df["City"] = df["City"].fillna("Unknown")
print(df)
# (Compute the mean and median after removing duplicates.)
df = df.drop_duplicates()
print(df["Marks"].mean())
print(df["Attendance"].median())

# Round Marks to the nearest whole number and convert it to int. 
df["Marks"] = df["Marks"].astype(int)
# Print df.dtypes to confirm.
print(df.dtypes)

# Add a column Result that is "Pass" when Marks >= 60 and "Fail" otherwise, using np.where.
import numpy as np
df["Result"] = np.where(df["Marks"] >= 60, "Pass", "Fail")

# Print the final table, then save it as cleaned_students.csv without the index.
print(df)
df.to_csv("cleaned_students.csv", index=False)

# Bonus: in a comment, explain what would appear in cleaned_students.csv if you forgot index=False, and why.
# If we haven't used index = False, it would add an unnamed column having index in each row starting from 0 to len(total rows)-1.