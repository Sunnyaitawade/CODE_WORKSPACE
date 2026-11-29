import numpy as np


# *Numpy Assignment*
#
# import numpy as np
#
salaries = np.array([
    [25000, 30000, 28000],
    [40000, 45000, 42000],
    [35000, 38000, 36000],
    [50000, 55000, 52000],
    [20000, 22000, 21000]
])

print(salaries)
print("Note: Rows represent employees and columns represent January, February and March salaries.")
#
# Note: Rows represent employees and columns represent January, February and March salaries.
#
# *Operations to perform on the daa*
#
# 1) Display the number of dimensions, shape and total elements.
print(f"Display the number of dimensions :: {salaries.ndim} ,shape :: {salaries.shape} ,total elements :: {salaries.size}")
# 2) Display the salary of the second employee in February.
print(f" Display the salary of the second employee in February:: {salaries[1]}")
# 3) Calculate the total salary paid in all three months.
print(f"Calculate the total salary paid in all three months.:: {np.sum(salaries)}")
# 4) Calculate the average salary of each employee.
print(f"Calculate the average salary of each employee. :: {np.average(salaries)}")
# 5) Calculate the total salary paid in each month.
# np.sum(salaries, axis=0)	Sum column-wise
# np.sum(salaries, axis=1)	Sum row-wise
print(f"Calculate the total salary paid in each month. Jan:: {np.sum(salaries, axis=0)} ")
# 6) Find the employee with the highest average salary.
print(f"Find the employee with the highest average salary.:: {np.average(salaries, axis=1)}")
# 7) Increase every employee's salary by 10% using broadcasting.
print(f"Increase every employee's salary by 10% using broadcasting. :: {salaries * 1.10}")
# 8) Find all salaries greater than 40,000 using Boolean indexing.
salaries_greaterthan_40 = salaries
print(f"Find all salaries greater than 40,000 using Boolean indexing:: {salaries_greaterthan_40[salaries_greaterthan_40>40000]}")
# 9) Reshape the salary array into a 1D array.
#
# 10) Create a copy of the salary array, modify one value and demonstrate that the original array remains unchanged.