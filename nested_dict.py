student = {
    "name ": "Aarti",
    "subjects": {
        "phy":86,
        "chem":67,
        "math":90

    }
}

print(student)
print(student["subjects"]["math"])
print(list(student.keys()))
print(len(student))
print(student.values())
print(list(student.items()))

print(student.get("name"))

new_dict= { "name" : "suraj gadakh", "age": 23}
student.update (new_dict)

print(student)