tx = "       hello python    "

##REMOVE spaces
print(f"original text:: {tx}")
print("Remoce spaces ::",tx.strip())

print("left Remoce spaces (lstrip) ::",tx.lstrip())
print("right Remoce spaces (rstrip) ::",tx.rstrip())

## ALL Captail  letters
print(f"UPPER STRING :: {tx.upper().strip()} ")

## ALL lower  letters
print(f"LOWER STRING :: {tx.lower().strip()} ")

## REPLACE words
print(f"BEFORE REPLACE::{tx.strip()} AFTER REPLACE::{tx.replace("python","Sunny").strip()}")

## COUNT NO of WORDS in String
print(f"COUNT no of WORDS 'O' in '{tx.strip()}'::{tx.count("o")}")

## START WITH 
print(f"Starts with 'Hello' in string ::{tx.strip()} is {tx.strip().startswith("hello")}")

## CHECK if all numbers are in string
print(f"Check only numbers in string::{tx.strip()} is {tx.strip().isnumeric()}")

## Split strings
print(f"Split method ::{tx.split(" ")}")

tss = tx.join("I am learning ")
## JOIN METHODS 
print(f"Join method ::{tss}")