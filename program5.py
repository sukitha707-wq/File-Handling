import json

data = {
    "name": "Sukitha",
    "age": 20,
    "course": "Python"
}

with open("student.json", "w") as file:
    json.dump(data, file)

with open("student.json", "r") as file:
    result = json.load(file)

print(result)
print("Name:", result["name"])
print("Course:", result["course"])