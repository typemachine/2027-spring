# ART 383 UX Design I, Spring 2027

Class page for ART 383 at Concordia University: the week-by-week schedule,
Figma lecture links, assignment sheets, due dates and grading.

- `index.html`: the page. It reads the two data files and works out the current
  week from today's date.
- `data/course.json`: schedule and assignments, generated from the course plan
  with `tools/import_plan.py`.
- `data/links.json`: course links and the Figma lecture link for each week.
- `.claude/skills/class-week`: the weekly update routine (`/class-week`).
- `tools/check_wording.py`: fails if any retired wording from `tools/wording.json`
  shows up, so assignments stay "assignments" everywhere. It also runs on every push.

Served with GitHub Pages from `main`.
