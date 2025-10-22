### report.py
import csv
import os

class Report:
    """
    Generates reports for employees and shifts.
    """

    def __init__(self, shift_manager):
        self.shift_manager = shift_manager

    def shift_summary(self):
        """
        Print summary of all shifts and their assigned employees.
        """
        print("\n--- Shift Summary ---")
        if not self.shift_manager.shifts:
            print("No shifts created yet.")
            return

        for shift in self.shift_manager.shifts.values():
            employee_names = [emp.name for emp in shift.employees]
            print(f"Shift: {shift.shift_name} | Capacity: {shift.capacity} | Employees: {employee_names}")

    def employee_schedule(self, emp_id):
        """
        Print schedule of a specific employee.
        """
        try:
            assigned_shifts = self.shift_manager.get_employee_schedule(emp_id)
            if assigned_shifts:
                print(f"\nEmployee {emp_id} is assigned to shifts: {assigned_shifts}")
            else:
                print(f"\nEmployee {emp_id} is not assigned to any shifts.")
        except Exception as e:
            print(f"Error: {e}")
    
    def save_shift_summary_to_csv(self, filename='shift_summary.csv'):
        """
        Save all shift data into a CSV file, including assigned start and end times.
        """
        if not self.shift_manager.shifts:
            print("⚠️ No shift data to save.")
            return

    # Open CSV file
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Shift Name', 'Capacity', 'Assigned Employees', 'Start Time', 'End Time'])

            # Loop through shifts
            for shift in self.shift_manager.shifts.values():
                employee_names = ", ".join(emp.name for emp in shift.employees)
                writer.writerow([shift.shift_name, shift.capacity, employee_names, shift.start_time, shift.end_time])

        print(f"✅ Shift Summary saved to {os.path.abspath(filename)}")

        
        
    def save_employee_suchedule_to_csv(self, filename = "employee_suchedule.csv"):
        """
        save employee shift schedule into a csv file
        """          

        if not self.shift_manager.employees:
            print("⚠️ No employee data to save.")
            return

        with open(filename, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Employee ID", "Employee Name", "Assigned Shifts"])

            for emp_id, emp in self.shift_manager.employees.items():
                assigned_shifts = self.shift_manager.get_employee_schedule(emp_id)
                shift_names = ", ".join(assigned_shifts) if assigned_shifts else "None"
                writer.writerow([emp.emp_id, emp.name, shift_names])

        print(f"✅ Employee schedule saved to {os.path.abspath(filename)}")    

### main.py

from employee import Employee
from shift_manager import ShiftManager
from report import Report
from exception import DoubleBookingError, ShiftCapacityError, EmployeeNotFound

def main():
    manager = ShiftManager()
    report = Report(manager)

    while True:
        print("\n--- Employee & Shift Management Menu ---")
        print("1. Add Employee")
        print("2. Create Shift")
        print("3. Assign Employee to Shift")
        print("4. View Employee Schedule")
        print("5. View Shift Summary")
        print("6. Save Shift Report to CSV")
        print("7. Save Employee Report to CSV")
        print("8. Exit")


        choice = input("Enter choice: ")

        if choice == "1":
            emp_id = input("Enter Employee ID: ")
            name = input("Enter Employee Name: ")
            role = input("Enter Employee Role: ")
            manager.add_employee(Employee(emp_id, name, role))
            print(f"Added {name}")

        elif choice == "2":
            shift_name = input("Enter Shift Name: ")
            try:
                capacity = int(input("Enter Shift Capacity: "))
            except ValueError:
                print("Capacity must be an integer.")
                continue
            start_time = input("Enter Shift Start Time (e.g., 09:00): ")
            end_time = input("Enter Shift End Time (e.g., 17:00): ")
            manager.create_shift(shift_name, capacity, start_time, end_time)
            print(f"Created Shift: {shift_name} with capacity {capacity} from {start_time} to {end_time}")

        elif choice == "3":
            emp_id = input("Enter Employee ID: ")
            shift_name = input("Enter Shift Name: ")
            try:
                manager.assign_employee_to_shift(emp_id, shift_name)
                print(f"Assigned Employee {emp_id} to Shift {shift_name}")
            except (DoubleBookingError, ShiftCapacityError, EmployeeNotFound) as e:
                print(f"Error: {e}")

        elif choice == "4":
            emp_id = input("Enter Employee ID: ")
            report.employee_schedule(emp_id)

        elif choice == "5":
            report.shift_summary()

        
        elif choice == "6":
            report.save_shift_summary_to_csv()

        elif choice == "7":
            report.save_employee_suchedule_to_csv()

        elif choice == "8":
            print("Exiting Employee & Shift Management...")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

