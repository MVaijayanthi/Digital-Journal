
import datetime

def add_entry():
    date = datetime.date.today()
    mood = input("Enter your mood: ")
    note = input("Write your journal: ")

    with open("journal.txt", "a") as f:
        f.write("\nDate: " + str(date))
        f.write("\nMood: " + mood)
        f.write("\nEntry: " + note)
        f.write("\n----------------------\n")

    print("Entry saved successfully!")


def view_entries():
    try:
        with open("journal.txt", "r") as f:
            data = f.read()

        if data:
            print("\n===== YOUR JOURNAL =====")
            print(data)
        else:
            print("No entries found.")

    except FileNotFoundError:
        print("No journal entries found.")


while True:

    print("\n===== DIGITAL JOURNAL =====")
    print("1. Add Entry")
    print("2. View Entries")
    print("3. Exit")

    ch = input("Enter your choice: ")

    if ch == "1":
        add_entry()

    elif ch == "2":
        view_entries()

    elif ch == "3":
        print("Thank you for using Digital Journal!")
        break

    else:
        print("Invalid choice!")
