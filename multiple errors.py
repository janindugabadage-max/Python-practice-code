try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1 / num2
    print("The result of division is:", result)
except ZeroDivisionError:
    print("Division by zero is not allowed.")
except ValueError:
    print("Please enter valid integers.")
except:
    print("Wrong input, please try again.")
else:
    print("No exceptions")
finally:
    print("This will execute no matter what")