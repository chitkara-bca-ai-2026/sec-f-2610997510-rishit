from pathlib import Path

filename = Path("report.txt")
if not filename.exists():
    filename.write_text(
        "Annual Technology and AI Progress Report.\n"
        "The adoption of Artificial Intelligence accelerated across business units.\n"
        "AI algorithms improved diagnostic accuracy in healthcare operations.\n"
        "Data engineering pipelines were upgraded to support real-time data streaming.\n"
        "The company plans further investments in AI research and machine learning.\n",
        encoding="utf-8"
    )

def search_keyword(filename, keyword):
    total = 0
    with open(filename, encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            count = line.lower().count(keyword.lower())
            if count:
                print(f"Line {number} ({count}): {line.rstrip()}")
                total += count
    print(f"Total occurrences: {total}")

def display_document(filename):
    with open(filename, encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            print(f"{number} | {line.rstrip()}")

while True:
    print("1. Search keyword   2. View report   3. Exit")
    choice = input("Choice: ")
    if choice == "1":
        word = input("Keyword: ").strip()
        if word:
            search_keyword(filename, word)
        else:
            print("Enter a keyword first.")
    elif choice == "2":
        display_document(filename)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Choose 1, 2 or 3.")
