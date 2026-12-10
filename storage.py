

import json
import os

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "academic_tracker_data.json")


def save(data):
    with open(FILE + ".tmp", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    os.replace(FILE + ".tmp", FILE)


def load():
    if os.path.exists(FILE):
        try:
            with open(FILE, encoding="utf-8") as f:
                return json.load(f)
        except (ValueError, OSError):
            os.replace(FILE, FILE + ".bak")
            print("Data file was unreadable - backup kept as .bak, starting fresh.")
    data = {"subjects": {}}
    save(data)  # auto-create the JSON file
    return data
