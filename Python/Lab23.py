from pathlib import Path

filename = Path("student_marks.txt")
if not filename.exists():
    filename.write_text("Aman,85\nRiya,92\nKaran,78\n", encoding="utf-8")

def store_student(filename, name, marks):
    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"{name},{marks}\n")
    print(f"Saved {name} with {marks} marks.")

def display_and_calculate_average(filename):
    if not filename.exists():
        print("No records yet.")
        return
    scores = []
    print(f"{'No.':<5}{'Name':<18}Marks")
    with open(filename, encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            name, score = line.strip().rsplit(",", 1)
            scores.append(int(score))
            print(f"{number:<5}{name:<18}{score}")
    if scores:
        print(f"Students: {len(scores)}   Total: {sum(scores)}")
        print(f"Class average: {sum(scores) / len(scores):.2f}")
    else:
        print("No records yet.")

while True:
    print("1. Add marks   2. Display records and average   3. Exit")
    choice = input("Choice: ")
    if choice == "1":
        name = input("Student name: ").strip()
        try:
            marks = int(input("Marks (0-100): "))
        except ValueError:
            print("Enter a whole number.")
            continue
        if name and 0 <= marks <= 100:
            store_student(filename, name, marks)
        else:
            print("Enter a name and marks from 0 to 100.")
    elif choice == "2":
        display_and_calculate_average(filename)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Choose 1, 2 or 3.")
