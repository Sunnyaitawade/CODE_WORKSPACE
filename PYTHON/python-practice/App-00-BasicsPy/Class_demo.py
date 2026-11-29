import Day10_Classes as std
import Employee as emp
import Car as c
import BankAccount as icici
print("---------------------------------------------------------------")
print("--------------------- Assignment 1: Student Management --------")
print("---------------------------------------------------------------")
# Assignment 1: Student Management
#
# Create a class named Student.
#
# Requirements:
# 1. Create a class called Student.
# 2. Create attributes:
#    - student_name
#    - roll_number
#    - age
#    - course
# 3. Create three student objects.
# 4. Display all student details.



student_1 =   std.Student("Student 1",    1,5,"BCA")
student_2 =   std.Student("Student 2",    2,8,"MCA")
student_3 =   std.Student("Student 3",    3,9,"IT")

student_1.display()
student_2.display()
student_3.display()

print("---------------------------------------------------------------")
print("--------------------- Assignment 2: Employee Management --------")
print("---------------------------------------------------------------")
#
# Assignment 2: Employee Management
#
# Create an Employee class.
#
# Requirements:
# 1. Employee ID
# 2. Employee Name
# 3. Department
# 4. Salary
# 5. Create five employee objects.
# 6. Display employee details.

# $(self, empId, name, dept,sal)
emp1 = emp.Employee(101,"Amit", "HR",250000 )
emp2 = emp.Employee(102,"Sunny", "IT",450000 )
emp3 = emp.Employee(103,"Vaishnavi", "Finance",150000 )
emp4 = emp.Employee(104,"Shruti", "HR",250000 )
emp5 = emp.Employee(105,"Vishal", "SUPPORT",450000 )

#Create array for above all employee
emp_list = [emp1,emp2,emp3,emp4,emp5]

emp.display2(*emp_list)

print("---------------------------------------------------------------")
print("--------------------- Assignment 3: Car Management ------------")
print("---------------------------------------------------------------")
# Assignment 3: Car Management
#
# Create a Car class with:
# - brand
# - model
# - color
# - price
# Create three objects and display their details.

nexon = c.Car("TATA","NEXON","RED",2750000)
altroz = c.Car("TATA","ALTROZ","GREY",1750000)
alto100 = c.Car("MARUTI","ALTO100","WHITE",4750000)

car_list = [nexon,altroz,alto100]
c.displayAll(*car_list)


print("---------------------------------------------------------------")
print("--------------------- Assignment 4: Bank Account  ------------")
print("---------------------------------------------------------------")
# Assignment 4: Bank Account
#
# Create a class called BankAccount.
#
# Requirements:
# 1. Create a constructor.
# 2. Accept account number, account holder name and initial balance.
# 3. Create a method to deposit money.
# 4. Create a method to withdraw money.
# 5. Create a method to display balance.

print("------------------------------------------------")
print("          Welcome to ICICI Bank")
print("------------------------------------------------")

myacc = None

while True:
    print("------------------------------------------------")
    print("------------------------------------------------")
    print("Choose below options to our bank services:: ")
    print("              1:: Create Account")
    print("              2:: Deposit Money")
    print("              3:: Withdraw Money")
    print("              4:: Check Balance")
    print("              5:: Exit")
    value = int(input("Enter your choice: "))
    match value:
        case 1:
            accNo = int(input("Enter account number: "))
            balance = float(input("Enter balance: "))
            accName = str(input("Enter account name: "))
            myacc = icici.BankAccount(accNo,balance,accName)
            print("Account created successfully!")
            print(" THANK YOU VISIT AGAIN")
        case 2:
            if myacc is None:
                print("Please create an account first!")
            else:
                amount = float(input("Enter deposit amount: "))
                myacc.deposite_money(amount)
                print(" THANK YOU VISIT AGAIN")
        case 3:
            if myacc is None:
                print("Please create an account first!")
            else:
                amount = float(input("Enter deposit amount: "))
                myacc.withdraw_money(amount)
                print(" THANK YOU VISIT AGAIN")
        case 4:
            if myacc is None:
                print("Please create an account first!")
            else:
                 myacc.display_balance()
            print(" THANK YOU VISIT AGAIN")
        case 5:
            print("Thank you for banking with ICICI!")
            break
        case _:
            print("Invalid choice! Please try again.")