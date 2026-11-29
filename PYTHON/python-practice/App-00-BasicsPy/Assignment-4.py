## ONLINE EXAM LOGIN VERIFICATION
 
if int(input("Enter your register number :: ")) != 1221:
   print("Registraion failed!")
elif input("Enter subject:: ") != 'PYTHON': 
   print("Subject not avaiable")
elif int(input("Enter password:: ")) !=8888:      
   print("Wrong password")
else:
   print("Login Successfull! Start your exam")  