# Cleaning text with .str
# Real data is messy: extra spaces, inconsistent capitalization, emails in mixed case. 
# Text columns have a special .str accessor 
# that applies Python string methods to every value at once, 
# like vectorized operations for text.

import pandas as pd

df = pd.DataFrame({
    "name":  ["  aman SHARMA ", "RIYA verma", "karan  singh", "Sneha Gupta "],
    "email": ["Aman@Gmail.com", "riya@yahoo.com", "KARAN@gmail.com", "sneha@outlook.com"],
})

# Basic functions 
df["name"].str.strip()    # removes spaces at both ends
df["email"].str.lower()   # lowercase everything
df["name"].str.title()    # "aman sharma" -> "Aman Sharma"
df["name"].str.len()      # length of each string

# You can chain them, reading left to right:
df["name_clean"] = df["name"].str.strip().str.title()

# Replacing text
df["email"].str.replace("gmail", "google")

# Row 3, "karan  singh", has two spaces between the words, and strip() only fixes the ends. 
# To collapse repeated spaces, use a small regular expression:
df["name"].str.replace(r"\s+", " ", regex=True)
# \s+ means "one or more whitespace characters", and it's replaced with a single space.

# Splitting text
parts = df["email"].str.split("@", expand=True)
print(parts)
# expand=True turns the pieces into separate columns.
# Without it you'd get a column of Python lists, which is harder to use. 
# You can then assign them:
df["user"] = parts[0]
df["domain"] = parts[1]

# Searching inside text
df["email"].str.contains("gmail")          # True/False per row
df[df["email"].str.contains("gmail")]      # filter rows

# Matching is case-sensitive: "KARAN@gmail.com" contains "gmail", 
# but "Aman@Gmail.com" does not. Lowercase first, or pass case=False. 
# If the column has missing values, contains returns NaN for them and the filter fails, 
# so add na=False.

# Other handy ones: 
print(df["name"].str.startswith("A"))
print(df["name"].str.endswith(".com"))