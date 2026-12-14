# Stacking table with concat

# merge joins tables sideways, matching rows by a key. 
# concat does something simpler: it stacks tables on top of each other. 
# You'd use it when you have January's file, February's file, and so on, 
# all with the same columns, and you want one big table.

import pandas as pd

jan = pd.DataFrame({"product": ["Laptop", "Phone"], "units": [10, 25]})
feb = pd.DataFrame({"product": ["Laptop", "Phone", "Tablet"], "units": [12, 30, 8]})

print(pd.concat([jan, feb]))
''' OUTPUT
0  Laptop     10
1   Phone     25
0  Laptop     12
1   Phone     30
2  Tablet      8
'''
# You pass a list of DataFrames. 
# Look at the index: it's 0, 1, 0, 1, 2, 
# because each table brought its own index along. 
# Duplicate labels cause confusing bugs later (loc[0] returns two rows!), 
# so you almost always want:

print(pd.concat([jan, feb], ignore_index=True))   # fresh 0..4 index
''' OUTPUT
  product  units
0  Laptop     10
1   Phone     25
2  Laptop     12
3   Phone     30
4  Tablet      8
'''

# After stacking, you can't tell which month a row belongs to. 
# Add a column before you concat:

jan["month"] = "Jan"
feb["month"] = "Feb"
all_sales = pd.concat([jan, feb], ignore_index=True)
print(all_sales)

# Now a groupby("month") works, which is the combination you'll use constantly in real projects.