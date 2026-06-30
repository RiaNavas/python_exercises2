import json

data = {
    "name": "Laya",
    "course": "Python"
}

with open("python_basics/data.json", "w") as file:
    json.dump(data, file)

with open("python_basics/data.json", "r") as file:
    print(json.load(file))