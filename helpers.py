from datetime import date


class Back(Exception):
    pass


def ask(prompt, default=None):
    shown = " [%s]" % default if default is not None else ""
    raw = input("%s%s: " % (prompt, shown)).strip()
    if raw == "":
        if default is not None:
            return str(default)
        raise Back
    return raw


def num(prompt, lo=0, hi=None, default=None):
    while True:
        try:
            value = float(ask(prompt, default))
        except ValueError:
            print("[!] Enter a number.")
            continue
        if value < lo or (hi is not None and value > hi):
            print("[!] Must be between %g and %s." % (lo, "%g" % hi if hi is not None else "any"))
            continue
        return value


def pick(prompt, labels):
    """Show a numbered list and return the chosen index (0-based)."""
    for i, label in enumerate(labels, 1):
        print("  %d. %s" % (i, label))
    return int(num(prompt, 1, len(labels))) - 1


def ask_date(prompt):
    while True:
        raw = ask(prompt + " (YYYY-MM-DD or none)", "none")
        if raw.lower() == "none":
            return None
        try:
            return date.fromisoformat(raw).isoformat()
        except ValueError:
            print("[!] Use the format YYYY-MM-DD, e.g. 2026-12-15.")


def fmt(value):
    return "N/A" if value is None else "%.2f%%" % value


def table(headers, rows):
    rows = [[str(c) for c in r] for r in rows]
    widths = [max(len(h), *(len(r[i]) for r in rows)) if rows else len(h)
              for i, h in enumerate(headers)]
    line = " | ".join("{:<%d}" % w for w in widths)
    print(line.format(*headers))
    print("-+-".join("-" * w for w in widths))
    for r in rows:
        print(line.format(*r))
