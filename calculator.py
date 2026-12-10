"""Standalone grade calculator.

Works without any subject and saves nothing - handy for quick "what if" checks.
"""

from grading import DEFAULT_WEIGHTS, choose_base, grade, parse_weights
from helpers import ask, fmt, table


def parse_scores(text):
    """Turn '15/20, 8/10' into [(15.0, 20.0), (8.0, 10.0)]. Raises ValueError."""
    pairs = []
    for part in text.split(","):
        try:
            score, total = (float(x) for x in part.split("/"))
        except ValueError:
            raise ValueError("Could not read '%s'. Use score/total, e.g. 15/20." % part.strip())
        if total <= 0 or not 0 <= score <= total:
            raise ValueError("'%s' is not valid: score must be between 0 and the total." % part.strip())
        pairs.append((score, total))
    return pairs


def grade_calculator(data):
    print("\nSTANDALONE GRADE CALCULATOR (nothing here is saved)")
    base = choose_base()

    print("\nComponents as Name=Weight, separated by commas. Must total 100.")
    default = ", ".join("%s=%g" % (c, w) for c, w in DEFAULT_WEIGHTS.items())
    while True:
        try:
            weights = parse_weights(ask("Weights", default))
            break
        except ValueError as error:
            print("[!] %s" % error)

    print("\nEnter scores as score/total, separated by commas (e.g. 15/20, 8/10).")
    print("Press Enter to skip a component that has no scores yet.")
    sub = {"base": base, "weights": weights, "tasks": []}
    for cat, weight in weights.items():
        while True:
            raw = input("%s (%g%%): " % (cat, weight)).strip()
            if not raw:
                break
            try:
                for score, total in parse_scores(raw):
                    sub["tasks"].append({"cat": cat, "score": score, "total": total})
                break
            except ValueError as error:
                print("[!] %s" % error)

    result, averages = grade(sub)
    if result is None:
        print("\nNothing to calculate - no scores were entered.")
    else:
        print("\nResult (Base %g):" % base)
        table(["Component", "Weight", "Scores", "Average"],
              [[c, "%g%%" % w, sum(t["cat"] == c for t in sub["tasks"]), fmt(averages.get(c))]
               for c, w in weights.items()])
        print("\nGRADE: %s" % fmt(result))
        covered = sum(weights[c] for c in averages)
        if covered < 100:
            print("(Based on the %g%% of the weights that have scores.)" % covered)
    input("\nPress Enter to continue...")
