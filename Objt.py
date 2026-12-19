class Student:

    print("Python read the Student blueprint.")
    sc = "Reverie School"
    gr = 6
    se = "Boys"

    print("School -", sc)
    print("Grade -", gr)
    print("Section -", se)

Borno = Student()
Abeed = Student()
print("Borno is a", type(Borno))

print("Borno's school:", Borno.sc, "| Abeed's grasde is", Abeed.gr)
ng = int(input("New grade? "))
Student.gr = ng
print("After changing the grade: Borno", Borno.gr, "| Abeed", Abeed.gr)

Borno.gr = 8
print("Borno", Borno.gr, "| Abeed", Abeed.gr, "| Student", Student.gr)