import math

# Lab:
# 	- write a program that prints hello world
print("hello world")

# 	- application to take a number in binary form from the user, and print it as a decimal
binarStr = input("Enter a binary number: ")
for ch in binarStr:
    if ch in "01":
        print(int(binarStr, 2))
    else:
        print("Invalid binary number")


# write a function that takes a number as an argument and if the number
# 		divisible by 3 return "Fizz" and if it is divisible by 5 return "buzz" and if is is
# 		divisible by both return "FizzBuzz"
def fizzBuzz(num):
    if num % 3 == 0 and num % 5 == 0:
        return "FizzBuzz"
    if num % 3 == 0:
        return "Fizz"
    if num % 5 == 0:
        return "buzz"


print(fizzBuzz(25))

# 	- Ask the user to enter the radius of a circle print its calculated area and circumference
r = int(input("Enter circle radius: "))
area = math.pi * (r**2)
circumference = 2 * math.pi * r
print("Area: ", area)
print("Circumference: ", circumference)

# 	- Ask the user for his name then confirm that he has entered his name (not an empty string/integers).
# then proceed to ask him for his email and print all this data
name = input("Enter your name: ")
if name and not name.isdigit():
    email = input("Enter your email: ")
    print("Name: ", name)
    print("Email: ", email)
else:
    print("Name format is not valid.")


# 	- Write a program that prints the number of times the substring 'iti' occurs in a string
def noOfOccurence(word):
    string = "iti: Hello This is iti"
    return string.count(word)


print(noOfOccurence("iti"))
