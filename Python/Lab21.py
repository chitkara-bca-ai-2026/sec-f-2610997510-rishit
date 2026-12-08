from pathlib import Path

filename = Path("document.txt")
if not filename.exists():
    filename.write_text(
        "Artificial Intelligence is transforming modern industries.\n"
        "Python provides powerful libraries for text processing and data analysis.\n"
        "Developers use file handling to store and retrieve persistent records.\n"
        "Modular programming ensures code is clean, reusable, and easy to maintain.\n",
        encoding="utf-8"
    )

def get_document_statistics(filename):
    with open(filename, encoding="utf-8") as file:
        lines = file.readlines()
    words = sum(len(line.split()) for line in lines)
    characters = sum(len(line) for line in lines)
    return len(lines), words, characters

def display_document(filename):
    with open(filename, encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            print(f"{number} | {line.rstrip()}")

while True:
    print("1. Calculate statistics   2. Display document   3. Exit")
    choice = input("Choice: ")
    if choice == "1":
        lines, words, chars = get_document_statistics(filename)
        print(f"Lines: {lines}   Words: {words}   Characters: {chars}")
    elif choice == "2":
        display_document(filename)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Choose 1, 2 or 3.")
