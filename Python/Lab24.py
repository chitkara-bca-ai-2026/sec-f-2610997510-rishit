import csv
from pathlib import Path

filename = Path("students_data.csv")
if not filename.exists():
    names = ["Aman", "Riya", "Karan", "Neha", "Rohit", "Pooja"]
    marks = [85, 92, 45, 78, 38, 62]
    with filename.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["RollNo", "Name", "Subject", "Marks"])
        for roll, (name, score) in enumerate(zip(names, marks), 101):
            writer.writerow([roll, name, "Python", score])

def display_rows(rows):
    print(f"{'Roll':<6}{'Name':<10}{'Subject':<10}Marks")
    for row in rows:
        print(f"{row['RollNo']:<6}{row['Name']:<10}"
              f"{row['Subject']:<10}{row['Marks']}")
    print(f"Students displayed: {len(rows)}")

def read_all_students(filename):
    with open(filename, newline="", encoding="utf-8") as file:
        display_rows(list(csv.DictReader(file)))

def filter_students_above_threshold(filename, threshold=50):
    with open(filename, newline="", encoding="utf-8") as file:
        rows = [row for row in csv.DictReader(file)
                if int(row["Marks"]) > threshold]
    display_rows(rows)

while True:
    print("1. Display all   2. Show marks above 50   3. Exit")
    choice = input("Choice: ")
    if choice == "1":
        read_all_students(filename)
    elif choice == "2":
        filter_students_above_threshold(filename)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Choose 1, 2 or 3.")
