from abc import ABC, abstractmethod
import inspect

class An(ABC):
    def __init__(self, n, h):
        self.n = n
        self.h = h

    def display(self):
        print(f"Name - {self.n} | Habitat - {self.h}")

    @abstractmethod
    def speak(self):
        pass

class Dog(An):
    def __init__(self, n, h, b):
        An.__init__(self, n, h)

        self.b = b

    def speak(self):
        print(f"{self.n}🐶 ({self.b}) barks | AUDIO - Woof Woof")

class Pa(An):
    def __init__(self, n, h, p):
        super().__init__(n, h)

        if p == "":
            p = "Hello, me pirates friend ARR"
        self.p = p

    def speak(self):
        print(f"{self.n}🦜 ({self.p}) says: {self.p}? {self.p}!")

class Li(An):
    def __init__(self, n, h, p):
        super().__init__(n, h)

        self.p = p

    def speak(self):
        print(f"{self.n}🦁 (pride - {self.p}) says - ROOOOOOAAAR")

def run_s(An):
    if len(An) == 0:
        print("No animals in the freak show yet.")
    for An in An:
        An.display()
        An.speak()

dog_name = input("Name of the dog? ")
show = [(dog_name, "Home", "Labrador"), Pa("Polly", "Jungle", "Pretty bird"), Li("Simba", "Savannah", "Pride Rock")]

print("--- Animal Freak Show ---")
run_s(show)
run_s([])
print("Is Animal abstract?", inspect.isabastract(An))
print("Bruno is an animal -", isinstance(show[0], An), "| a Parrot", isinstance([0], Pa))
print("Lookup order for Lion:", [c.__name__ for c in Li.__mro__])