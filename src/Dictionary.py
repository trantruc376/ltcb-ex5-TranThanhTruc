'''Restructuring the company data: Suppose you have a dictionary that contains information about employees at a company.
 Each employee is identified by an ID number, and their information includes their name, department, and salary. You
 want to create a nested dictionary that groups employees by department so that you can easily see the names and
 salaries of all employees in each department.'''

# Write a Python program that when given a dictionary, employees, outputs a nested dictionary, dept_employees, which groups employees by department.

employees = {
    1001: {"name": "Alice",   "department": "Engineering", "salary": 75000},
    1002: {"name": "Bob",     "department": "Sales",       "salary": 50000},
    1003: {"name": "Charlie", "department": "Engineering", "salary": 80000},
    1004: {"name": "Dave",    "department": "Marketing",   "salary": 60000},
    1005: {"name": "Eve",     "department": "Sales",       "salary": 55000},
}

from pprint import pprint

dept_employees = {}

for emp_id, info in employees.items():
    dept = info["department"]
    dept_employees.setdefault(dept, {})[emp_id] = {
        "name": info["name"],
        "salary": info["salary"],
    }

pprint(dept_employees, sort_dicts=False)
