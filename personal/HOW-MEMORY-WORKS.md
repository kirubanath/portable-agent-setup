# How agent memory works

## What it is
Memory is a folder of small text files. Claude Code reads them at the start of a session. They hold lessons, rules and facts that must outlive one chat. Without them the agent forgets every correction you gave.

## Where it lives
Each project has its own memory folder:

`~/.claude/projects/<project-path-with-dashes>/memory/`

The project path has its slashes turned into dashes. A project in `/home/me/work/app` uses `-home-me-work-app`. If you run Claude with a custom profile home, the same `projects/` folder sits under that home. Memory does not move with the project. A new project starts with an empty folder.

## The file format
One lesson per file. A short front block, then a body.

```
---
name: look-before-pushing
description: Look at the rendered screen yourself before every push
metadata:
  type: feedback
---

Before every push of a screen change, take a screenshot and read it.

**Why:** an agent reports what it built, not whether the page reads right.

**How to apply:** check the empty and zero-data states. Send it back if it reads wrong.
```

## The four types
| Type | Holds |
|---|---|
| user | Who you are and how you like to work |
| feedback | A correction or rule you gave, with the reason |
| project | State of a piece of work: what landed, what is open |
| reference | Where something is: a URL, a tool, a setup fact |

Feedback files are the ones that usually become portable lessons. Project files go stale. Mark a replaced file as superseded, or delete it.

## The index file
`MEMORY.md` is the index. It has one line per memory file: a link, a dash, and a short hook. Claude loads the index every session and opens a file only when its hook fits the task. Keep each line short. Add a line whenever you add a file.

## How to carry a lesson back into LESSONS.md
1. Pick a feedback memory that would hold in any project.
2. Strip names, dates, companies and ids. Keep the rule and its strength.
3. Write it as three lines: a bold rule, one Why sentence, one How to apply sentence.
4. Put it under the fitting heading in `personal/LESSONS.md`. Merge it with a lesson that says the same thing.
5. Leave project facts, state records and tenant rules in the project memory.

In a new project, `LESSONS.md` is the starting knowledge. The project memory grows from your first correction.
