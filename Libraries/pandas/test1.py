import pandas as pd

salaries = pd.Series(
    [45000, 62000, 38000, 71000, 54000],
    index=["Aman", "Riya", "Karan", "Sneha", "Vivek"],
)

print("All salaries:\n", salaries)
print("Riya (loc):", salaries.loc["Riya"])
print("Karan (iloc):", salaries.iloc[2])

print("Earning > 50000:\n", salaries[salaries > 50000])

new_salaries = (salaries * 1.10).round(2)
print("After 10% raise:\n", new_salaries)

print("Highest paid:", salaries.idxmax())
print("Average salary:", salaries.mean())

bonus = pd.Series([2000, 3000, 1500], index=["Aman", "Riya", "Zoya"])
# Addition aligns on labels. Labels present in only one Series become NaN,
# and since NaN is a float, the whole result is upcast to float64.
print("Salary + bonus:\n", salaries + bonus)