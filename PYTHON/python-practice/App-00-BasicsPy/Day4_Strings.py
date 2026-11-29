#String is collection of characters

## 1 String Creation  ###########################################################
#In Python String can be defined following ways : 'hi', "hi",'''hi''',"""hi"""

#Strings can be created using quotes

#1-Using Double Quotes 
name="Sunny"
print(name)

#2-Using Single Quotes
name2='SSunny'
print(name2)

#3-Using Triple Quotes 
name3="""sunny"""
print(name3)

#Triple quotes are used for multi-line strings. 
str = """Hi I am Sunnyb Aitawade. I am trying to learn python
 for building ai agents now learning strings. """
print(str)

#You can also use triple single quotes
str2 = '''Hi I am Sunny. I am trying to learn python for building ai agents now learning string with single quotes'''
print(str2)

#Empty String
str3 =""
print(str3)


##Python String Demos
print(type('hi'))
print(type("hi"))
print(type('''hi'''))
print(type("""hi"""))

## 2 String Indexing  ###########################################################
## Indexing means accessing a single character from a string. Every character in a string 
# has a  position number. This position number is called an  index 
#Python indexing starts from 0. 

##positive indexing
##Access first character
name="Python"
print(name[0])
##Access last character
print(name[5])

##negative indexing -1 means last character and -2 means second last character 

print(name[-1])
print(name[-6])

#String Slicing 
#Slicing means taking a part of a string. 
#Syntax:  string[start:end] 
#start index is included. end index is excluded 
 
print(name[0:2])

print(name[:2])

print(name[2:])

print(name[:])
## String operations
##length opertaion(len())
print('Lengthfor str: hi i am sunny',len('hi i am sunny'))


