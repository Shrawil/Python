import pandas as pd

data = {
    "Name": ["A", "B", "C", "D"],
    "Age": [25, 37, 23, 40],
    "Salary": [45000, 50000, 38000, 71000],
    "Dept": ["IT", "HR", "IT", "Finance"],
}

df = pd.DataFrame(data)

print(df)
print(df.head(1))
print(df.tail(1))
print(df.shape)
print(df.columns)
print(df.index)
print(df.dtypes)
print(df.info())
print(df.describe())
print(df[["Name", "Age"]])
print(df)
df["Bonus"] = df["Salary"] * 1.10
df["Experience"] = [3,5,2,3]
df["Senior"] = df["Experience"] > 3
df.loc[df["Name"] == "A", "Salary"] = 55000
df["Experience"] += 1
print(df)
print(df.sort_values("Salary"))
print(df.sort_values(["Experience", "Age"]))