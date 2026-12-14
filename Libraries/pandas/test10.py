import pandas as pd
import matplotlib.pyplot as plt
sales = pd.DataFrame({
    "Order":[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Region":["North", "South", "North", "East", "South",
            "North", "East", "South", "East", "North"],
    "Product":["Laptop", "Phone", "Phone", "Laptop", "Laptop",
            "Tablet", "Phone", "Tablet", "Tablet", "Laptop"],
    "Quantity":[2, 5, 3, 1, 4, 6, 2, 3, 5, 1],
    "Price":[50000, 20000, 20000, 50000, 50000, 15000, 20000, 15000, 15000, 50000],
})

orders = pd.DataFrame({
    "order_id":  [1, 2, 3, 4, 5, 6],
    "date":      ["2026-01-15", "2026-01-28", "2026-02-03",
                  "2026-02-14", "2026-03-01", "2026-03-20"],
    "delivered": ["2026-01-18", "2026-02-02", "2026-02-06",
                  "2026-02-20", "2026-03-05", "2026-03-22"],
    "amount":    [500, 1200, 300, 800, 450, 900],
})
orders["date"] = pd.to_datetime(orders["date"])
orders["month"] = orders["date"].dt.month

# Add a column Revenue equal to Quantity * Price. Before moving on, check Order 1 by hand. It should be 100000.
sales["Revenue"] = sales["Quantity"] * sales["Price"]

# Predict first: before drawing, 
# write in a comment what a bar chart of revenue by region should look like. 
# Which region has the tallest bar, and which has the shortest? 
# (You've computed those totals before.)
# South tallest and East shortest
sales.groupby("Region")["Revenue"].sum().plot(kind="bar", title="Revenue by Region")

# Draw that bar chart with a title and axis labels, and check it against your prediction.
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.show()

# Draw a line chart of total order amount per month from orders.
orders.groupby("month")["amount"].sum().plot(kind="line", title="Order table chart")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.show()
# Add a title and axis labels.

# Draw a bar chart from your Region × Product revenue pivot table, with a title.
sales.pivot_table(index="Region", columns="Product", values="Revenue", aggfunc="sum").plot(kind="bar")
plt.savefig("RegionXRevenue.png")
plt.show()

# Save one of your charts as a .png with savefig, 
# and make sure the saved image isn't blank. (Open the file to check.)
# It's not blank.