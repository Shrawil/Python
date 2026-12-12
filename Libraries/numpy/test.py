import numpy as np

# Create a dataset of student marks
marks = np.array([
    [75, 80, 65],
    [90, 85, 95],
    [60, 70, 55],
    [88, 92, 84],
    [45, 50, 40]
])

# Your tasks:
# 1. Print the shape of the dataset.
print(np.shape(marks))
# 2. Calculate the average marks of each student.
print(np.average(marks, axis=1))
# 3. Calculate the average marks of each subject.
print(np.average(marks, axis=0))
# 4. Find the student with the highest overall average.
print(np.max(np.average(marks, axis=1)))
# 5. Find all marks greater than 80.
print(marks[marks>80])
# 6. Normalize the marks using:
mx = np.max(marks)
mn = np.min(marks)
print((marks-mn)/(mx-mn))
#    (marks - minimum) / (maximum - minimum)