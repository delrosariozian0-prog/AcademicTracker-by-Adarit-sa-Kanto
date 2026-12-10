"""Academic Tracker (simple, split version) - run this file.

Run:  python main.py   (or double-click run_academic_tracker.bat)

Files:
    helpers.py    input prompts and table printing
    storage.py    JSON save / load (file is created automatically)
    grading.py    grading bases, weights, grade computation
    subjects.py   add / delete / sort subjects
    tasks.py      add tasks, record scores, complete, delete
    settings.py   change grading system / weights, grade breakdown
    dashboard.py  the overview shown above the menu
    calculator.py standalone grade calculator (no subject needed, nothing saved)
"""

from calculator import grade_calculator
from dashboard import home
from helpers import Back
from settings import breakdown, grading_settings
from storage import FILE, load, save
from subjects import add_subject, delete_subject, toggle_sort
from tasks import add_task, manage_tasks, record_score

ACTIONS = [
    ("Add subject", add_subject),
    ("Delete subject", delete_subject),
    ("Add task", add_task),
    ("Manage tasks (score / complete / delete)", manage_tasks),
    ("Record a score (quick grade entry)", record_score),
    ("Grading system and weights", grading_settings),
    ("Detailed grade breakdown", breakdown),
    ("Sort subjects (code / grade)", toggle_sort),
    ("Standalone grade calculator (not saved)", grade_calculator),
]


def main():
    data = load()
    print("Academic Tracker - data file: %s" % FILE)
    print("Tip: leave a prompt blank to go back. Everything saves automatically.")
    try:
        while True:
            home(data)
            print("\nMENU")
            for i, (label, _) in enumerate(ACTIONS, 1):
                print("  [%d] %s" % (i, label))
            print("  [0] Save and exit")
            choice = input("Choose: ").strip()
            if choice == "0":
                break
            if not choice.isdigit() or not 1 <= int(choice) <= len(ACTIONS):
                print("[!] Invalid choice.")
                continue
            try:
                ACTIONS[int(choice) - 1][1](data)
            except Back:
                print("Cancelled.")
            save(data)
    except (KeyboardInterrupt, EOFError):
        print()
    save(data)
    print("Saved to %s. Goodbye!" % FILE)


if __name__ == "__main__":
    main()
