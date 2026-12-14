# Basic charts
# Numbers in tables are good, but a chart often shows a pattern in two seconds.
# Pandas has plotting built in, using Matplotlib underneath.

import pandas as pd
import matplotlib.pyplot as plt

monthly = pd.Series([1700, 1100, 1350], index=["Jan", "Feb", "Mar"])

monthly.plot(kind="bar")
plt.show()

# Compare categories (revenue per region)	"bar"
# Show change over time (sales per month)	"line"
# See how values are spread out (distribution of marks)	"hist"

# Making it readable
monthly.plot(kind="bar", title="Revenue per month")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.show()

# Charts from a groupby
sales.groupby("Region")["Revenue"].sum().plot(kind="bar", title="Revenue by region")
plt.show()

# For a DataFrame, such as a pivot table, each column becomes a group of bars. 
# Add stacked=True for stacked bars:
sales.pivot_table(
    index="Region", 
    columns="Product",
    values="Revenue", 
    aggfunc="sum"
).plot(kind="bar")
plt.show()

# Saving a chart to a file
plt.savefig("revenue.png")