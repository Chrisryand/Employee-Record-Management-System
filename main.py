
employees = {}

def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))

    employees[emp_id] = [name, department, salary]
    print("Employee Added Successfully")


def search_employee():
    emp_id = input("Enter Employee ID to Search: ")

    if emp_id in employees:
        print("Employee ID:", emp_id)
        print("Employee Details:", employees[emp_id])
    else:
        print("Employee Not Found")


def update_salary():
    emp_id = input("Enter Employee ID: ")

    if emp_id in employees:
        salary = float(input("Enter New Salary: "))
        employees[emp_id][2] = salary
        print("Salary Updated Successfully")
    else:
        print("Employee Not Found")


def display_employees():
    if not employees:
        print("No Employee Records Found")
    else:
        for emp_id, details in employees.items():
            print("\nEmployee ID:", emp_id)
            print("Name:", details[0])
            print("Department:", details[1])
            print("Salary:", details[2])


while True:
    print("\nEMPLOYEE RECORD MANAGEMENT SYSTEM")
    print("1. Add Employee")
    print("2. Search Employee")
    print("3. Update Salary")
    print("4. Display Employees")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        search_employee()
    elif choice == "3":
        update_salary()
    elif choice == "4":
        display_employees()
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid Choice")
