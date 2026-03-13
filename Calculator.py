import sys
number1 = int(input("Enter First Number: "))
number2 = int(input("Enter Second Number: "))
if number1 == 0 and number2 == 0:
        print("Enter a non zero number")
        sys.exit()
operators = ("+","-","*","/")
user = input("Enter the Operation To be Performed: ")
if user not in operators:
    print("invalid operator ")
if user == "/" and number2 == 0:
    print("Numbers cannot be Divided by zero")
if user == "+":
    result = number1+number2
elif user == "-":
    result = number1-number2
elif user == "*":
    result = number1*number2
elif user == "/":
    result = number1/number2
print("Result: ",result) 