# Dictionary Activities

# Activity 1: Fill in the Blanks
student = {
    "name": "Budoy",
    "age": 20,
    "course": "IT"
}
print(student["name"])

# Activity 2: Add and Update
student = {"name": "Budoy", "age": 20}
student["grade"] = 95
student["age"] = 21
print(student)

# Activity 3: Loop Through Dictionary
car = {"brand": "Audi", "model": "R8 V10", "year": 2017}
for k, v in car.items():
    print(f"# {k} : {v}")

# Activity 4: Mini Phonebook
phonebook = {
    "Maria": "09123456789",
    "Joseph": "09987654321",
    "Juan": "09001112222"
}

name = input("Enter name: ")
print(phonebook.get(name, "Not found"))
