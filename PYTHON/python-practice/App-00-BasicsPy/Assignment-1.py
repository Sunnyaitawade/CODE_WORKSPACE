from datetime import date, timedelta

name = input("Enter your name:: ")
salary = float(input("Enter your basic salary:: "))
bonus_amt = float(input("Enter your bonus amount:: "))
tax_prctg  = float(input("Enter your tax percentage:: "))

gross_salary = salary+bonus_amt

tax_amt = (gross_salary * tax_prctg) /100

net_sal = gross_salary - tax_amt

today_dt = date.today()

first_day_current_month = today_dt.replace(day=1)

last_day_of_last_month = first_day_current_month - timedelta(days=1)

last_month = last_day_of_last_month.month
last_month_year = last_day_of_last_month.year




print("#################################################################################")
print("#################################################################################")
print("                             SALARY  SLIP                                        ")
print("Name::",name,"                                         Date::",date.today())                     
print("Employee ID:: 12345")
print(f"Month-Year:: {last_month}-{last_month_year}")
print("---------------------------------------------------------------------------------")
print("Basic Salary                                                              ",salary)
print("Bonus Amount                                                              ",bonus_amt)
print("Gross Salary                                                              ",gross_salary)
print("Tax Amount                                                                ",tax_amt)
print("---------------------------------------------------------------------------------")
print("SALARY                                                                    ",net_sal)
print("#################################################################################")
print("#################################################################################")
