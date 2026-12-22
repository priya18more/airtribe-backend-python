from functools import reduce

employees = [
	{'name': 'Anu', 'salary': 30000, 'experience': 2},
	{'name': 'Ravi', 'salary': 50000, 'experience': 5},
	{'name': 'Meera', 'salary': 40000, 'experience': 3},
	{'name': 'John', 'salary': 25000, 'experience': 1}
]

# give 10% salary increase, return revised salaries
increased_salaries = list(map(lambda x: x['salary'] * 1.1, employees))
print(f"Increased salaries: {increased_salaries}\n")


# list employee records of at least 3 years of experience
emp_with_3_years = list(filter(lambda x: x['experience'] >= 3, employees))
print(f"Employees with 3 years of experience: {emp_with_3_years}\n")

# sort employees by salary lowest to highest
sort_with_salary = sorted(employees, key=lambda x: x['salary'])
print(f"Employees sorted by salary: {sort_with_salary}\n")

# total monthly salary before increament
total_salaries = reduce(lambda total, x: total + x['salary'], employees, 0)
print(f"Total monthly salary before increment: {total_salaries}\n")

# employees earning at least 40000 and return only names
emp_with_salary_40k = list(map(lambda x: x['name'], filter(lambda x: x['salary'] >= 40000, employees)))
print(f"Employees earning at least 40000: {emp_with_salary_40k}\n")
