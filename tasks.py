

from datetime import date

from grading import grade
from helpers import ask, ask_date, fmt, num, pick, table
from subjects import pick_subject


def status(task):
    """Completed / Overdue / Upcoming (due within 7 days) / Pending."""
    if task["done"]:
        return "Completed"
    if not task["due"]:
        return "Pending"
    days = (date.fromisoformat(task["due"]) - date.today()).days
    return "Overdue" if days < 0 else "Upcoming" if days <= 7 else "Pending"


def all_tasks(data):
    """List of (subject code, task) across every subject."""
    return [(code, t) for code, s in data["subjects"].items() for t in s["tasks"]]


def add_task(data):
    code, sub = pick_subject(data)
    cats = list(sub["weights"])
    cat = cats[pick("Category", ["%s (%g%%)" % (c, w) for c, w in sub["weights"].items()])]
    title = ask("Task title")
    total = num("Total items / score", 0.01)
    due = ask_date("Deadline")
    sub["tasks"].append({"title": title, "cat": cat, "total": total, "score": None,
                         "due": due, "done": False})
    print("[OK] Task added to %s." % code)


def record_score(data):
    """Quick grade entry: adds an already-scored, completed assessment."""
    code, sub = pick_subject(data)
    cat = list(sub["weights"])[pick("Category", list(sub["weights"]))]
    default = "%s %d" % (cat, 1 + sum(t["cat"] == cat for t in sub["tasks"]))
    title = ask("Name of the assessment", default)
    total = num("Total items / score", 0.01)
    score = num("Score earned", 0, total)
    sub["tasks"].append({"title": title, "cat": cat, "total": total, "score": score,
                         "due": None, "done": True})
    print("[OK] %s grade is now %s." % (code, fmt(grade(sub)[0])))


def manage_tasks(data):
    code, sub = pick_subject(data)
    if not sub["tasks"]:
        print("No tasks yet.")
        return
    tasks = sorted(sub["tasks"], key=lambda t: (t["due"] is None, t["due"] or ""))
    table(["#", "Title", "Category", "Score", "Deadline", "Status"],
          [[i, t["title"], t["cat"],
            "%s/%g" % ("-" if t["score"] is None else "%g" % t["score"], t["total"]),
            t["due"] or "-", status(t)] for i, t in enumerate(tasks, 1)])
    task = tasks[int(num("Task number", 1, len(tasks))) - 1]
    action = pick("Action", ["Enter / update score", "Mark complete or incomplete", "Delete task"])
    if action == 0:
        task["score"] = num("Score earned (out of %g)" % task["total"], 0, task["total"])
        task["done"] = True
        print("[OK] %s grade is now %s." % (code, fmt(grade(sub)[0])))
    elif action == 1:
        task["done"] = not task["done"]
        print("[OK] Marked %s." % ("complete" if task["done"] else "incomplete"))
    else:
        sub["tasks"].remove(task)
        print("[OK] Task deleted.")
