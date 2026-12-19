class Student:

    print("Python read the Student blueprint.")
    sc = "Reverie School"
    gr = 6
    se = "Boys"

    def introduction(self):
        """A method: a function inside the class. selfis the object it is called on."""

        return "Hi, I am a student at " + self.sc

    def details(self):

        return f"My name is {self.n} and i study in grade{self.gr}"

Borno = Student()
Borno.n = input("Student name? ")
Borno.gr = int(input("Student grade? "))

print(Borno.introduction())
print(Borno.details())
print(Student.details(Borno))

Abeed = Student()
Abeed.n = ("Abeed")
Abeed.gr = 6
print(Abeed.details())
