

from grading import DEFAULT_WEIGHTS, choose_base, grade
from helpers import Back, ask, fmt, num, pick

SORT = {"by": "code"}


def subjects_sorted(data):
    items = list(data["subjects"].items())
    if SORT["by"] == "grade":
        items.sort(key=lambda kv: (grade(kv[1])[0] is None, -(grade(kv[1])[0] or 0), kv[0]))
    else:
        items.sort()
    return items


def pick_subject(data):
    subs = subjects_sorted(data)
    if not subs:
        print("[!] Add a subject first.")
        raise Back
    labels = ["%s (%s)" % (c, fmt(grade(s)[0])) for c, s in subs]
    return subs[pick("Subject number", labels)]


def add_subject(data):
    code = ask("Subject code (e.g. ECE111)").upper()
    if code in data["subjects"]:
        print("[!] %s already exists." % code)
        return
    units = num("Units", 0.5, 30, 3)
    base = choose_base()
    data["subjects"][code] = {"units": units, "base": base,
                              "weights": dict(DEFAULT_WEIGHTS), "tasks": []}
    print("[OK] Added %s. Weights: Quizzes 20, Performance Tasks 30, Exams 50 "
          "(change them under 'Grading system and weights')." % code)


def delete_subject(data):
    code, _ = pick_subject(data)
    if ask("Type YES to delete %s and its tasks" % code).upper() == "YES":
        del data["subjects"][code]
        print("[OK] Deleted.")


def toggle_sort(data):
    SORT["by"] = "grade" if SORT["by"] == "code" else "code"
    print("[OK] Subjects now sorted by %s." % SORT["by"])
