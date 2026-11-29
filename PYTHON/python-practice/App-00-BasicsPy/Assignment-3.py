# MULITVERIFICATION SYSTEM
visitor_security_code = int(input("Enter your security code:: "))
if visitor_security_code != 5566:
    print("Invalid security code!") 
elif input("Enter your department:: ") != "Finance":
   print("Access deneied:: Department not allowed") 
elif int(input("Enter your security level:: "))<5: 
   print("Insufficient access level.")
else:
   print("Access granted:: Welcome to the meeting room!")   