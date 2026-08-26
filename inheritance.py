class Mammal:
    def walk(self):
        print("walk")

class dog(Mammal):
    pass
class cat(Mammal):
    pass
dog1 = dog()
dog1.walk()