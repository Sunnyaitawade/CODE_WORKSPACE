from operator import index

import numpy as np
import pandas as pd

# Why do we use Pandas?
# Pandas is mainly used to work with structured data.

# Structured Data: Data that is organized in the form of rows and columns, similar
# to an Excel spreadsheet or database table.
# Examples of Structured Data
# 1. Student Marks Data
# 2. Employee Salary Data
# 3. Sales Data
# 4. Course Enrollment Data
# 5. Customer Details
# 6. Banking Transactions
# 7. CSV Files
# 8. Excel Files

print("#"*100)
print(f" "*40 +"Series Data type"+ " "*40 )
print("#"*100)
marks =pd.Series([80,19,78,89])
print(marks)

print("#"*100)
courses = pd.Series(["Python","Java","GenAI"],
                     index = ["P","J","G"]
                     )
print(courses)
print("#"*100)
# ## What is DataFrame?
# ** DataFrame is two-dimensional data structure in pandas
# ** It stores data in rows and columns.
# ** It is like an Excel sheet or database table.

print("#"*100)
print(f" "*40 +"Dataframe(two-dimensional data structure ) Data type"+ " "*40 )
print("#"*100)

Students = {
    "rollNo":[1,2,3,4,5,6,7,8,9,10],
    "Name": ["Amit","Sunny","Rahul","Vishal","Jitendra","Rohit","Ajay","Vikram","Riyaj","Abhijit"],
     "Marks":[98,89,30,88,4,77,44,19,78,56],
    "Subject":["Marathi","English","Marathi","English","Marathi","English","Marathi","English","Marathi","English"]
}

df = pd.DataFrame(Students)
print(df)

print("#"*100)


# Important functions

# 1) head ( ) : displays the first 5 rows by default.
print(f"Head function (Default Shows top 5 records) :: {df.head()}")
print("#"*100)
print(f"Head function with param (Shows top 2 records) :: {df.head(2)}")
print("#"*100)

# 2) tail ( ) : displays last 5 rows by default.
print(f"Tail function (Default Shows bottom 5 records) :: {df.tail()}")
print("#"*100)
print(f"Tail function with param (Shows bottom 2 records) :: {df.tail(2)}")
print("#"*100)

# 3) info ( ) : displays DataFrame information
# -- number of rows
# -- number of columns
# -- column names
# -- data types
# -- non-null values
print(f"info ( ) : displays DataFrame information:: {df.info()}")
print("#"*100)

# 4) describe ( ) : gives a statistical summary for numeric columns.
print(f" describe ( ) : gives a statistical summary for numeric columns.:: {df.describe()}")
print("#"*100)

# 5) isnull ( ) : Checks whether the DataFrame contains missing value
print(f"5) isnull ( ) : Checks whether the DataFrame contains missing value:: {df.isnull()}")
print("#"*100)

# 6) value_counts ( ) : Counts the occurrences of unique values in a particular column
print(f"6) value_counts ( ) : Counts the occurrences of unique values in a particular column:: {df.value_counts()}")
print("#"*100)

# Show the particular  columns
print(df["Name"])
print("#"*100)
print(df[["Name", "Marks"]])
print("#"*100)

# how passed student
print(f"Show only passed student:: {df[df["Marks"]>35]}")
print("#"*100)

# Show English Passed Student
print(f"Show English passed students:: {df[(df["Marks"]>35) & (df["Subject"]=="English")]}")
print("#"*100)

#Show sorted on marks studneet
print(f"Show Students based on sorted marks :: {df.sort_values(by="Marks", ascending=False)}")
print("#"*100)

#Working with CSV File using pandas
# ** to_csv ( ) : To write DataFrame data into csv file
# ** read_csv ( ) : To read csv file data into DataFrame objec
df.to_csv("Students.csv", index=False)
print("CSV File Created Successfully")
print("#"*100)

df = pd.read_csv("Students.csv")
print(df)
print("CSV File read Successfully")
print("#"*100)


# print(df.sort_values("Salary"))
# print(df.sort_values("Salary", ascending=False))
# print(df.sort_values(["Department", "Salary"]))
# df["Bonus"] = df["Salary"] * 0.10
# print(df)
# df["Revised Salary"] = df["Salary"] + df["Bonus"]
# print(df)
# df.drop(columns = ["Salary", "Bonus"], inplace=True)
# print(df)
# df.drop_duplicates(inplace=True)
# print(df)