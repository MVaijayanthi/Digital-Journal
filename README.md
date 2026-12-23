 Digital Journal

Digital Journal is a simple Python application where users can write down their daily thoughts, save them, and read them whenever they want. It also records the date and lets users add their mood to each entry.

 Features

- Add Entry:Write and save your daily thoughts.
- View Entries: Read your previously saved entries.
- Automatic Date: Saves the current date with each entry.
- Mood Tracking: Add your mood along with your journal entry.
- Empty Entry Check: Prevents saving an entry without any text.
- Save Entries: Keeps your journal entries stored even after closing the application.

Technologies Used

- Python
- datetime module
- pathlib module
- File handling

 Project Structure


Digital-Journal
│
├── digital_journal.py
├── journal.txt
└── README.md


 How to Run

1. Download or clone the repository.
2. Open the project folder.
3. Run the following command:


python digital_journal.py


4. Select an option from the menu:

   - 1 – Add a new journal entry
   - 2 – View saved entries
   - 3 – Exit the application

 Data Storage

All journal entries are saved in a file named `journal.txt`. The file is created automatically when the first entry is added, and the saved entries can be viewed whenever the application is opened again.

 Future Improvements

Some features that could be added later:

- Search for entries.
- Edit saved entries.
- Delete entries.
- Create a simple graphical interface.

 Author

M Vaijayanthi
