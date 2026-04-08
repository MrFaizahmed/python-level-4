import mysql.connector

# Database connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="company"
)

cursor = conn.cursor()


# Employee Class
class EmployeeSystem:

    def add_employee(self):
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        dept = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        query = "INSERT INTO employees (name, age, department, salary) VALUES (%s, %s, %s, %s)"
        values = (name, age, dept, salary)

        cursor.execute(query, values)
        conn.commit()

        print("✅ Employee added!")

    def view_employees(self):
        cursor.execute("SELECT * FROM employees")
        rows = cursor.fetchall()

        print("\n🧑‍💼 Employee List:")
        for row in rows:
            print(row)

    def update_employee(self):
        emp_id = int(input("Enter Employee ID to update: "))
        salary = float(input("Enter new salary: "))

        query = "UPDATE employees SET salary=%s WHERE id=%s"
        cursor.execute(query, (salary, emp_id))
        conn.commit()

        print("✅ Employee updated!")

    def delete_employee(self):
        emp_id = int(input("Enter Employee ID to delete: "))

        query = "DELETE FROM employees WHERE id=%s"
        cursor.execute(query, (emp_id,))
        conn.commit()

        print("🗑 Employee deleted!")

    def search_employee(self):
        name = input("Enter name to search: ")

        query = "SELECT * FROM employees WHERE name LIKE %s"
        cursor.execute(query, ("%" + name + "%",))
        rows = cursor.fetchall()

        for row in rows:
            print(row)


# Main Menu
def main():
    system = EmployeeSystem()

    while True:
        print("\n===== EMPLOYEE RECORD SYSTEM =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee Salary")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            system.add_employee()
        elif choice == '2':
            system.view_employees()
        elif choice == '3':
            system.update_employee()
        elif choice == '4':
            system.delete_employee()
        elif choice == '5':
            system.search_employee()
        elif choice == '6':
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice!")

# Run program
main()