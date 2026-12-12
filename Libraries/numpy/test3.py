import numpy as np

scores = np.array([
    [80, 70, 90],
    [60, 85, 75],
    [95, 90, 85],
    [50, 65, 70]
])

# 1. Find the average score of each student.
print(np.average(scores, axis=1))
# 2. Find the student with the lowest average.
print(np.argmin(np.average(scores, axis=1)))
# 3. Find the highest score in each subject.
print(np.max(scores, axis=1))
# 4. Add 5 bonus marks to every score.
print(scores + 5)