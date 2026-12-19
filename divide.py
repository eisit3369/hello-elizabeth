try:
    number = int(input("Type a number: "))
    print(100 / number)
except ZeroDivisionError:
    print("Cannot divide by zero.")
except ValueError:
    print("That was not a number.")
