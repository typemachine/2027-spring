"""Turn the exported "ART 383 Spring 2027: Assignments and weekly plan" doc
(Markdown) into data/course.json for the class site.

Usage: python3 -I tools/import_plan.py path/to/plan.md data/course.json

Only student-facing sections are kept: phases, assignment sheets, the
class-night agenda, the grading table, the rubric scale and the weekly plan.
Notes for Tim (Decisions, Common feedback) are left out on purpose.
Lecture links live in data/links.json so a re-import never wipes them.
"""
import json, re, sys
from datetime import date

YEAR = 2027
MONTHS = {m: i for i, m in enumerate(
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}


def iso(text):
    m = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w* (\d{1,2})", text)
    return date(YEAR, MONTHS[m.group(1)], int(m.group(2))).isoformat() if m else None


def sections(lines, level):
    """Split lines into (heading, body_lines) at the given heading level."""
    out, head, body = [], None, []
    mark = "#" * level + " "
    for ln in lines:
        if ln.startswith(mark):
            if head is not None:
                out.append((head, body))
            head, body = ln[len(mark):].strip(), []
        elif head is not None:
            body.append(ln)
    if head is not None:
        out.append((head, body))
    return out


def table(body):
    rows = [l for l in body if l.strip().startswith("|")]
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    return [c for c in cells if not all(re.fullmatch(r"-+", x) for x in c if x)]


def field(body, label):
    for ln in body:
        m = re.match(r"\*\*" + re.escape(label) + r":\*\*\s*(.*)", ln.strip())
        if m:
            return m.group(1).strip()
    return None


def numbered(body, after):
    """Numbered list that follows a bold label line like **Steps**."""
    out, on = [], False
    for ln in body:
        s = ln.strip()
        if s == f"**{after}**":
            on = True
            continue
        if on:
            m = re.match(r"\d+\.\s+(.*)", s)
            if m:
                out.append(m.group(1))
            elif s and out:
                break
    return out


# the plan's labels, renamed to the site's wording (tools/wording.json bans the old ones)
LABELS = {"Handed out": "Assignments", "In class": "In-class"}


def bullets(body):
    out = []
    for ln in body:
        m = re.match(r"- \*\*(.+?):\*\*\s*(.*)", ln.strip())
        if m:
            out.append({"label": LABELS.get(m.group(1), m.group(1)), "text": m.group(2)})
    return out


def main(src, dst):
    lines = open(src, encoding="utf-8").read().splitlines()
    course = {"source": "ART 383 Spring 2027: Assignments and weekly plan",
              "phases": [], "assignments": [], "weeks": []}
    for head, body in sections(lines, 2):
        if head == "How the sheets work":
            course["howItWorks"] = bullets(body)
        elif head == "Due dates and weights":
            t = table(body)
            course["grading"] = [dict(zip(["item", "out", "due", "weight"], r)) for r in t[1:]]
        elif head == "Rubric scale":
            t = table(body)
            course["rubricScale"] = [dict(zip(["score", "meaning", "percent"], r)) for r in t[1:]]
            course["rubricNote"] = next((l.strip() for l in body
                                         if l.strip() and not l.strip().startswith("|")), "")
        elif head.startswith("Phase "):
            num, name = re.match(r"Phase (\d+): (.*)", head).groups()
            intro = next((l.strip() for l in body if l.strip() and not l.startswith("#")), "")
            course["phases"].append({"n": int(num), "name": name, "intro": intro})
            for ahead, abody in sections(body, 3):
                n, title = re.match(r"Assignment (\d+): (.*)", ahead).groups()
                due = field(abody, "Due") or ""
                weight = re.search(r"\*\*Weight:\*\*\s*([\d.]+%)", due)
                rub = table(abody)
                course["assignments"].append({
                    "n": int(n), "title": title, "phase": int(num),
                    "purpose": field(abody, "Purpose"),
                    "outcomes": field(abody, "Syllabus outcomes"),
                    "due": iso(due), "dueText": re.sub(r"\s*\*\*Weight:.*", "", due).rstrip(". "),
                    "weight": weight.group(1) if weight else None,
                    "make": field(abody, "What you make"),
                    "starter": field(abody, "Starter list"),
                    "steps": numbered(abody, "Steps"),
                    "turnIn": field(abody, "Turn in"),
                    "rubric": [{"area": r[0], "four": r[1]} for r in rub[1:]],
                })
        elif head == "Week-by-week plan":
            agenda, on = [], False
            for ln in body:
                if ln.startswith("**A typical class night"):
                    on = True
                elif on and ln.startswith("- "):
                    agenda.append(ln[2:].strip())
                elif on and agenda and not ln.strip():
                    break
            course["classNight"] = agenda
            for whead, wbody in sections(body, 3):
                m = re.match(r"Week (\d+), (.+?): (.*)", whead)
                if m:
                    wk = {"week": int(m.group(1)), "date": iso(m.group(2)),
                          "theme": m.group(3), "noClass": False}
                else:
                    d, rest = whead.split(":", 1)
                    wk = {"week": None, "date": iso(d), "theme": rest.strip(), "noClass": True}
                wk["items"] = bullets(wbody)
                course["weeks"].append(wk)
    for w in course["weeks"]:
        n = w["week"]
        w["phase"] = None if n is None else (1 if n <= 5 else 2 if n <= 10 else 3)
    json.dump(course, open(dst, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{len(course['assignments'])} assignments, {len(course['weeks'])} weeks -> {dst}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
