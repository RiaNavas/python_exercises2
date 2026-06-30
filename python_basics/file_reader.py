
try:
    with open("python_basics/sample.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")