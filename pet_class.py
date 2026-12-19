class Pet:
    def __init__(self, name, kind):
        self.name = name
        self.kind = kind
    def describe(self):
        return self.name + " is a " + self.kind
print(Pet("Poppy", "dog").describe())
print(Pet("Baby Kitty", "cat").describe())
