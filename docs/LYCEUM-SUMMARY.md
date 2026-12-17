# lyceum-summary.json

Lyceum writes one summary file for other programs (Dayline first). Programs only read it.

**Where**
- `%LOCALAPPDATA%\Lyceum\lyceum-summary.json` (macOS/Linux: the app's local data folder `Lyceum/`), always.
- `<sync folder>\Lyceum Sync\<profile>\lyceum-summary.json`, when sync is on (Settings > Your data).

It is rewritten whenever Lyceum Home reads the subjects' progress (on start, on Home, every 30 s on Home,
every 10 min otherwise, and after each sync). It has no `subject` field, so readers of the subject snapshots skip it.
`courses.json` (the courses you take) sits beside it in both places.

```json
{
  "kind": "lyceum-summary", "version": 1, "app": "Lyceum", "appVersion": "1.1.0",
  "device": "Laptop", "updatedAt": "2026-12-16T22:20:24.339Z",
  "coursesChosen": true,                       // false: no pick yet, every course counts
  "limits": { "cap": 0, "fresh": 10 },         // reviews per day (0 = none), new cards per day
  "courses": [
    { "id": "p1", "name": "Physics 1", "subject": "Physics", "app": "Newton", "appId": "physicsmaster",
      "taking": true, "due": 5, "cards": 98, "rated": 5, "known": 0, "open": true }
  ],
  "items": [
    { "id": "t1797459624322", "appId": "physicsmaster", "subject": "Physics", "course": "p1", "courseName": "Physics 1",
      "type": "test", "name": "Exam 2", "date": "2026-12-22", "notes": "", "ready": 0 }
  ],
  "studyDays": ["2026-12-15", "2026-12-16"]
}
```

- `due` is what is left to review today (already capped by `limits.cap`). Rating cards in Lyceum lowers it.
- `cards` is the deck size, or null until that course has been opened once. `known` = cards a week or more apart.
- `items[].course` is empty for tests made before courses existed (then use `subject`).
- Course ids: Euler pc c1 c2 c3, Newton p1 p2, Varignon st dy, Kekulé o1.

## Opening Lyceum at an item

Start Lyceum with `--open <subject>[:review[:<course>]|:prepare:<test id>|:test]`. A running Lyceum comes forward and opens there.

- `physicsmaster:review:p1` reviews Physics 1's due flashcards.
- `staticsmaster:prepare:t1797459624322` opens that test's prep.
- `chemmaster:test` opens Kekulé's Test page; `calcmaster` just opens Euler.
