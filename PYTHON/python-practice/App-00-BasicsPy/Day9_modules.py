import Calculator as calc

num_list =list(map(int, input("Enter numbers separated by spaces: ").split()))

print(f"Your addition is::{calc.addition(num_list[0],*num_list[1:])}")

print(f"Your substraction is :: {calc.substraction(num_list[0],*num_list[1:])}")

print(f"Your multiplication is :: {calc.multiplication(num_list[0],*num_list[1:])}")

print(f"Your division is :: {calc.division(num_list[0],*num_list[1:])}")
