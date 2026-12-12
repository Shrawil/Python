import pandas as pd
import numpy as np

data = {
    "ID": [101, 102, 103],
    "Salary": [25000, 35000, 45000],
    "Experience": [1, 3, 5],
    "Performance": [65, 78, 92]
}


df = pd.DataFrame(data)

print(df)
print(df.values)
print(df.dtypes)
print(df.index)
print(df["ID"])
print(df["Salary"])
print(df["Experience"])
print(df["Performance"])
print(df[["Salary", "Performance"]])

print(pd.Series(data))

print(np.sum(df["Salary"]))
print(df.describe())
print(df.head(1))
print(df.tail(1))