import csv

data = [
    ["Name", "Mark"],
    ["Anu", 80],
    ["Priya", 90],
    ["Kavi", 85],
    ["Riya", 95]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

with open("students.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)

    total = 0
    count = 0

    for row in reader:
        print(row[0], ":", row[1])
        total += int(row[1])
        count += 1

print("Total Marks:", total)
print("Average Marks:", total / count)