name = input("What is your name? ")
age = int(input("How old are you? "))
next_year = age + 1
print("Hello, " + name + "!")
print("Next year you will be", next_year)
if age >= 18:
    print("You are an adult.")
else:
    print("You are not an adult yet.")
