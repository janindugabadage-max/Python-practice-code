try:
    number = int(input("Enter a number: "))
except ValueError:
    print("that wasn't a valid number")

try:
    number = int(input("Enter a number: "))
    print("the number you entered is:", number)
except ValueError as ex:
    print("Exception:", ex)
