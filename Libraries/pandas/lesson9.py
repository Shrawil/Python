# Date and Time

# Dates are one of the most common sources of bugs in real data. 
# They usually arrive as plain text, and text can't do date arithmetic or sorting properly.

import pandas as pd

df = pd.DataFrame({
    "date": ["2026-01-15", "2026-02-03", "2026-02-28"],
    "start": ["2026-01-15", "2026-02-03", "2026-02-28"],
    "end": ["2026-03-15", "2026-04-03", "2026-05-28"],
    "amount": [4000, 4300, 2300],
})
print(df.dtypes)    # date    object   <- just text!

# Converting with to_datetime
df["date"] = pd.to_datetime(df["date"])
df["start"] = pd.to_datetime(df["start"])
df["end"] = pd.to_datetime(df["end"])
print(df.dtypes)    # date    datetime64[ns]
# Now Pandas understands these as real dates. 

# If your format is unusual (like 15/01/2026), 
# say so explicitly, because day-first versus month-first is a famous source of 
# silent mistakes:
print(pd.to_datetime(df["date"], format="%d/%m/%Y"))

# The .dt accessor
# Just like .str for text, .dt gives you date parts:
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day_name()

# Date arithmetic
gap = df["end"] - df["start"]        # Timedelta column
print(gap.dt.days)                   # the same, as plain integers

# Filtering by date
print(df[df["date"] >= "2026-02-01"])
print(df[df["date"].dt.month == 2])

# Grouping by month
print(df.groupby(df["date"].dt.month)["amount"].sum())