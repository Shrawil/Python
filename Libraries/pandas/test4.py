import pandas as pd

sales = pd.DataFrame({
    "Order":[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Region":["North", "South", "North", "East", "South",
            "North", "East", "South", "East", "North"],
    "Product":["Laptop", "Phone", "Phone", "Laptop", "Laptop",
            "Tablet", "Phone", "Tablet", "Tablet", "Laptop"],
    "Quantity":[2, 5, 3, 1, 4, 6, 2, 3, 5, 1],
    "Price":[50000, 20000, 20000, 50000, 50000, 15000, 20000, 15000, 15000, 50000],
})

# Add a column Revenue equal to Quantity * Price. Before moving on, check Order 1 by hand. It should be 100000.
sales["Revenue"] = sales["Quantity"] * sales["Price"]
print(sales.loc[0])

# Print the total revenue of all orders.
sales["Revenue"] = sales["Quantity"] * sales["Price"]
print(sales["Revenue"].sum())

# Print the number of orders per region using value_counts.
print(sales.groupby("Region").value_counts())

# Print the total revenue per region using groupby.
print(sales.groupby("Region")["Revenue"].sum())

# Print the average quantity per product.
print(sales.groupby("Product")["Quantity"].mean())

# Using named aggregation, print one table with, for each Region: total revenue (total_revenue), number of orders (orders) and largest quantity (max_qty).
print(sales.groupby("Region").agg(
    total_revenue = ("Revenue", "sum"),
    orders = ("Order", "count"),
    max_qty = ("Quantity", "max"),
))

# Print the total quantity for each Region and Product combination.
print(sales.groupby(["Region", "Product"])["Quantity"].sum())

# Print the name of the region with the highest total revenue. (Hint: idxmax.)
print(sales["Region"].iloc[sales["Revenue"].idxmax()])

# Add a column Category using map with a dictionary: Laptop and Tablet map to "Computer", and Phone maps to "Mobile". Print the table.
sales["Category"] = sales["Product"].map({
    "Laptop":"Computer",
    "Tablet":"Computer",
    "Phone":"Mobile",
})

print(sales)