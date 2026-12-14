# Pivot table

import pandas as pd

df = pd.DataFrame({
    "name":   ["Aman", "Aman", "Riya", "Riya", "Karan"],
    "subject":   ["Maths", "Python", "Maths", "Python", "Python"],
    "score":  [78, 85, 92, 88, 64],
})

# Using pivot.
print(df.pivot_table(index="name", columns="subject", values="score"))

# Using aggregate function in pivot.
print(df.pivot_table(index="name", columns="subject", values="score", aggfunc="sum"))

# Working with margins.
print(df.pivot_table(index="name", columns="subject", values="score", aggfunc="sum", margins=True))

# Changing the margin name.
print(df.pivot_table(index="name", columns="subject", values="score", aggfunc="sum", margins=True, margins_name="Total"))