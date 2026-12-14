import pandas as pd

df = pd.DataFrame({
    "name":  ["  aman SHARMA ", "RIYA verma", "karan  singh", "Sneha Gupta "],
    "email": ["Aman@Gmail.com", "riya@yahoo.com", "KARAN@gmail.com", "sneha@outlook.com"],
})

# Predict first: in a comment, 
# write what "karan  singh" should become after a full clean (no stray spaces, one space between words, each word capitalized). 
# Then build a name_clean column and print it to check.
# Hint: you'll chain three methods, and the order matters because of the double space.

# "karan  singh" should become "Karan Singh"
df["name_clean"] = df["name"].str.strip().str.replace(r"\s+", " ", regex=True).str.title()
print(df)

# Create email_clean with all emails in lowercase.
df["email_clean"] = df["email"].str.lower()
print(df)

# Split email_clean at @ to make two new columns, user and domain.
parts = df["email_clean"].str.split("@", expand=True)
df[["user", "domain"]] = parts
print(df)

# Print only the rows whose email is a Gmail address.
print(df[df["email_clean"].str.contains("gmail")])

# Print how many people use each domain, with value_counts.
print(df["domain"].value_counts())

# Create a first_name column from name_clean. 
parts = df["name_clean"].str.split(" ", expand=True)
df["first_name"] = parts[0]
print(df)

# Bonus: in a comment, explain in a sentence why df["name"].strip() raises an error but df["name"].str.strip() works.
# Because .strip() is a string function and df is an series object that does not have strip attribute.