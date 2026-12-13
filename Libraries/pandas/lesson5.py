# Merging table

import pandas as pd

customers = pd.DataFrame({
    "customer_id": [1, 2, 3, 4],
    "name":        ["Aman", "Riya", "Karan", "Sneha"],
    "city":        ["Kanpur", "Lucknow", "Delhi", "Lucknow"],
})

orders = pd.DataFrame({
    "order_id":    [101, 102, 103, 104, 105],
    "customer_id": [1, 2, 2, 5, 1],
    "amount":      [500, 1200, 300, 800, 450],
})

# Getting data both tables based on customer_id from orders
result = orders.merge(customers, on="customer_id")
print(result)
# Getting data both tables based on customer_id from orders
result = customers.merge(orders, on="customer_id")
print(result)

# Using joins with how=
# Values not available with be shown as NaN
result = orders.merge(customers, how="left", on="customer_id")
print(result)
result = orders.merge(customers, how="right", on="customer_id")
print(result)
result = orders.merge(customers, how="inner", on="customer_id")
print(result)
result = orders.merge(customers, how="outer", on="customer_id")
print(result)

# We can use left_on and right_on when the tables uses different keys.
customers = pd.DataFrame({
    "cust_id": [1, 2, 3, 4],
    "name":        ["Aman", "Riya", "Karan", "Sneha"],
    "city":        ["Kanpur", "Lucknow", "Delhi", "Lucknow"],
})

orders = pd.DataFrame({
    "order_id":    [101, 102, 103, 104, 105],
    "customer_id": [1, 2, 2, 5, 1],
    "amount":      [500, 1200, 300, 800, 450],
})

# Left table here is customers and Right table is orders.
result = customers.merge(orders, left_on="cust_id", right_on="customer_id")
print(result)

# Normal operations can be performed after merging as in the previous lessons.
result = customers.merge(orders, left_on="cust_id", right_on="customer_id")
print(result.groupby("name")["amount"].sum())