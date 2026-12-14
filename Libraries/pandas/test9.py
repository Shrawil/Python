import pandas as pd

orders = pd.DataFrame({
    "order_id":  [1, 2, 3, 4, 5, 6],
    "date":      ["2026-01-15", "2026-01-28", "2026-02-03",
                  "2026-02-14", "2026-03-01", "2026-03-20"],
    "delivered": ["2026-01-18", "2026-02-02", "2026-02-06",
                  "2026-02-20", "2026-03-05", "2026-03-22"],
    "amount":    [500, 1200, 300, 800, 450, 900],
})

# Print the dtypes of date and delivered. 
print(orders[["date", "delivered"]].dtypes)
# Convert both columns to datetimes, and print the dtypes again to confirm.
orders["date"] = pd.to_datetime(orders["date"])
orders["delivered"] = pd.to_datetime(orders["delivered"])
print(orders[["date", "delivered"]].dtypes)

# Add month (a number) and weekday (a name like "Thursday") columns, based on date.
orders["month"] = orders["date"].dt.month
orders["weekday"] = orders["date"].dt.day_name()
print(orders)

# Predict first: order 1 was placed on Jan 15 and delivered on Jan 18, 
# so how many days did it take? Write it in a comment.
# Then add a delivery_days column as plain integers, and check that order 1 matches.
# 3 days
orders["delivery_days"] = (orders["delivered"] - orders["date"]).dt.days
print(orders)

# Print only the orders placed in February.
print(orders[orders["month"] == 2])

# Print the total amount per month, in chronological order.
print(orders.groupby("month")["amount"].sum())

# Which order took the longest to deliver? Print its full row
print(orders[orders["delivery_days"] == orders["delivery_days"].max()])

# Bonus: what does pd.to_datetime("hello", errors="coerce") give you, and why is that more useful than a crash? Answer in a comment.
# It returns NaT and this is useful because it prevents the program to terminate while running.