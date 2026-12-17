with open("file1.txt", "w") as f1:
    f1.write("Hello Python\n")

with open("file2.txt", "w") as f2:
    f2.write("Welcome to Programming")

with open("file1.txt", "r") as f1:
    data1 = f1.read()

with open("file2.txt", "r") as f2:
    data2 = f2.read()

with open("merged.txt", "w") as f3:
    f3.write(data1 + data2)

print("Files merged successfully")

with open("merged.txt", "r") as f:
    print(f.read())