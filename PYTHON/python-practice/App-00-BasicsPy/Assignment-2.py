##Below program is abouyt discount calculator ###
from datetime import date, timedelta
item_name= input("Enter your product name::")
item_price = float(input("Enter product price::"))
discount_prcg = float(input(f"Enter discount on {item_name}: "))

discount_amt = item_price*discount_prcg/100

final_price = item_price -discount_amt

today_dt = date.today()

print("---------------------------------------------")
print("                SMART                        ")
print("---------------------------------------------")
print("                   BILL                      ")
print(f"                             Date:{today_dt}")
print("")
print(f"Product Name :                     {item_name}")
print(f"Original Price  :              Rs. {item_price:.2f}")
print(f"Discount (%)    :                  {discount_prcg}%")
print(f"Discount Amount :              Rs. {discount_amt:.2f}")
print("---------------------------------------------")
print("---------------------------------------------")
print(f"Final Price     :              Rs. {final_price:.2f}")
print("---------------------------------------------")
print("                THANK YOU                    ")
print("                visit again                  ")
print("---------------------------------------------")