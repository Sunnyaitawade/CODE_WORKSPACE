# For loop 
# SYNATX::
# for variable in sequence:
#     statement1
#     statement2
#     statement3

# for – starts the loop.
# variable – stores the current value.
# in – takes values from a sequence.
# sequence – list, tuple, string, range, etc.
# : – starts the loop block.
# Indentation – defines statements inside the loop.

# Understanding range()
# Syntax	            Meaning	                     Output
# range(5)	             0 to 4	                     0,1,2,3,4
# range(1, 6)	         1 to 5                      1,2,3,4,5
# range(1, 10, 2)	Increment by 2	                 1,3,5,7,9
# range(10, 0, -1)	Reverse counting	             10 to 1

for i in range(5):
    print(i)
print("#########################################")
cities = ["PUNE","MUMBAI","HYDERABAD"]
for citi in cities:
    print(citi)    
print("#########################################")
for j in range(1,10,2):
    print(f"ODD numbers ::{j}")
print("#########################################")
for k in range(1,10):
    if k%2 == 0:
      print(f"EVEN NUMBERS",k)
      