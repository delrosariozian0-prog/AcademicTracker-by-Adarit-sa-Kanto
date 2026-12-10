from helpers import num, pick

DEFAULT_WEIGHTS = {"Quizzes": 20, "Performance Tasks": 30, "Exams": 50}
BASES = [(0, "Base 0  - straight percentage"), (40, "Base 40"),
         (50, "Base 50"), (60, "Base 60")]


def weights_total(weights):
    return round(sum(weights.values()), 6)


def parse_weights(text):
    """Turn 'Quizzes=20, Exams=80' into a dict. Raises ValueError if invalid."""
    weights = {}
    for part in text.split(","):
        try:
            name, value = part.rsplit("=", 1)
            name = name.strip()
            weights[name] = float(value)
        except ValueError:
            raise ValueError("Could not read '%s'. Use Name=Weight." % part.strip())
        if not name:
            raise ValueError("Every component needs a name.")
    total = weights_total(weights)
    if total != 100 or any(w <= 0 for w in weights.values()):
        raise ValueError("Weights total %g%% (all must be positive and total exactly 100)." % total)
    return weights


def choose_base():
    """Ask the user which grading system to use; returns the base number."""
    labels = [label for _, label in BASES] + ["Custom base"]
    i = pick("Grading system", labels)
    return BASES[i][0] if i < len(BASES) else num("Custom base (0-99)", 0, 99)


def grade(sub):
    """Return (grade or None, {component: average}). Weights must total 100."""
    w, base = sub["weights"], sub["base"]
    if weights_total(w) != 100:
        return None, {}
    avgs = {}
    for cat in w:
        marks = [base + t["score"] / t["total"] * (100 - base)
                 for t in sub["tasks"] if t["cat"] == cat and t["score"] is not None]
        if marks:
            avgs[cat] = sum(marks) / len(marks)
    covered = sum(w[c] for c in avgs)
    if not covered:
        return None, avgs
    return sum(w[c] * a for c, a in avgs.items()) / covered, avgs


def gwa(data):
    """Units-weighted average of all subjects that already have a grade."""
    graded = [(grade(s)[0], s["units"]) for s in data["subjects"].values()]
    graded = [(g, u) for g, u in graded if g is not None]
    if not graded:
        return None
    return sum(g * u for g, u in graded) / sum(u for _, u in graded)
