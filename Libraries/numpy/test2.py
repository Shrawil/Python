import numpy as np

numbers = np.array([12, 25, 8, 40, 15, 32, 5])

# 1. Find the median.
print(np.median(numbers))
# 2. Find the standard deviation.
print(np.std(numbers))
# 3. Find all numbers greater than the mean.
print(numbers[numbers > np.mean(numbers)])
# 4. Find the index of the smallest number.
print(np.argmin(numbers))

