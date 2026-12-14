import pandas as pd

sales = pd.DataFrame({
    "Order":    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Region":   ["North", "South", "North", "East", "South",
                 "North", "East", "South", "East", "North"],
    "Product":  ["Laptop", "Phone", "Phone", "Laptop", "Laptop",
                 "Tablet", "Phone", "Tablet", "Tablet", "Laptop"],
    "Quantity": [2, 5, 3, 1, 4, 6, 2, 3, 5, 1],
    "Price":    [50000, 20000, 20000, 50000, 50000,
                 15000, 20000, 15000, 15000, 50000],
})
sales["Revenue"] = sales["Quantity"] * sales["Price"]

# Predict one cell by hand first: what should the North/Laptop cell be in a revenue pivot? 
# Write your number in a comment. (Hint: look at which orders are North and Laptop.)
# 1 and 10 are North and Laptop.
print(sales[(sales["Region"] == "North") & (sales["Product"] == "Laptop")]) # Yep

# Build a pivot table with regions as rows, products as columns, and total revenue in the cells. Check your prediction against the North/Laptop cell.
print(sales.pivot_table(index="Region", columns="Product", values="Revenue", aggfunc="sum"))

# Add the totals (the All row and column) to that pivot. Which product earns the most overall? Write the answer in a comment, reading it off the All row.
print(sales.pivot_table(index="Region", columns="Product", values="Revenue", aggfunc="sum", margins=True))
# Laptop earns the most overall.

# Make a second pivot: average quantity per region (rows) and product (columns).
print(sales.pivot_table(index="Region", columns="Product", values="Quantity", aggfunc="mean"))

# Bonus: you can build the same table as question 2 with groupby.
print(sales.groupby(["Region", "Product"])["Revenue"].sum().unstack())
# pivot_table gives more flexibility.