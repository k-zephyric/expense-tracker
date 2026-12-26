# Command-Line Expense Tracker

A command-line program, written in Python, that records personal expenses, saves them to a JSON file and shows the list and the running total. It is built to protect your data: it saves after every entry, writes files safely, and backs up a damaged data file instead of overwriting it.

## Features

- Add an expense with an **amount**, a **category** and a **description**.
- View all recorded expenses.
- View the total amount spent.
- Expenses are **saved automatically after every entry**, so nothing is lost if the program is closed unexpectedly.
- Data is kept between runs in a readable JSON file with one expense per line.
- The data file is found correctly **no matter which folder you run the program from**.

## Requirements

- Python 3 (written and tested with Python 3.13; the code uses features available from Python 3.8, but older versions are untested).
- No third-party packages. Only the Python standard library is used (`json`, `math`, `os`, `datetime`, `pathlib`).

## How to Run

```
git clone https://github.com/k-zephyric/expense-tracker.git
cd expense-tracker
python ExpenseTracker.py
```

On some systems the command is `python3` instead of `python`.

## How to Use

The program shows a menu. Type the number of your choice and press Enter.

| Choice | What it does |
|---|---|
| 1 | Add an expense. You are asked for the amount, the category and a description |
| 2 | View all expenses. If there are none, it says "No Expenses Available" |
| 3 | View the total spent, shown to two decimal places |
| 4 | Exit the program (everything is already saved) |

### Example session

```
--- Command-Line Expense Tracker ---
Choices:-
1. Add expense
2. View all expenses
3. View total spent
4. Exit

Enter your choice: 1

Enter the amount: 250

Enter the Category(for e.g. food, travel, bill, etc.): Food

Enter the appropriate description for your expense: Lunch at canteen

Data recorded successfully!
```

Choosing option 2 afterwards shows:

```
Amount spent:  250.0
Expenditure Category:  food
Expenditure Description:  Lunch at canteen
```

Notice that the category was typed as `Food` but stored as `food`. Categories are cleaned up automatically (see below).

## How It Handles Problems

Most of the code in this project exists to deal with things going wrong. The table lists each situation and what the program does.

### User input

| Situation | What the program does |
|---|---|
| Menu choice is not a number, or not 1 to 4 | Shows an "Invalid Choice" message and displays the menu again |
| Amount is not a number, or is `NaN` or infinite | Rejects it, shows a message and returns to the menu. Nothing is recorded |
| Amount is zero or negative, or rounds to zero (for example `0.001`) | Rejected in the same way |
| Amount has more than two decimal places | Rounded to two decimal places (`10.999` becomes `11.0`) |
| Category is empty, or only spaces | Rejected, and the user returns to the menu |
| Category is typed as `FOOD`, `Food` or `  food  ` | Stored as a single clean form: lower case, with extra spaces removed (`food`) |
| Description is left empty | Stored as `No Description Entered`, so no record is blank |

### Saving data

| Situation | What the program does |
|---|---|
| The program is closed or crashes after an expense was added | Nothing is lost, because the file is saved after every entry |
| The computer crashes or loses power in the middle of a save | The new data is first written to a temporary file (`newfile.json.tmp`) and only swapped in once it is completely written. The previous data file stays intact until then |
| The save fails (disk full, permission denied, file locked) | The expense is removed from memory as well, so what is on screen always matches what is on disk. The user sees the reason and a "could not be saved" message |
| The program is run from a different folder | The data file's location is worked out from the script's own location, so the same file is always used |

### Loading data at startup

| Situation | What the program does |
|---|---|
| Data file does not exist (first run) | Starts with an empty list |
| Data file is empty, or is not valid JSON | Moves it aside to a timestamped backup, tells the user, and starts with an empty list |
| File is valid JSON, but has the wrong structure or bad values (not a list, missing keys, an amount that is text, negative or a boolean, a category that is not text) | Treated the same way: backed up, the user is told, and the program starts with an empty list |
| The backup itself fails (for example, the file is locked by another program) | The user is warned that the damaged file is still in place and will be overwritten by the next save |

Backups are named `newfile.json.bak-YYYYMMDD-HHMMSS`, so a new backup never overwrites an older one.

## Design Notes

- **Why save after every entry?** An earlier version saved only when the user chose Exit, so closing the window lost everything. Saving each entry makes the Exit choice a simple `break`.
- **Why a temporary file?** Opening a file in write mode empties it immediately. If the program fails halfway through writing, the old data would already be gone. Writing to a temporary file and then swapping it in with `os.replace` means the data file is always either the complete old version or the complete new version.
- **Why back up instead of deleting?** If the data file can't be read, the program starts fresh, but it keeps the damaged file under a new name, so nothing is destroyed and the user can still inspect or repair it.
- **Why validate the loaded file?** A file can be valid JSON and still be the wrong shape (for example `{}`). Checking its structure at startup prevents confusing crashes later in the program.

## Data Format

Expenses are stored in `newfile.json` (created next to `ExpenseTracker.py` when the first expense is saved), as a JSON list with one expense per line:

```json
[
{"Amount": 250.0, "Category": "food", "Description": "Lunch at canteen"},
{"Amount": 1200.0, "Category": "travel", "Description": "Train tickets"}
]
```

## Project Structure

```
expense-tracker/
├── ExpenseTracker.py   # the whole program
├── README.md           # this file
└── .gitignore          # keeps data and backup files out of Git
```

Files created while the program runs, and ignored by Git because they contain personal data:

- `newfile.json`: the saved expenses.
- `newfile.json.tmp`: a temporary file that exists only during a save.
- `newfile.json.bak-*`: backups of damaged data files.

## Known Limitations and Future Improvements

- Expenses cannot be edited or deleted once added.
- Categories are free text, so `food` and `foods` count as different categories. A fixed category menu would prevent this.
- No date is stored with an expense, and there is no search, filtering or monthly summary.
- The currency is not specified; amounts are plain numbers.
- Every save rewrites the whole file. This is fine for a personal tracker, but with a very large number of expenses each save would get slower. Switching to a line-per-record format that can be appended to, or to a database such as SQLite, would fix that. 
- It is meant for one person using one copy at a time. If two copies run at once, the last save wins.
- Old backup files are not cleaned up automatically.
- There is no automated test suite. The program was checked by hand with deliberately broken data files and inputs.

