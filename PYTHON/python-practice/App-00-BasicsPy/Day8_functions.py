# ** A function is a block of reusable code.
# ** Function is used to perform a specific task.
# ** Instead of writing the same code again and again, we can write code once
# inside a function and use it multiple times.
## Why Functions?
# Functions are used for:
# 1) Code Re-usability
# 2) improve code readability
# 3) Reduce Duplicate code
# 4) Easy Maintenance
# ## Function Syntax
# def function_name ( ):
# // stmts

def print_hello():
    print("Hello i am hello function in py")

print_hello()

## Function with Parameters
# ** Parameters are variables declared inside function brackets.
# ** They are used to receive input values into a function.

def fun_with_param(a,b):
    print(f"a value is :: {a} and b value is {b}")

fun_with_param(5,7)

## return Keyword
# ** return is used to return value from function.
# ** After the return statement, function execution will stop.
# ** If we write any line of code after the return statement, python will skip those lines.

def fun_return_values(a,b):
    print(f"value for a is {a} and b value is {b}")
    return a+b

print("Addiotion is ::",fun_return_values(5,9))

## Types of Arguments
# ** Python supports different types of function arguments:
# 1) Positional Arguments
# 2) Keyword Arguments
# 3) Default Arguments
# 4) Variable length Arguments (*args)
# 5) Keyword Variable length Arguments (**args)

## Positional Arguments
# => In positional arguments, values are assigned based on position.
def student(name,course):
    print(f"name :: {name}")
    print(f"course ::{course}")
student("Sunny", "Python")
# Important: Order is important in positional arguments.


## Keyword Arguments
# => In keyword arguments, values are passed using parameter names.
def employee (name,dept):
    print(f"name of employee :: {name} and department :: {dept}")
employee(dept="JAVA", name="John")
# Important: Order is not important in keyword arguments.

## Default Arguments
# ** Default arguments are used to provide default values to parameters.
# ** If the value is not passed, the default value will be used.
def calculate_bonus (empsal,bonus =10000):
     return empsal+bonus
print(f"Bonus :: {calculate_bonus(500)}")
print(f"Bonus :: {calculate_bonus(1000,8500)}")


## Variable Length Arguments
# ** Variable length arguments are used when we do not know how many values will be passed.
# add(a,b)
# add(a,b,c)
# add(a,b)
# add(a,b,c,d)
def print_nums(*nums):
    j = 0

    for i in nums:
        print(f"Value of nums[{j}] :: {i}")
        j = j + 1


print_nums(1, 2, 3, 4, 5, 6, 7)

print("---------------------- **KARGS ----------------------------")
## **Kargs
def print_student(**kargs):

    for k, v in kargs.items():
        print(k, ":", v)

print_student(name="Aman", age=21, 
course="Python")
print("------------------------------------------------------------")