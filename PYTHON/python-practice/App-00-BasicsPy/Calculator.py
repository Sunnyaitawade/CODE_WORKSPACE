#Below program used to calculator

def addition(num1, *nums):
    total = num1

    for num in nums:
        total = total + num

    return total


def substraction(num1,*nums):
    subtotal = num1
    for num in nums:
        subtotal = subtotal - num

    return subtotal

def multiplication(num1,*nums):
    total_multiplied = num1
    for num in nums:
        total_multiplied = total_multiplied * num

    return total_multiplied

def division(num1,*nums):
    total_divided = num1
    for num in nums:
        total_divided = total_divided / num

    return total_divided