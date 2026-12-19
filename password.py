password = input("Type a test password (not a real one): ")
length = len(password)
print("Length:", length)
if length >= 12:
    print("Strong length.")
elif length >= 8:
    print("Okay length, longer is better.")
else:
    print("Too short, weak.")
for i in range(3):
    print("Check", i + 1, "done")
