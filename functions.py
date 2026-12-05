def intro(name, age, symptom, time):

    print("Welcome", name, ("."))
    print("Age is", age, ("."))
    print("Symptom is", symptom, ("."))
    print("check in is at (in hours)", time, ("."))

user_name = input("Enter Your name: ")
user_age = input("Enter Your age: ")
user_symptom = input("Symptom: ")
user_time = input("Check in time (in hours)- ")
intro(user_name, user_age, user_symptom, user_time)