import hashlib
text = input("Type test text: ")
print(hashlib.sha256(text.encode()).hexdigest())
