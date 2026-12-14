# Pivot table

import pandas as pd

df = pd.DataFrame({
    "name":   ["Aman", "Aman", "Riya", "Riya", "Karan"],
    "subject":   ["Maths", "Python", "Maths", "Python", "Python"],
    "score":  [78, 85, 92, 88, 64],
})

#With groupby on two columns you get a long list:
#merged.groupby(["name", "subject"])["score"].mean()
#With pivot_table, one grouping goes down the side (rows) and the other goes across the top (columns):
print(df.pivot_table(index="name", columns="subject", values="score"))

#Read the arguments like a sentence:
#index="name": one row per student
#columns="subject": one column per subject
#values="score": the numbers to fill the grid
#aggfunc="mean": how to combine numbers when several land in one cell ("sum", "count", "max" all work)

# Using aggregate function in pivot.
print(df.pivot_table(index="name", columns="subject", values="score", aggfunc="sum"))

# margins=True adds an All row and column. With aggfunc="mean" they hold averages (the average per student, per subject, and overall), 
# and with aggfunc="sum" they'd hold totals.
print(df.pivot_table(index="name", columns="subject", values="score", aggfunc="sum", margins=True))

# Changing the name of margin row & column, by default it is "All".
print(df.pivot_table(index="name", columns="subject", values="score", aggfunc="sum", margins=True, margins_name="Total"))