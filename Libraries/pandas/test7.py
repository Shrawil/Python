import pandas as pd

jan = pd.DataFrame({"product": ["Laptop", "Phone", "Tablet"], "units": [10, 25, 7]})
feb = pd.DataFrame({"product": ["Laptop", "Phone"], "units": [12, 30]})
mar = pd.DataFrame({
    "product": ["Laptop", "Phone", "Tablet"],
    "units": [9, 28, 11],
    "returns": [1, 0, 2]
})

# Predict, then check: in a comment, how many rows will you get if you stack jan and feb? 
# Print the result with a fresh index and confirm with .shape.
# 3 (jan) + 2 (feb) = 5
print(pd.concat([jan, feb], ignore_index=True))
print(pd.concat([jan, feb]).shape)

# Add a month column to all three tables, 
jan["month"] = "Jan"
feb["month"] = "Feb"
mar["month"] = "Mar"
# then stack all three into one DataFrame called all_sales.
all_sales = pd.concat([jan, feb, mar], ignore_index=True)

# Predict first: how many NaN values will be in the returns column? 
# (Total rows - rows in mar) because jan and feb dont have returns column.
# Then confirm with isna().sum(). (Hint: which tables don't have that column?)
print(all_sales["returns"].isna().sum()) # Yep total rows = 8 and rows in mar = 3, 8 - 3 = 5

# Which product sold the most units across all three months? 
# Use groupby, and print the full totals so you can see the comparison.
print(all_sales.groupby("product")["units"].sum())

# Bonus: make a pivot table with products as rows and months as columns, 
# with total units in the cells. (You just learned this, so it should come quickly!)
print(all_sales.pivot_table(index="product", columns="month", values="units", aggfunc="sum", margins=True))

# Bonus 2: in a comment, say in your own words when you'd use merge and when you'd use concat.
# To join tables through key i would use merge, to stack tables without key i would use concat.