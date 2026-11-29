# How the skills beside wayfinder mean a finished map to be handed to building

Research for issue 79 of `getfatday/agent-handbook`. Reading only. Nothing from the source was installed or run. This file reports what the source says. It does not say whether the handbook's own map should carry building; that is the owner's decision on issue 21.

## Source and how it was read

One source: the clone of `mattpocock/skills` at `/home/claude/ext/pocock-skills`, at commit `bbadaa631c37af594e5a05c9cefacd9956136b18` (2026-11-27, "Merge pull request #1495 from mattpocock/to-tickets-parent-title"), plugin version 1.3.2. Paths below are relative to that clone.

Read in full, directly:

- `skills/engineering/wayfinder/SKILL.md`, `to-spec/SKILL.md`, `to-tickets/SKILL.md`, `implement/SKILL.md`, `implement-spec/SKILL.md`, and the single file in each one's `agents` folder (`agents/openai.yaml`).
- `skills/engineering/ask-matt/SKILL.md` (the repository's router over the skills), `skills/productivity/handoff/SKILL.md`, `skills/engineering/research/SKILL.md`.
- `docs/engineering/wayfinder.md`, `to-spec.md`, `to-tickets.md`, `implement.md`, `implement-spec.md`, `ask-matt.md`.
- `README.md`, `skills/engineering/README.md`, `skills/in-progress/README.md`, `GLOSSARY.md`.

Read in part: `CHANGELOG.md` (lines matched by a search for "wayfind", "implement-spec", "execution", "Notes", and the entries around them); `.agents/invocation.md` and `.agents/writing-docs.md` (the first 40 and 60 lines); `skills/engineering/setup-matt-pocock-skills/issue-tracker-github.md` (lines 1 to 50); `skills/engineering/code-review/SKILL.md` and `tdd/SKILL.md` (only the lines matched by a search for "spec", "ticket", "seam").

Two kinds of file are quoted, and they do not carry the same weight:

- **A `SKILL.md`** is the instruction an agent is given. It is what the skill does.
- **A docs page** (`docs/engineering/*.md`) is the repository's own human-facing page about a skill. `docs/engineering/ask-matt.md` says of the router: "Where the router and a `SKILL.md` disagree, the `SKILL.md` is right." The docs pages report things users are said to have seen ("One user watched...", "One field report describes..."). Those reports are quoted here as what the repository's page says. None was checked against the issue or thread it came from.

## The answer in brief

1. In the skill files, the map hands over nothing by itself. Wayfinder's `SKILL.md` says the map is done when nothing is left to decide and that "it's time to hand off". It names no skill to hand off to, and no artifact that the handoff consists of beyond the destination the effort named for itself.
2. The route is stated only in the router and the docs pages: a cleared map goes to `/to-spec` (which is to "collapse" the map's linked decisions into one spec), then `/to-tickets`, then `/implement` per ticket or `/implement-spec` for the whole spec. Going from a map straight to `/implement` is said to be right "only when the effort turned out genuinely small".
3. None of `to-tickets/SKILL.md`, `implement/SKILL.md`, `implement-spec/SKILL.md` (nor `to-spec/SKILL.md`) contains the word "wayfinder" or "map". No skill file takes a map, its tickets or its Decisions-so-far as a named input.
4. Every one of the five skills is user-invoked, and the repository states that a user-invoked skill can never call another. So each step from map to building is a person typing the next command. No skill starts the next.
5. Carrying execution on the map is permitted by one sentence in wayfinder's `SKILL.md`. No other skill file says anything about work done that way. The repository's own docs page calls the override "a real gap in the skill" and advises keeping implementation in separate sessions.

## The table

`S` marks a quotation from that skill's `SKILL.md`. `D` marks a quotation from its docs page. `R` marks one from `skills/engineering/ask-matt/SKILL.md`. "Not stated" means the files read for that row hold no statement.

| Skill | Input | Output | Skill before | Skill after |
| --- | --- | --- | --- | --- |
| `wayfinder` | S: "User invokes with a loose idea." (chart) and "User invokes with a map (URL or number)." (work through) | S: "the map is done when the way is clear, with nothing left to decide before someone goes and does the thing"; the destination "might be a spec to hand off and iterate on, a decision to lock before planning starts, or a change made in place like a data-structure migration" | S: not stated. D: "say \"hand off to `/wayfinder`\" ([handoff] bridges into a map as well as out of one)" | S: not stated ("it's time to hand off", no skill named). D: "A cleared wayfinder map \| [to-spec], then [to-tickets] and [implement]". R: "merge onto the main flow at **`/to-spec`**" |
| `to-spec` | S: "takes the current conversation context and codebase understanding" | S: "produces a spec"; "publish it to the project issue tracker. Apply the `ready-for-agent` triage label" | S: not stated. D: "Upstream, [grill-with-docs] makes the decisions that this skill only records, and a finished [wayfinder] map joins the chain here." | S: not stated. D: "Downstream, [to-tickets] cuts the spec into tracer-bullet tickets for [implement] to build." |
| `to-tickets` | S: "a plan, spec, or conversation"; "If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments." | S: "a set of **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it"; "publish one issue per ticket"; "Apply the `ready-for-agent` triage label unless instructed otherwise" | S: not stated. D: "Upstream is [to-spec], which hands it a settled spec to slice against." | S: not stated. D: "Downstream is [implement], which builds one ticket per fresh session"; "[implement-spec] is the other way down." |
| `implement` | S: "the work described by the user in the spec or tickets"; "If the user passes a ticket reference, fetch it from the issue tracker and state its title before starting." | S: "Commit your work to the current branch." | S: not stated. D: "[to-tickets], which produces the tickets it consumes" | S: not stated (it calls `tdd` and `code-review` inside the run). D: chain "grill-with-docs → to-spec → to-tickets → implement → code-review → retro" |
| `implement-spec` | S: "You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec." | S: "the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work" | S (description): "Implement the result of /to-spec and /to-tickets in code." | S: not stated. D: chain "grill-with-docs → to-spec → to-tickets → implement-spec → retro" |

The link targets inside the D quotations are shortened to the skill name in square brackets; the pages link each to `https://aihero.dev/skills-<name>`.

## 1. Input, output, and neighbours of each of the three skills

### `to-tickets`

Input. `skills/engineering/to-tickets/SKILL.md`: "Break a plan, spec, or conversation into a set of **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it." And: "Work from whatever is already in the conversation context. If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments."

Output. Same file: "Each slice is sized to fit in a single fresh context window". "Iterate until the user approves the breakdown." Then: "publish one issue per ticket in dependency order (blockers first)... Use the platform's native blocking relationship where it has one... If the source was an existing issue, make each ticket its sub-issue (tracker doc's operation). Apply the `ready-for-agent` triage label unless instructed otherwise; the tickets are agent-grabbable by construction." And: "Do NOT close or modify any parent issue."

Before and after. The `SKILL.md` names no skill before it and none after it. It ends its process with "Work the **frontier**: any ticket whose blockers are all done." without saying who works it or with which skill. `docs/engineering/to-tickets.md` supplies both neighbours: "Upstream is [to-spec], which hands it a settled spec to slice against. Keep both in one context window, with no clear between them. Downstream is [implement], which builds one ticket per fresh session... [implement-spec] is the other way down."

### `implement`

The whole body of `skills/engineering/implement/SKILL.md` is six sentences:

> Implement the work described by the user in the spec or tickets.
> If the user passes a ticket reference, fetch it from the issue tracker and state its title before starting. If the reference is ambiguous, ask.
> Call the Skill tool with "tdd" where possible, at pre-agreed seams.
> Run typechecking regularly, single test files regularly, and the full test suite once at the end.
> Once done, call the Skill tool with "code-review" to review the work.
> Commit your work to the current branch.

Input: "the spec or tickets". Output: a commit on the current branch. It names no skill before it and none after it; the two it names (`tdd`, `code-review`) run inside it.

`docs/engineering/implement.md` adds: "One run covers one ticket." It also says what the skill does not do: "`implement` has no completion step. It ends at the commit and never touches the work item... Close the ticket and reconcile the criteria yourself." And: "It commits straight to the current branch... There is no configuration flag and no PR mode."

### `implement-spec`

Input. `skills/engineering/implement-spec/SKILL.md`, description: "Implement the result of /to-spec and /to-tickets in code." Body: "You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec." And: "The tickets are not a list of steps. They are a **task graph** with blocking relationships between them."

Output. "The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work." Step 8: "If a draft PR exists, mark it ready for review. Otherwise, resolve each ticket the way the issue tracker closes work, and report the integration branch."

Before and after. Its description names `/to-spec` and `/to-tickets` as what came before. This is the only one of the three whose `SKILL.md` names a predecessor. It names no successor. `docs/engineering/implement-spec.md` gives the chain "grill-with-docs → to-spec → to-tickets → implement-spec → retro".

### `to-spec`, which the docs name as the step after a map

`skills/engineering/to-spec/SKILL.md`: "This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know." Step 2: "Sketch out the seams at which you're going to test the feature... Check with the user that these seams match their expectations." Step 3: "Write the spec using the template below, then publish it to the project issue tracker. Apply the `ready-for-agent` triage label - no need for additional triage." The template's sections are Problem Statement, Solution, User Stories ("A LONG, numbered list of user stories"), Implementation Decisions, Testing Decisions, Out of Scope, Further Notes.

Unlike `to-tickets/SKILL.md`, this file has no step that fetches an issue passed as an argument. Its stated input is the conversation.

### The `agents` folders

Each of the five holds one file, `agents/openai.yaml`, with a display name, a short description and `policy: allow_implicit_invocation: false`. None states an input, an output or a neighbouring skill. `.agents/invocation.md` says what the file is: "It holds Codex UI metadata".

## 2. What the map hands over, and whether the three name it as an input

What wayfinder says it hands over. `skills/engineering/wayfinder/SKILL.md`, lines 9 and 13:

> The destination varies per effort, and naming it is the first act of charting: it shapes every ticket. It might be a spec to hand off and iterate on, a decision to lock before planning starts, or a change made in place like a data-structure migration.

> Wayfinder is **planning** by default: each ticket resolves a decision, and the map is done when the way is clear, with nothing left to decide before someone goes and does the thing. The pull to just do the work is usually the signal you've reached the edge of the map and it's time to hand off.

That is all the skill file says about the handoff. It names no receiving skill, no step that performs the handoff, and no session whose work it is. Its last instruction for a ticket (step 5 of "Work through the map") is about the map, not about what follows it. The file also says of the map itself: "The map is an **index**, not a store. It lists the decisions made and points at the tickets that hold their detail; a decision lives in exactly one place, its ticket". And of each ticket: "The answer isn't part of the body; it's recorded on resolution". So at the end the decisions sit in the resolution comments of closed tickets, with one line each on the map.

Whether the three name a map as input. A search of the folders `skills/engineering/to-spec`, `to-tickets`, `implement` and `implement-spec` for "wayfind" and for "map" returned nothing. No `SKILL.md` among them names a wayfinder map, a decision ticket or Decisions-so-far.

The connection is made in three other places:

- `skills/engineering/ask-matt/SKILL.md`: "When the map clears, **it hands off, it doesn't build**: merge onto the main flow at **`/to-spec`**, which collapses the map's linked decisions into a buildable plan, then `/to-tickets` and `/implement` as usual. Looping the map straight into `/implement` skips that collapse and throws the linked detail away, so go straight to `/implement` only when the effort turned out genuinely small."
- `docs/engineering/to-spec.md`: "**I just finished a wayfinder map. What do I feed it?** Give it the main map issue, `/to-spec #<map_issue>`, not the individual decision tickets. [wayfinder] produces decisions spread across a map, not deliverables. `to-spec` collapses them into one document you can build from."
- `docs/engineering/wayfinder.md`: "**The map is cleared. Didn't wayfinder already write the spec and make the tickets? Why do I still need `/to-spec` and `/to-tickets`?** No. Wayfinder's tickets are decision tickets, and by the time the map closes they are all closed too. What is left is a map full of linked decisions, which is not a build plan." The same page, under "It's working if": "The session that finishes the map points you toward a spec, not a pull request." And under "Where it fits": "It rejoins that chain at [to-spec], because a cleared map hands off and does not build."

`docs/engineering/to-tickets.md` and `docs/engineering/implement.md` say the same from their side: "A [wayfinder] map has cleared | [to-spec] first, to collapse the map, then `/to-tickets`", and "That trust is why [wayfinder] merges onto the chain at [to-spec] rather than looping its map straight into `implement`." `docs/engineering/implement-spec.md` does not mention wayfinder.

The labels keep the two kinds of ticket apart. Wayfinder's `SKILL.md`: "`wayfinder:` labels are the only labels a map and its tickets carry, never a triage label like `ready-for-agent`: they are decisions, not implementation work." `to-spec` and `to-tickets` both apply `ready-for-agent`. `GLOSSARY.md` defines the wayfinder unit as "holding a *question* whose resolution is a decision, not a slice of a build to execute. The **decision** qualifier is what keeps it distinct from an implementation ticket".

## 3. Carrying execution on the map

What wayfinder says. `skills/engineering/wayfinder/SKILL.md`, line 13, continuing the passage above:

> An effort can override this in its **Notes**, carrying execution into the map itself, but absent that, produce decisions, not deliverables.

That sentence is the whole of the permission. The file does not say which ticket type would carry execution, how such a ticket is sized, checked or closed, or how the one-ticket-per-session rule applies to it. The one type that acts is bounded the other way: a `task` ticket "is the one type that _does_ rather than decides, and it earns its place by unblocking a decision, not by delivering the destination." `CHANGELOG.md` records the override as part of the skill's design when it was promoted: "**Plan, don't do.** The map produces **decisions, not deliverables**; it's done when nothing is left to decide before someone builds the thing. An effort can override this in its Notes."

What the other skills say about work done that way. `to-spec/SKILL.md`, `to-tickets/SKILL.md`, `implement/SKILL.md` and `implement-spec/SKILL.md` say nothing: none mentions a map.

What the repository's docs page says. `docs/engineering/wayfinder.md`:

> **My agent started writing production code in the middle of a wayfinder session.**
> This is the most-reported failure with this skill, and a real gap in the skill causes it. You can override wayfinder's "plan, don't do" default in the map's **Notes**. But the agent writes the Notes, so the constraint and its exemption live in a file that the constrained agent owns. One user watched an agent write "this map carries execution" into its own Notes. In later sessions the agent read that line back as permission and built on a live server. The skill has no hard stop for "I meant the default." Until it does, read the Notes on any map you did not chart yourself, keep implementation in separate sessions, and treat any `wayfinder:task` that looks like a slice of the build as mis-typed.

The same page: "It plans and does not build... This rule separates a wayfinder ticket from an ordinary implementation [ticket], and it is the rule agents break most often. When the map clears, wayfinder hands off and does not continue into code." And: "Every open ticket reads as a question. Any ticket that reads \"build the X\" is either mis-typed or belongs downstream of the map." And of `task`: "This type goes wrong most often in practice. Agents read it as an implementation step and start to write product code inside the map."

So the skill file permits the override in one sentence, and the repository's page about the skill advises against relying on it. The user report in that page was not traced to its origin.

## 4. Who directs the building, how many sessions, and what happens when the plan changes

### Who directs

A person starts every step. `README.md`: "**User-invoked** skills are reachable only when you type them (e.g. `/grill-me`); their job is to orchestrate... A user-invoked skill may invoke model-invoked skills, but never another user-invoked one." `skills/engineering/README.md` lists `to-spec`, `to-tickets`, `implement`, `implement-spec` and `wayfinder` under "User-invoked", and each one's `SKILL.md` carries `disable-model-invocation: true`. `docs/engineering/implement.md`: "Wherever [ask-matt] or [to-tickets] says \"then `/implement` per ticket\", that is an instruction to you, not something the agent will do unprompted."

Between tickets and building, the person is the dispatcher unless `implement-spec` is used. `docs/engineering/to-tickets.md`: "`to-tickets` produces the artifact; running it (one session at a time, or a fleet) is your job, not the skill's." And: "The skill stops at the artifact, and there is no auto-dispatch mode. Dispatch is manual: look at the board, count the tickets with no open blockers, and open that many agent sessions." `docs/engineering/implement-spec.md`: "With `implement` you are the dispatcher: one [session] per ticket, clearing in between, and keeping track yourself of which tickets are unblocked. `implement-spec` hands that job to one orchestrating session. The price is that you no longer read each ticket's work as it lands; you review the integration branch at the end."

For work with no person present, the same page points outside the skills: "`implement-spec` puts an agent in charge of orchestration inside one harness session, which needs no infrastructure and lets you watch and steer. For work that is truly [AFK], a deterministic loop ([Sandcastle], a shell script, a CI job) is faster, cheaper, and more reliable, because no agent makes the orchestration decisions."

On the map itself, wayfinder's `SKILL.md` names "the dev driving the map" as the one tickets are assigned to, and says of choosing work: "without one, you pick the next decision, not the user."

### How many sessions or subagents

- `to-spec` and `to-tickets`: one session, the same one. `skills/engineering/ask-matt/SKILL.md`: "Keep steps 1–3 in **one unbroken context window** (don't compact or clear until after `/to-tickets`) so the grilling, spec, and tickets all build on the same thinking. Each `/implement` then starts fresh, working from the ticket." That sentence is written for the main flow, where the deciding happened in that same window. No file says how it applies when the deciding happened over many sessions on a map.
- `implement`: one ticket per session. `skills/engineering/ask-matt/SKILL.md`: "**`/implement`** per ticket, **`/clear`ing context between each one**". `docs/engineering/implement.md`: "Not with `/implement`: one invocation, one ticket." The same page warns against several side by side in one checkout: "The sessions share one working directory, one index, and one HEAD."
- `implement-spec`: one orchestrating session and a subagent per ticket. `skills/engineering/implement-spec/SKILL.md`: "Start every subagent with a fresh context window." "**Implementer subagents** should be run in the background where possible for maximum concurrency." Step 2 allows one optional "**exploration subagent**". Step 4: "Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch." Step 5: "Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**." Step 6: "If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets." Step 7: "Once all tickets are complete, call the Skill tool with `code-review` on the integration branch. Fix all issues raised by the code review in a single fresh **implementer subagent**." The number running at once is set by the frontier; the file gives no upper limit.
- `wayfinder`, for comparison: "**never resolve more than one ticket per session**, with the exception of research tickets", and "The user may run unblocked tickets in parallel".

### Who checks the building

Inside the run, by the builder's own session. `implement/SKILL.md`: "Once done, call the Skill tool with \"code-review\" to review the work." `docs/engineering/implement.md` records the objection: "some people do not want the review inside the run at all, because an agent reviewing the code it just wrote is biased toward its own solution. Running [code-review] in a fresh session against a fixed point is a valid alternative." `docs/engineering/implement-spec.md`: "The run's output is a draft that the review completes, not something to ship on its own."

### When the plan changes during building

The three `SKILL.md` files state nothing for this case. None has a step for a ticket that turns out wrong, a spec that turns out wrong, or a return to planning.

The docs pages say this much:

- `docs/engineering/implement.md`: "It never reopens the plan. There is no interview, no clarifying round, no proposal of a different approach. Whatever was settled upstream is the input". And: "It does not re-validate the shape of what it was handed, so a badly-structured map or a horizontally-layered ticket gets built as written."
- `docs/engineering/to-spec.md`: "The spec is the destination and the decisions that fix it. The [tickets] are the steps that get there. If you change direction, delete the unfinished tickets and keep the spec." And: "**Do I keep the spec frozen once tickets start, or let the agent rewrite it?** Nothing keeps it in sync. In practice it is a snapshot of what you knew at that moment, and it goes out of date the first time implementation teaches you something. Treat it as disposable after the work ships. Your `GLOSSARY.md` and ADRs are the files meant to last."
- `docs/engineering/implement-spec.md`, on two parallel tickets that collide: "either add a blocking edge between them so they run one after the other, or have the exploration notes fix the exact names each ticket adds." On the tracker during a run: "The tracker is the right source for the starting graph but a stale one mid-run. Tell the orchestrator to track which tickets have merged into the integration branch itself".
- After a build, `skills/engineering/ask-matt/SKILL.md` names `/retro`, which "suggests changes to the agent's **environment**, not the code".

Wayfinder covers a change of plan only while planning. `SKILL.md`, step 5: "If the decision invalidates other parts of the map, update or delete those tickets." `docs/engineering/wayfinder.md`: "**A decision I already closed turned out to be wrong. Do I edit the old ticket or make a new one?** There is no official guidance, and the agent's default is unhelpful."

## 5. Steps between a finished map and building that no file states

Each line below is a step or rule that was looked for in the files listed at the top and not found.

1. **Who declares the map finished, and by what check.** Wayfinder says the map is done "when the way is clear" and "no tickets remain". No file says who judges that, or what is done with patches still under "Not yet specified" at that moment.
2. **A handoff step inside wayfinder.** The `SKILL.md` says "it's time to hand off" and names no skill, no artifact and no session for it. The docs page expects that "The session that finishes the map points you toward a spec"; the `SKILL.md` has no instruction that makes it do so.
3. **How `to-spec` reads a map.** The docs say `/to-spec #<map_issue>`. `to-spec/SKILL.md` takes "the current conversation context" and has no step for fetching an issue passed to it, and none for opening the closed tickets or their resolution comments. The map is "an index, not a store", so the decisions are not in the map body. How the "collapse" reaches them is not stated in any file.
4. **Whether research files and prototypes reach the spec.** Research findings sit on `research/<name>` branches that are "never merged"; prototypes are linked from tickets. `to-spec/SKILL.md` mentions a prototype's snippet as something that may be inlined. No file says how the spec session finds either from a map.
5. **How a map's worth of decisions fits one window.** The main flow keeps deciding, spec and tickets in "one unbroken context window". A map exists because the effort is "more than one agent session can hold". No file says how the spec session takes in a whole map, or what to do if it cannot. `docs/engineering/to-spec.md` reports a related fault with no fix beyond staying in one window: "A tracker issue may not return a very large spec in full, and there is no local copy to use instead."
6. **What becomes of the map issue.** Whether the map is closed, whether the spec is its sub-issue or links to it, and whether the implementation tickets sit under the spec or the map. `to-tickets/SKILL.md` says only "If the source was an existing issue, make each ticket its sub-issue" and "Do NOT close or modify any parent issue."
7. **The handoff when the destination is not a spec.** Wayfinder allows a destination that is "a decision to lock before planning starts" or "a change made in place like a data-structure migration". The docs route every cleared map to `to-spec`. No file states the handoff for the other two.
8. **The handoff when the work is not code.** Wayfinder says "The map is domain-agnostic: engineering work, course content, whatever fits the shape." The building skills are written for code: `implement-spec` is "in code", `implement` says "Run typechecking regularly", both call `tdd`. `docs/engineering/to-spec.md` says of its template, for a refactor or module boundary: "Less well, and this is a known limitation." No file gives a building path for a map whose destination is not code.
9. **A map that carries execution.** Beyond the one permitting sentence: which ticket type holds a build slice, whether the one-ticket-per-session rule holds, whether `implement`, `tdd` or `code-review` are used, who checks the result, and how such tickets are told apart from decision tickets when labels are limited to `wayfinder:<type>`. Nothing in any of the three building skills refers to it.
10. **What "genuinely small" means.** The router allows map straight to `/implement` "only when the effort turned out genuinely small". No measure is given.
11. **The seam check after a map.** `to-spec` checks test seams with the user (step 2). Whether a map is expected to have settled them already is not stated.
12. **The way back from building to the map.** No file says what is done when building shows a closed decision to be wrong after the map has cleared: reopen the map, chart a new one, or edit the spec. The nearest statements are "delete the unfinished tickets and keep the spec" and, for a closed decision during planning, "There is no official guidance".
13. **Who directs building after a map.** The files give the person as dispatcher (`implement`) or one orchestrating session (`implement-spec`). No file relates either to "the dev driving the map", or says whether sessions that resolved map tickets take any part in building.
14. **Closing the build tickets.** `implement` "never touches the work item"; the docs tell the person to close it. `implement-spec` resolves tickets itself. No file states a check, outside the building session, that a ticket's acceptance criteria were met. `docs/engineering/to-tickets.md` says of the criteria: "The template asks for criteria and says nothing about whether they can fail".

## Looked for and not found

- Any mention of wayfinder, a map or a decision ticket in the `SKILL.md` or `agents` folder of `to-spec`, `to-tickets`, `implement`, `implement-spec`.
- Any mention of wayfinder in `docs/engineering/implement-spec.md`.
- A statement in `skills/productivity/handoff/SKILL.md` about maps. `docs/engineering/wayfinder.md` says handoff "bridges into a map as well as out of one"; the handoff skill file itself does not mention maps.
- An upper limit on concurrent subagents in `implement-spec`.
- Any worked example, in the files read, of a map that carried execution by design and how it was run.

## Not read, not verified

- `docs/productivity/handoff.md`, `docs/engineering/code-review.md`, `tdd.md`, `retro.md` and the other docs pages not listed at the top. `skills/engineering/code-review/SKILL.md`, `tdd/SKILL.md`, `retro/SKILL.md` and `setup-matt-pocock-skills/SKILL.md` were not read in full. `skills/engineering/ask-matt/PHASE-BOUNDARIES.md` was not read.
- `CHANGELOG.md` beyond the matched lines; the pull requests and issues it and the docs pages cite (for example issues 513, 518, 554, 576, 625 of `mattpocock/skills`); the git history of the skill files.
- The skills under `skills/in-progress/` (`software-factory`, `chief-of-staff`, `claude-handoff`, `loop-me`). The repository calls them "Beta" and says they "can change or disappear without warning". They may bear on who directs building; only their one-line descriptions were read.
- The published pages at `aihero.dev`, the linked "AI coding dictionary", and Sandcastle. No web page was fetched.
- Every user report quoted from a docs page. Each is the repository's account; none was traced.
- Nothing was run. How an agent actually behaves when given `/to-spec` with a map issue was not observed.
- The clone is one commit, dated two days before this reading. Whether the installed copies of these skills that produced the handbook's map match it was not checked.
