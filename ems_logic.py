import os
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000.0}
}
def get_valid_input(prompt, validation_type="text"):
    """Helper function to handle various input validations."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("Error: Field cannot be empty.")
            continue
        if validation_type == "text":
            return value
        elif validation_type == "age":
            if value.isdigit() and 18 <= int(value) <= 100:
                return int(value)
            print("Error: Please enter a realistic age between 18 and 100.")
        elif validation_type == "salary":
            try:
                val = float(value)
                if val >= 0: return val
                print("Error: Salary cannot be negative.")
            except ValueError:
                print("Error: Please enter a valid numerical salary.")
def add_employee():
    print("\n--- Add New Employee ---")
    while True:
        try:
            emp_id = int(input("Enter Employee ID: "))
            if emp_id in employees:
                print("Error: ID already exists.")
            else: break
        except ValueError:
            print("Error: ID must be a number.")
    name = get_valid_input("Enter Name: ", "text")
    age = get_valid_input("Enter Age (18-100): ", "age")
    dept = get_valid_input("Enter Department: ", "text")
    salary = get_valid_input("Enter Monthly Salary: ", "salary") 
    employees[emp_id] = {'name': name, 'age': age, 'department': dept, 'salary': salary}
    print(f"\nEmployee {name} added successfully!")
def view_employees():
    print("\n--- Employee Records ---")
    if not employees:
        print("No employees available.")
        return
    header = f"{'ID':<6} {'Name':<15} {'Age':<6} {'Department':<15} {'Salary':<12}"
    print(header)
    print("-" * len(header)) 
    for eid, info in employees.items():
        salary_fmt = f"${info['salary']:,.2f}"
        print(f"{eid:<6} {info['name']:<15} {info['age']:<6} {info['department']:<15} {salary_fmt:<12}")

def update_employee():
    eid = int(input("\nEnter Employee ID to update: "))
    if eid in employees:
        print("Leave blank to keep current value.")
        name = input(f"New Name [{employees[eid]['name']}]: ") or employees[eid]['name']
        dept = input(f"New Dept [{employees[eid]['department']}]: ") or employees[eid]['department']
        employees[eid]['name'] = name
        employees[eid]['department'] = dept
        print("Employee updated!")
    else:
        print("Employee not found.")
def delete_employee():
    eid = int(input("\nEnter Employee ID to delete: "))
    if eid in employees:
        del employees[eid]
        print("Employee record deleted.")
    else:
        print("ID not found.")
def show_statistics():
    if not employees:
        print("\nNo data to calculate statistics.")
        return
    total_emps = len(employees)
    total_salary = sum(emp['salary'] for emp in employees.values())
    avg_salary = total_salary / total_emps
    
    print("\n--- System Statistics ---")
    print(f"Total Employees: {total_emps}")
    print(f"Total Payroll:   ${total_salary:,.2f}")
    print(f"Average Salary:  ${avg_salary:,.2f}")
def main_menu():
    menu_options = {
        '1': add_employee,
        '2': view_employees,
        '3': update_employee,
        '4': delete_employee,
        '5': show_statistics,
        '6': exit
    }
    while True:
        print("\n--- EMS MENU ---")
        print("1. Add | 2. View | 3. Update | 4. Delete | 5. Stats | 6. Exit")
        choice = input("Select option: ")
        
        if choice == '6':
            print("Exiting system...")
            break
        elif choice in menu_options:
            menu_options[choice]()
        else:
            print("Invalid selection.")
if __name__ == "__main__":
    main_menu()
