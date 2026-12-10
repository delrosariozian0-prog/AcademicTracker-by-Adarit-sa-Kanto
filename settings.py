

from grading import DEFAULT_WEIGHTS, choose_base, grade, parse_weights, weights_total
from helpers import ask, fmt, pick, table
from subjects import pick_subject, subjects_sorted


def grading_settings(data):
    code, sub = pick_subject(data)
    print("Current: Base %g | %s" % (sub["base"], ", ".join(
        "%s %g%%" % (c, w) for c, w in sub["weights"].items())))
    action = pick("What to change", ["Grading system (base 50, base 0, ...)",
                                     "Component weights", "Reset weights to default"])
    if action == 0:
        sub["base"] = choose_base()
        print("[OK] Now Base %g. Grade: %s" % (sub["base"], fmt(grade(sub)[0])))
    elif action == 1:
        print("Type components as Name=Weight, separated by commas. Must total 100.")
        print("Example: Quizzes=20, Performance Tasks=30, Exams=50")
        try:
            weights = parse_weights(ask("Weights"))
        except ValueError as error:
            print("[!] %s Weights unchanged." % error)
            return
        sub["weights"] = weights
        lost = sum(t["cat"] not in weights for t in sub["tasks"])
        print("[OK] Weights saved.")
        if lost:
            print("[!] %d task(s) use a removed category and are not counted." % lost)
    else:
        sub["weights"] = dict(DEFAULT_WEIGHTS)
        print("[OK] Weights reset.")


def breakdown(data):
    for code, sub in subjects_sorted(data):
        g, avgs = grade(sub)
        print("\n%s - Base %g - grade %s" % (code, sub["base"], fmt(g)))
        if weights_total(sub["weights"]) != 100:
            print("[!] Weights must total 100%.")
            continue
        table(["Component", "Weight", "Average"],
              [[c, "%g%%" % w, fmt(avgs.get(c))] for c, w in sub["weights"].items()])
        if len(avgs) >= 2:
            best, worst = max(avgs, key=avgs.get), min(avgs, key=avgs.get)
            print("Strongest: %s | Needs work: %s" % (best, worst))
    input("\nPress Enter to continue...")
