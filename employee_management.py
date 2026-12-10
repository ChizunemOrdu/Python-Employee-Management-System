Employees_info = {
    1: {
        "Name":"Alice Johnson",
        "Age":28,
        "Department":"HR",
        "Salary":55000
    },
    2: {
        "Name":"Brian Smith",
        "Age":35,
        "Department":"IT",
        "Salary":75000 
    },
    3: {
        "Name":"Catherine Lee",
        "Age":42,
        "Department":"Finance",
        "Salary":82000 
    },
    4: {
        "Name":"David Brown",
        "Age":30,
        "Department":"IT",
        "Salary":68000
    },
    5: {
        "Name":"Ella Williams",
        "Age":26,
        "Department":"Marketing",
        "Salary":50000
    },
    6: {
        "Name":"Frank Green",
        "Age":33,
        "Department":"Finance",
        "Salary":64000
    },
    7: {
        "Name":"Grace Miller",
        "Age":29,
        "Department":"HR",
        "Salary":58000
    },
    8: {
        "Name":"Henry Davis",
        "Age":38,
        "Department":"IT",
        "Salary":79000
    },
    9: {
        "Name":"Irene Wilson",
        "Age":31,
        "Department":"Sales",
        "Salary":60000
    },
    10: {
        "Name":"Jack Thompson",
        "Age":45,
        "Department":"Management",
        "Salary":90000
    }
}
def Employees_department(Data):
    if Data:
        for x,y in Data.items():
            print(f"\nName : {y["Name"]}")
            print(f"Department : {y["Department"]}\n")
    else:
        print("no employee in record ")

def Employee_sum(New):
    if New:
        Name= (input("Enter a name: "))
        while True:
            try:
                Age= int(input("Enter age: "))
                break
            except ValueError:
                print("Please only Integers allowed")
        Department= (input("Enter Department: "))
        while True:
            try:
                Salary = int(input("Enter Salary: "))
                break
            except ValueError:
                print("Please only numbers allowed")
        New_Employee=max(Employees_info)+1
        Employees_info[New_Employee]={
            "Name": Name,
            "Age": Age,
            "Department": Department,
            "Salary": Salary
        }
        print("You have successfully added an Employee!")

def Salary_update(udt):
    while True:
        try:
            Update=int(input("Enter update amount: "))
            break
        except ValueError:
            print("Please only numbers allowed")
    while True:
        try:
            Employee_id=int(input("Enter Employee ID: "))
            break
        except ValueError:
            print("PLease input a valid ID")
    while True:
        try:
            current_salary = int(Employees_info[Employee_id]["Salary"])
            break
        except ValueError:
            print("Please only nunmbers allowed")
    New_Salary=current_salary+Update
    Employees_info.update()
    print(f"New Salary is {New_Salary}")

def Employee_record(delete):
    while True:
        try:
            delete=int(input("Enter Employee ID: "))
            break
        except ValueError:
            print("Please input a valid ID")
    if delete in Employees_info:
        del Employees_info[delete]
        Employees_info.update()
        print(f"Employee {delete} has been deleted")
    else:
        print("Employee not found")

def Total_employee(display):
    total_number=len(Employees_info)
    print(f"The total number of employees {total_number}")

def Highest_salary(salary):
    highest_salary=0
    highest_name=""
    for x, y in Employees_info.items():
        salary= int(y["Salary"])
        if salary>highest_salary:
            highest_salary=salary
            highest_name=y["Name"]
        print(f"Employee with the highest salary is {highest_name}\n Employee salary is {highest_salary}")
        break

def Average_salary(employee):
    Total_salary=0
    Employees_number=0
    for x, y in Employees_info.items():
        Total_salary += y["Salary"]
        Employees_number+=1
        Average_Salary=Total_salary/Employees_number
    print(f"The Average is {Average_Salary}")

def Employee_name(department):
    while True:
        try:
            dep=str(input("Enter a department: "))
            break
        except ValueError:
            print("Please enter an existing department")
    for x,y in Employees_info.items():
        if dep == y["Department"]:
            print(f"Name:{y["Name"]}\n Department:{y["Department"]}")

def Employee_rec(record):
    while True:
        try:
            record=int(input("Enter Employee ID: "))
            break
        except ValueError:
            print("Please enter a valid Employee ID")
    if record in Employees_info:
            print(f"Name :{Employees_info[record]["Name"]}\nAge : {Employees_info[record]["Age"]}\nDepartment : {Employees_info[record]["Department"]}\nSalary : {Employees_info[record]["Salary"]} ")
    else:
        print("Employees ID not found")

def Employee_info(information):
    while True:
        try: 
            dep=str(input("Enter a department: "))
            break
        except ValueError:
            print("Please enter an existing department")
    for x,y in Employees_info.items():
        if dep == y["Department"]:
            print(f"Name:{y["Name"]}\n Department:{y["Department"]}")

def Employee_bonus(percentage):
    while True:
        try:
            person=int(input("Enter Employee's ID you wish to add a bonus: "))
            if person in Employees_info:
                sal=Employees_info[person]["Salary"]
                while True:
                    try:
                        bonus_percentage=float(input("Enter Bonus amount: "))
                        break
                    except ValueError:
                        print("Please only numbers allowed")
                added_bonus= (bonus_percentage/100)*sal
                Employees_info[person]["Salary"]= sal+added_bonus
                print("\nBonus added successfully!")
            print("Updated Salary for", Employees_info[person]["Name"], ":", Employees_info[person]["Salary"])
            break
        except ValueError:
            print("Invalid input\nTry again")

def Employee_order(Ascend_or_descend):
    while True:
        choose=input("Choose Ascending or Descending: ")
        my_Enter=[]
        if choose=="Ascending":
            for x,y in Employees_info.items():
                for A in y:
                    if A=="Salary":
                        my_Enter.append(y["Salary"])
            my_Enter.sort()
            print(my_Enter)
            break
        elif choose=="Descending":
            for x,y in Employees_info.items():
                for A in y:
                    if A=="Salary":
                        my_Enter.append(y["Salary"])
            my_Enter.sort() 
            my_Enter.reverse()
            print(my_Enter)
            break
        else:
            print("Invalid input try again\nTry again")

def main():
    while True:
        print("----------EMPLOYEE DATA----------")
        print("----------WELCOME----------\n" \
        "WHAT WOULD YOU LIKE TO DO\n"
        "1. Display Name and Department of all Employees\n" \
        "2. Add a New Employee\n" \
        "3. Update Employee Salary\n" \
        "4. Delete Employee from the record\n" \
        "5. Display the total number of Employees\n" \
        "6. Display the employee with the highest salary\n" \
        "7. Display the Avarage Salary of all the Employees\n" \
        "8. Names of Employees that works in a particular department\n" \
        "9. View a specific Employee full record\n" \
        "10. Group all Employees by department and print all names under each\n" \
        "11. Add bonus for any employee by percentage\n" \
        "12. Display Salary in Ascending or Descending order\n" \
        "13. Exit")
        Choose=input("--------- ")
        if Choose=="1":
            Employees_department(Employees_info)
        elif Choose=="2":
            Employee_sum(Employees_info)
        elif Choose=="3":
            Salary_update(Employees_info)
        elif Choose=="4":
            Employee_record(Employees_info)
        elif Choose=="5":
            Total_employee(Employees_info)
        elif Choose=="6":
            Highest_salary(Employees_info)
        elif Choose=="7":
            Average_salary(Employees_info)
        elif Choose=="8":
            Employee_name(Employees_info)
        elif Choose=="9":
            Employee_rec(Employees_info)
        elif Choose=="10":
            Employee_info(Employees_info)
        elif Choose=="11":
            Employee_bonus(Employees_info)
        elif Choose=="12":
            Employee_order(Employees_info)
        elif Choose=="13":
            print("Thanks for your time")
            break
        else:
            print("invalid choice! Please enter a number between 1 and 13\n")

        while True:
            Retake = input("Would you like to perform another task? (Yes or No): ").strip().capitalize()

            if Retake == "Yes":
                break  
            elif Retake == "No":
                print("Thanks for your time")
                exit()
            else: 
                print("Invalid input — please type 'Yes' or 'No'.")
            
main()

