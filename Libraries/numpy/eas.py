# Calculate average employee salary.
# Find the highest and lowest salary.
# Calculate average performance score.
# Find the employee with the highest performance score.

import numpy as np

# [ID, Salary(Rs), Experience(Years), Score/100]
data = np.array([
    [101, 25000, 1, 65],
    [102, 35000, 3, 78],
    [103, 45000, 5, 92],
    [104, 20000, 1, 55],
    [105, 60000, 7, 95],
    [106, 40000, 4, 82],
    [107, 30000, 2, 70],
    [108, 55000, 6, 89]
], dtype=float)

class BasicEAS:    
    # Calculate average employee salary.
    def avg_salary(self):
        return np.average(data[:,1])

    # Find the highest and lowest salary.
    def max_salary(self):
        return data[np.argmax(data[:,1])]

    def min_salary(self):
        return data[np.argmin(data[:,1])]

    # Calculate average performance score.
    def average_performance(self):
        return np.average(data[:,3], axis=0)

    # Find the employee with the highest performance score.
    def highest_performance(self):
        return data[np.argmax(data[:,3])]

    def lowest_performance(self):
        return data[np.argmin(data[:,3])]

class FilterEAS:
    # Find employees earning more or less or equal or not equal to a given ammount by user.
    def salary_more_than(self, n):
        return data[data[:,1] > n]

    def salary_equals(self, n):
        return data[data[:,1] == n]

    def salary_less_than(self, n):
        return data[data[:,1] < n]

    def salary_not_equals(self, n):
        return data[data[:,1] != n]

    # Find employees with equal, not equal, more, less than n years of experience.
    def exp_more_than(self, n):
        return data[data[:,2] > n]

    def exp_less_than(self, n):
        return data[data[:,2] < n]

    def exp_equals(self, n):
        return data[data[:,2] == n]

    def exp_not_equals(self, n):
        return data[data[:,2] != n]

    # Find employees with performance scores above, below.
    def performance_more_than(self, n):
        return data[data[:,3] > n]
    
    def performance_less_than(self, n):
        return data[data[:,3] < n]
    
    def performance_equals(self, n):
        return data[data[:,3] == n]
    
    def performance_morea_than(self, n):
        return data[data[:,3] > n]
    
    # Find employees who have more than n years of experience AND performance above m.
    def exp_perf_more_than(self, n, m):
        return data[(data[:,2] > n) & (data[:,3] > m)]

class AdvancedEAS:
    # Give employees with performance above n a 10% salary increment.
    def salary_increment(self, n):
        #print("Not enough braincells to get this working...")
        data[data[:,3] > n, 1] *= 1.10

    # Calculate average salary for employees with more than n years of experience.
    def avg_salary_with_exp(self, n):
        return np.average(data[data[:,2]>n,1])

    # Normalize performance scores between 0 and 1.
    def normalize(self):
        return ((data[:,3]-np.min(data[:,3]))/(np.max(data[:,3]-np.min(data[:,3]))))

    # Sort employees by n col.
    def sort_by(self, n, rev=False):
        if rev: 
            return np.sort(data[:,n])[::-1]
        return np.argsort(data[:,n])
 
class Reporting:
    # Display total employees.
    def employees(self):
        return np.shape(data)[0]

    # Display average of n column.
    def avg(self, n):
        return np.average(data[:,n])

    # Display top-performing employee.
    def top_employee(self):
        return data[np.argmax(data[:,3])]

    # Display the number of employees eligible for a salary increment.
    def eligble_for_salary_increment(self, n):
        return data[np.argmax(data[:,3]>n)]

a = BasicEAS()
print("Basic Employee Analysis System")
print(a.avg_salary())
print(a.max_salary())
print(a.min_salary())
print(a.average_performance())
print(a.highest_performance())
print(a.lowest_performance())

b = FilterEAS()
print("Filtering Employee Analysis System")
print(b.salary_more_than(45000))
print(b.exp_more_than(3))
print(b.performance_more_than(85))
print(b.exp_perf_more_than(3, 80))

c = AdvancedEAS()
print("Advanced Employee Analysis System")
print(data)
c.salary_increment(85)
print(data)
print(c.avg_salary_with_exp(3))
print(c.normalize())
print(c.sort_by(1))
print(c.sort_by(1, rev=True))

d = Reporting()
print(d.employees())
print(d.avg(1))
print(d.top_employee())
print(d.eligble_for_salary_increment(80))