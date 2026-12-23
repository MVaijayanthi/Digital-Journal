import datetime
from pathlib import Path

JOURNAL_FILE = Path("journal.txt")


def add_entry():
    entry_date = datetime.date.today().isoformat()
    mood = input("Enter your mood: ").strip()
    note = input("Write your journal: ").strip()

    if not note:
        print("Entry cannot be empty. Nothing saved.")
        return

    block = (
        f"Date: {entry_date}\n"
        f"Mood: {mood or 'Unspecified'}\n"
        f"Entry: {note}\n"
        "----------------------\n"
    )

    with JOURNAL_FILE.open("a", encoding="utf-8") as f:
        f.write(block)

    print("Entry saved successfully!")


def view_entries():
    if not JOURNAL_FILE.exists():
        print("No journal entries found.")
        return

    with JOURNAL_FILE.open("r", encoding="utf-8") as f:
        data = f.read().strip()

    if not data:
        print("No journal entries found.")
        return

    print("\n===== YOUR JOURNAL =====")
    print(data)


def main():
    while True:
        print("\n===== DIGITAL JOURNAL =====")
        print("1. Add Entry")
        print("2. View Entries")
        print("3. Exit")

        ch = input("Enter your choice: ").strip()

        if ch == "1":
            add_entry()
        elif ch == "2":
            view_entries()
        elif ch == "3":
            print("Thank you for using Digital Journal!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
