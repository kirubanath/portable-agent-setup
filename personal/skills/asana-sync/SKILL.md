---
name: asana-sync
description: Review and update Asana from a working session. Use when the user asks to see open tasks in an Asana project, or says to push, sync, note down, or record the session's work into Asana (updating existing tasks, creating new ones, adding comments). The user names the target project in chat; never assume one.
---

# Asana sync

Turn a working session into clean Asana records. Two modes: STATUS (read only)
and PUSH (write, at the end of a session, only when the user asks).

Tool names differ between environments (Claude Code uses one Asana MCP
surface, Codex another). Work by capability, not by tool name: find the tools
for searching objects, listing tasks, reading a project and a task, creating
tasks, updating tasks, and adding comments, and use whichever are present.

## Rule zero: context comes from the user

The target project and section are named by the user in this chat. Never
assume a project, never reuse one from an earlier session without the user
naming it again. Resolve the name via search, confirm the exact project title
and id match what the user meant, and keep that as the session's target. If
the user names a section, resolve it the same way.

## STATUS mode

When asked to see open tasks in a project:
1. Resolve the project by name.
2. List its incomplete tasks with section, priority-like fields, assignee and
   due date. Include open subtasks and mark which parent they belong to.
3. Present them with the default scope below, ordered by priority then due
   date. Read only; change nothing, and say so at the end.

### Default scope

Shared projects carry other people's streams. Show in full:
- tasks assigned to the authenticated user (pass `me`; never hardcode an
  email address),
- unassigned tasks, because work meant for the user is often filed without an
  assignee and a strict self-filter would hide it silently,
- everything in the section the current session is about, whoever owns it.

Everything else is summarised, never dropped: one line per section or owner
with a count, for example "Section A: 23 open, owned by others". The
user can then ask for any of it.

Never ask which section to show. A status request always gets an answer:
apply the default scope across every section, then offer to expand. When the
session has no section context, the user's own and unassigned tasks are the
answer, and the counts tell them what else exists.

Override on request: "show me everything", "show me <person>'s tasks", or a
named section switches to full detail for that scope.

## PUSH mode

When the user says to record the session's work, run four phases in order.

### Phase 1: learn the project before writing anything
- Read the project: sections, custom fields, and every enum option with its
  gid. Field vocabularies differ per project; never invent values and never
  reuse gids remembered from another project or session.
- Read one or two existing tasks as convention samples: how titles are
  phrased, what the fields mean in practice, whether the completed checkbox
  agrees with any Status field.
- List existing tasks and map them against the session's work: anything
  already tracked gets an update or a comment, never a duplicate.

### Phase 2: draft the plan in chat and get approval
- Show the full proposal as tables: tasks to create (title, section, every
  field value, due date, completed or not), tasks to update, comments to add.
- Flag judgment calls explicitly (deduplication choices, priority calls,
  anything skipped) and ask for a decision where one is genuinely the user's.
- Do not write anything until the user approves. If sections need creating or
  renaming, inspect the connector schema for section operations; include supported operations in the concrete proposal, or give the user a short numbered UI list when absent.

### Phase 3: apply
- Discover each available tool's schema before writing: supported section operations, batch limits, parent/membership arguments and create/update field encodings. Follow the live schema rather than assuming an adapter. For a single-record connector, apply individually. Custom enum values use discovered option gids and supported multi-select encoding. Do not retry a partial batch blindly; reconcile returned IDs first.
- **Every column on every record, parents and subtasks alike.** Fill every
  custom field the project has (Priority, Status, Type, Audience, or whatever
  Phase 1 found) on every task you create or touch. Preserve valid existing values rather than replacing them unnecessarily. Include every missing field in the concrete proposal. If a value is unknown or inapplicable, resolve its treatment with the user instead of inventing a value or silently leaving it blank. A blank column is a
  defect, not a default. The Status-like field must agree with the completed
  checkbox: a completed task carries the "Completed" option, an open one
  never does.
- **Finished work is recorded completed, dated the day you record it.** Set
  `completed: true` and `due_on` to today's date, not the day the fix
  landed; the landing date and commit go in the description.
- Every created task is assigned to the authenticated user (pass `me`)
  unless the user names a different assignee in this chat. Never create
  unassigned tasks; this applies to retroactive completed records too.
- **One record per item, no grouping.** Each bug, feature or decision is its
  own task or subtask so each finish is a visible tick. Never fold several
  items into one "other bugs (n)" record.
- **Subtasks live inside their parent only.** Create them with `parent` set
  and no `project_id`, `section_id` or `add_projects`, so they never
  appear as project rows beside the parent. Custom fields still work on such
  subtasks: Asana shows the parent project's fields on them and the API
  accepted the values in a connector observation; verify the current schema and readback, then fill every field as on the
  parent. If you ever find a subtask that is also a project member, remove
  the membership; duplicates are clutter.
- Ops actions and evidence become comments on the relevant task, not new
  tasks.
- End every description with the source code or id the record came from
  (for example "Tracker code CB-41"), so a later session can map a status
  change back to the record without searching by title.

### Phase 4: verify and report
- Keep an expected-mutation manifest with task IDs and approved values/comments. Verify every requested create, update and comment by returned ID or complete expected-versus-actual readback, including fields, assignee, completion, date and parent/membership. Sampling can check presentation, but cannot prove batch completeness. Report partial success per ID and retry only missing/failed operations.
- List the target section and confirm it shows only the parents you meant
  to add as rows: no subtask rows, no stray empty task.
- Report counts, what changed where, and permalinks. State anything that
  failed or was skipped; never round off.

## Writing style for descriptions

Written for a reader with zero context from the session:
- Bug or observation projects: five labelled lines - Observed, Impact, Cause,
  Resolution, Evidence. Dates on Observed. Evidence may carry commit ids.
- Capability or roadmap projects: two or three sentences of plain language on
  what the capability covers and its boundaries.
- Plain words throughout: no internal codenames, no bug numbers from private
  ledgers, no jargon a client-side reader would not know. Sentence case
  titles. Titles name the problem or capability, not the fix. No em dashes.

## Known Asana traps

- Spreadsheet imports often tick every checkbox regardless of a Status field.
  Decide with the user which is authoritative and make them agree.
- A subtask that keeps project membership shows up twice in list view. Keep
  subtasks parent-only.
- Parent-only subtask custom-field support was observed in the connector. Check the live schema and verify every project custom field by ID. If the connector cannot apply one, report that blocked field explicitly; do not weaken the all-fields requirement.
- Adding a section in the Asana UI can leave an empty, unnamed task in it.
  List the section before writing and delete that task (ask first if the
  delete tool is available; otherwise tell the user).
- Completed subtasks are hidden by the project's default "incomplete" filter
  and only show inside the parent. Tell the user where to look rather than
  assuming the write failed.
- Search indexing can lag a few seconds after creation; verify by task id.

Connector note: after discovery, identify calls by the actual server-qualified tool name exposed by the host and record its schema/version when available. No universal qualified example is supplied because these environments expose different adapters; the discovered schema is the executable contract.
