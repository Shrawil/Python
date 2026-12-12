import numpy as np

employees = np.array([
    [25000, 2],
    [35000, 3],
    [45000, 5],
    [20000, 1],
    [60000, 7]
])

# 1. Calculate the average salary.
print(np.average(employees[:,0]))
# 2. Find the employee with the highest salary.
print(np.argmax(employees[:,0]))
# 3. Find employees with more than 3 years of experience.
print(employees[employees[:,1]>3])
# 4. Calculate the average salary of employees with more than 3 years of experience.
print(np.average((employees[employees[:,1]>3])[:,0]))
# 5. Give every employee a 10% salary increment.
employees[:,0] = employees[:,0] * 1.10
print(employees) 