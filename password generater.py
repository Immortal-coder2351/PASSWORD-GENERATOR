import random
import string

print("Password Generator ")

# asking user for length of password
n = int(input("How long should the password be? "))

# asking what to include
use_letters = input("Do you want letters? (yes/no): ")
use_numbers = input("Do you want numbers? (yes/no): ")
use_symbols = input("Do you want symbols? (yes/no): ")

# making the pool of characters
all_chars = ""
if use_letters == "yes" or use_letters == "YES":
    all_chars += string.ascii_letters
if use_numbers.lower() == "yes":
    all_chars += string.digits
if use_symbols.lower() == "yes":
    all_chars += string.punctuation

if all_chars == "":
    print("You didn't choose anything, so no password can be generated.")
else:
    pwd = ""
    for i in range(n):
        pwd += random.choice(all_chars)
    print("Here is your password: ", pwd)