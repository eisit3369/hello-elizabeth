with open("note.txt", "w") as f:
    f.write("Elizabeth is learning Python\n")
with open("note.txt", "r") as f:
    print(f.read())
