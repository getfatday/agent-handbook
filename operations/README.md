# Operations: how this effort is run today

This directory holds the recipes and working files of the effort that makes the Agent Handbook: the briefs given to worker sessions, and a statement of the practice as it stands. It is not architecture. The manuals under `library/` are meant to hold patterns and no solutions (the research on issue 94 found that the twelve manuals it read name no product in text a reader is shown, though they point at products without naming them 118 times; ARA-013 was added after it); this directory names products, tools, hosts and paths, because it records what was actually used.

**A first home, not a decided one.** The owner has ruled that recipes live apart from the architecture and the plan, with a clear division. Where they live and how the division is drawn is not decided: it is the open ticket [Where do recipes and cookbooks live, and how is the division from the architecture and the plan drawn, where the manuals leave it open?](https://github.com/getfatday/agent-handbook/issues/99). This directory can be moved or removed whole when that ticket is resolved. Nothing under `library/` points to it.

**A dated record.** `STATE.md` is a dated record: its first paragraph says when each part was written, by which session and with `main` at which commit. No session is yet charged with keeping it; where it differs from the map or the tracker, they win.

**Not tested.** Nothing here has been tested beyond its use in this effort. A brief is a record of what a session was told, not a method shown to work. `STATE.md` lists the known faults of the practice with the ticket that holds each.

**Why it is here.** Until the pull request that added this directory, these files were kept on the machine of the session that directs the work and not in the repository, so the way of working had two homes. The owner, as issue 102 records his words: "We sort of have two truths of the same thing... Those need to be unified into one thing." What could not be brought in is listed in `STATE.md` under "Not recovered".

## What is here

| Path | What it is |
|---|---|
| `STATE.md` | What a session starting cold needs and no other file holds: the roles as practised, how a ticket is worked, the known faults with their tickets, what is not recovered, what is open for the owner, what is on the directing session's machine and not known to survive it, and, in a section added later, the merge of pull request 120 before the fixes of its review, the directing session stopping, and the path for a session that picks this up. |
| `briefs/standing-research-brief.md` | The standing brief for a worker session that resolves one research ticket. |
| `briefs/standing-task-brief.md` | The standing brief for a worker session that resolves one task ticket by a pull request. |
| `briefs/s13a-research-brief-as-received.md` | The brief research session s13a was given, written out by that session, with its own record of the tools it used. |
| `briefs/s14a-research-brief-as-received.md` | The same for research session s14a. |
| `briefs/s15a-research-brief-as-received.md` | The same for research session s15a. |
| `briefs/verifier-of-a-ticket-instructions-as-received.md` | Every instruction message the session that verified ticket 103 received (three messages), written out by that session. |
| `briefs/writer-of-the-kernel-update-instructions-as-received.md` | Every instruction message the session that wrote the kernel update, pull request 112, received (three messages), written out by that session. |
| `briefs/tools-note.md` | The directing session's note on what the host gives a research session beyond its brief. |

## Reading the briefs

- **They are records.** Each was copied word for word under an added first line, followed by one blank line, that says where it came from and when. Nothing in them was corrected, including where the practice has since been found at fault.
- **Paths are machine-specific.** Paths such as `/home/claude/agent-handbook`, `/home/claude/wt/<name>`, `/home/claude/ext/<name>`, `/home/claude/passes/...` and `/home/claude/wf` are places on the directing session's machine. They do not exist for a session started elsewhere. `STATE.md` says what was at each.
- **The session link is one session's.** The commit and pull-request lines in the briefs carry the link of the directing session that started the workers, not of the worker.
- **The briefs are not the binding rules.** `CLAUDE.md` binds every session; the map (issue 20) holds the Notes every session reads; `library/front/read.html` Section 7 binds any change under `library/`.
