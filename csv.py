import csv
def calculate_total_salary(basic_pay):
    hra = 0.10 * basic_pay
    da = 0.20 * basic_pay
    return basic_pay + hra + da
filename = input("Enter the CSV filename : ")
with open(filename, 'r') as file:
    csv_reader = csv.reader(file)
    row = next(csv_reader)
    emp_id = row[0]
    name = row[1]
    basic_pay = float(row[2])
total_salary = calculate_total_salary(basic_pay)
print("\n--- Employee Salary Details ---")
print("Employee ID  :", emp_id)
print("Name         :", name)
print("Basic Pay    :", basic_pay)
print("Total Salary :", total_salary)
