from datetime import date

from grading import grade, gwa
from helpers import fmt, table
from subjects import subjects_sorted
from tasks import all_tasks, status


def home(data):
    today = date.today()
    print("\n" + "=" * 66)
    print(" DASHBOARD - %s" % today.strftime("%A, %Y-%m-%d"))
    print("=" * 66)

    # ---- grades
    subs = subjects_sorted(data)
    if not subs:
        print("No subjects yet. Choose [1] to add one.")
    else:
        table(["Subject", "Units", "Grading", "Done", "Grade"],
              [[c, "%g" % s["units"], "Base %g" % s["base"],
                "%d/%d" % (sum(t["done"] for t in s["tasks"]), len(s["tasks"])),
                fmt(grade(s)[0])] for c, s in subs])
        print("GWA: %s" % fmt(gwa(data)))

    # ---- tasks
    tasks = all_tasks(data)
    counts = {k: 0 for k in ("Completed", "Pending", "Upcoming", "Overdue")}
    for _, t in tasks:
        counts[status(t)] += 1
    print("\nTASKS  Total %d | Completed %d | Pending %d | Upcoming %d | Overdue %d" % (
        len(tasks), counts["Completed"], counts["Pending"], counts["Upcoming"], counts["Overdue"]))
    urgent = sorted([(c, t) for c, t in tasks if status(t) in ("Overdue", "Upcoming")],
                    key=lambda ct: ct[1]["due"])
    if urgent:
        table(["Status", "Subject", "Task", "Deadline"],
              [[status(t), c, t["title"], t["due"]] for c, t in urgent[:6]])
