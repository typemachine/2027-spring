---
name: class-week
description: Update the ART 383 Spring 2027 class page (this repo, served by GitHub Pages) for a class week. Use when Tim says /class-week, gives a week's Figma lecture link, asks to "post this week", "add the lecture", "update the class site" or to load the next few weeks.
---

# /class-week

Keeps the class page in step with the course. The page is `index.html`, which
draws everything from two files:

- `data/course.json`: weeks, assignment sheets, weights and rubric. Generated
  from the Claude Doc "ART 383 Spring 2027: Assignments and weekly plan". Never
  edit it by hand; re-import it.
- `data/links.json`: the syllabus, MyCourses, Slack and Figma slides links,
  the turn-in email and one Figma lecture link per week (`lectures`, keyed by
  week number), plus each week's key visual (`keyVisuals`, keyed by the week's
  date, YYYY-MM-DD). This is the only file the weekly run changes by hand.
- Key visuals: one square generated image per week, shown in the week hover
  card. Tim makes the whole semester's set in one batch so they match, so the
  weekly run never generates one. When the set exists, save the files in
  `img/weeks/` named by date (`2027-01-11.webp`) and list each in `keyVisuals`.

The page works out "this week" from today's date, so no flag needs moving.

## Inputs

Ask only for what's missing:

1. Which week, by number (1 to 14) or date. "Next four weeks" is fine too: the
   FigJam plan uploads lectures in four-week batches.
2. The Figma lecture link for each week.

## Steps

1. **Refresh the course data.** Export the Claude Doc above to Markdown and run
   `python3 -I tools/import_plan.py <export.md> data/course.json`. Read the
   script's count line: it should say 14 assignments and 17 weeks. If the
   `git diff` of `data/course.json` shows changes Tim didn't mention, list them
   for him in a line each. The doc and Notion Draft six must match; if a date,
   weight or title differs between them, tell Tim and don't pick one.
2. **Check each lecture link.** It must start with `https://www.figma.com/`
   (deck, slides, design or proto). Students open it without a Figma seat, so
   ask Tim to confirm it's shared as "anyone with the link can view". Never add
   a link from anywhere but Tim's own message.
3. **Write the links.** Add each to `data/links.json` under `lectures`, as
   `"5": "https://www.figma.com/..."`. Leave other entries alone.
4. **Mirror it in Notion.** Add the same link to that week's row in the
   Concordia: Class Calendar database (Year 2027), so /asst and /prep see it.
5. **Check the page.** `python3 -c "import json;[json.load(open(f)) for f in ('data/course.json','data/links.json')]"`
   must pass, and so must `python3 tools/check_wording.py`, which fails on
   retired wording listed in `tools/wording.json`, such as calling
   assignments anything but "assignment". Fix the words, never the list, unless Tim
   retires or allows a term. Open `index.html` through a local server and look
   at that week.
6. **Show Tim, then publish.** Tell him in two or three lines what changed
   (weeks, links, any course.json changes). The repo is public and Pages serves
   `main`, so a push is publishing: commit and push to `main` only after his
   yes. Then give him the page link.

## Rules

- No student names, grades, emails or anything from MyCourses on the page.
- Student-facing words follow `AGENTS.md` in the project folder: due dates are
  6 PM on a class Monday, work is turned in by email to drabandt@csp.edu, one
  frame is 1920 x 1080, and no "AI:" lines.
- MyCourses and the syllabus stay the official record.
- When Tim retires a word, add it to `tools/wording.json` in the same change.
- Don't change `index.html`'s design in a weekly run. Design changes are their
  own ask.
