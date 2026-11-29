# What the worker hosts offer for running several tickets as one workflow, and for an agent that directs other sessions

Research for the ticket "What do the worker hosts offer for running several tickets as one workflow, and for an agent that directs other sessions?" (issue 28 of `getfatday/agent-handbook`, map issue 20). Written 2026-11-29 (UTC) by one worker session; that session was stopped before it resolved the ticket. A second worker session restarted the work on 2026-11-28 by its own clock (the two sessions' dates disagree; neither was checked against an outside clock), treated this file as an unverified draft, and checked its claims against the sources again. Section 12 says what the second session checked, kept, corrected and added.

Status: reading only. No offering below was started, configured or run. Every statement about how a host behaves is a statement about what its documentation or repository says. The only things seen first-hand are listed in Section 3. Product terms such as "subagent", "lead", "coordinator" and "orchestrate" are the hosts' own words and are kept so the sources can be found; they are not proposed for the library, whose glossary lists several of them as avoid-words.

## 1. The answer in brief

1. The host these worker sessions run on (Claude Code, here as a cloud session) documents five ways to run work in parallel and three ways to start work without a person present. Two of them match the owner's two wishes closely:
   - **"A dynamic workflow instead of one ticket at a time"** is, in the host's words, a *dynamic workflow*: a script, written by the session, that a runtime executes and that starts many workers inside one session, each with its own context. It is the one offering whose plan is held by a program and not by a model's turn-by-turn judgment (D2).
   - **"An agent that directs other sessions"** is, in the host's words, a *project*: one long conversation in which the model starts one cloud session per task, each on its own branch with its own pull request, and tracks them (D4).
2. For a party outside the session, the two differ sharply in what is left behind. A workflow run's record (script, per-worker results, worker transcripts) is stored under the session that ran it. A project's worker sessions cannot be shared at all: the documentation says a project "belongs to one user" and its transcripts lack the share option. In both cases what reaches the tracker is only what the workers push or post to GitHub.
3. No offering read here limits parallel writers by a lock on the shared record. Writers are kept apart by giving each its own copy (git worktree locally, own clone and branch in the cloud). The one offering that lets several workers write to one checkout (agent teams) tells the user to partition files by hand. A second-order point for this map: the tracker's map issue is a shared record with several writers and none of these mechanisms covers it.
4. Every limit on how many workers a model-held plan starts is described as advice, not a cap, except the runtime caps on a workflow (16 at once by default, 1,000 per run), the session cap on subagents (20 at once by default, and documented as not enforced while the "ultracode" setting is on), and the daily and hourly caps on new cloud sessions (200 new project threads a day; 100 scheduled runs an hour).
5. Patterns that keep the checker apart from the worker do exist in shipped form, in four places: a managed review service that runs outside the session and reads its instructions from the base branch (D10); a merge check that blocks only when GitHub is told to require it (D11); a CI action that restores its own configuration from the base branch before it runs (A3); and, in a different product, a runtime rule that picks any stage participant except the one who did the work (P2). **None of the sources read gives a measured result for any of them.** "Tested" could be supported only in the weak sense "documented and shipped by the vendor"; for the last, seven test files exist by name and were not opened. The two managed ones are documented as for Team and Enterprise plans only.
6. The in-session checking patterns (a workflow whose later agents attack the findings of earlier ones; an agent team told to disprove each other) use the same model, the same session's permissions, and a plan written by the session being checked. They separate contexts, not parties. In the map's terms they do not make a checker that is independent of the worker or of the party that directs.

## 2. Sources and how each was read

Three ways of reading are distinguished, and every claim below carries the id of its source.

- **Direct**: the file was cloned or fetched as raw text and read by me, in full or in the stated part.
- **Fetch tool**: the page was requested through this session's web-fetch tool. That tool is documented to pass the page to a small model and return that model's answer, so in principle everything from it is a model-written extract. In practice the tool returned what appears to be each page's own Markdown source, headings and tables included, for the pages marked "apparent full text"; for two pages it returned a summary with quoted sentences. I could not compare any of it with the origin: `curl` to `code.claude.com` was refused by the session's proxy (HTTP 403 on CONNECT). Treat "apparent full text" as probably the page and not certainly the page.
- **Search**: a statement in search results only. Not used for any claim.

Host documentation, `code.claude.com/docs/en/…`, all through the fetch tool on 2026-11-29:

| Id | Page | Read |
|---|---|---|
| D1 | `agents` ("Run agents in parallel") | apparent full text |
| D2 | `workflows` ("Orchestrate subagents at scale with dynamic workflows") | apparent full text |
| D3 | `sub-agents` ("Create custom subagents") | first 100,000 of 116,349 characters: model-written extract of quoted sentences on six named points (context, nesting, isolation, limits, transcripts, working directory), nothing else from that part; the last 16,349 characters: apparent full text |
| D4 | `claude-projects` ("Let Claude coordinate ongoing work with Projects") | apparent full text was returned (60 KB, 509 lines); both sessions read the heading list and the lines matching a search for limits, sharing, branches, pull requests, review, approval and coordination (about 120 and about 35 lines). The rest was not read |
| D5 | `agent-view` ("Manage multiple agents with agent view") | first 100,000 of 138,141 characters: model-written extract of quoted sentences on six named points (status, supervisor, isolation, storage, limits, JSON output); the last 38,141 characters (Limitations, related pages, version history): apparent full text |
| D6 | `claude-code-on-the-web` ("Use Claude Code in the cloud") | apparent full text |
| D7 | `agent-teams` ("Orchestrate teams of Claude Code sessions") | apparent full text |
| D8 | `routines` ("Automate work with scheduled tasks") | apparent full text |
| D9 | `share-sessions` ("Share a cloud or Remote Control session") | apparent full text |
| D10 | `code-review` ("Code Review") | apparent full text |
| D11 | `claude-ship` ("Claude Ship") | apparent full text |
| D12 | `cross-session-messaging` ("Message your other Claude Code sessions") | apparent full text (second session only) |
| D0 | `llms.txt` (the documentation index) | model-written list of page titles and one-line descriptions; used only to find pages |

Repositories, cloned shallow under `/home/claude/ext/worker-hosts/` and read directly:

| Id | Repository at commit | Read |
|---|---|---|
| C1 | `anthropics/claude-code` at `0853251`, `CHANGELOG.md` | by search only: search strings, matching lines only (used to corroborate that features named in D1 to D7 exist in the shipped program; top entry is version 2.1.332) |
| A1 | `anthropics/claude-code-action` at `4411a9e`, `docs/capabilities-and-limitations.md` | lines 12 to 30 |
| A2 | same, `docs/custom-automations.md`, `docs/migration-guide.md`, `docs/usage.md`, `docs/configuration.md` | only lines matching a search for tracking comments, progress, turn limits, branch prefix, full output |
| A3 | same, `docs/security.md` | lines 50 to 68, plus lines matching a search for full output |
| K1 | `anthropics/claude-cookbooks` at `8ad5de6`, `patterns/agents/README.md` | first 20 lines |
| K2 | same, `patterns/agents/evaluator_optimizer.ipynb`, `orchestrator_workers.ipynb` | the first 1,500 characters of the Markdown cells of each; no code cell read |
| P1 | `paperclipai/paperclip` at `629281b`, `README.md` | about the first 200 lines, markup stripped |
| P2 | same, `docs/guides/execution-policy.md` (286 lines) | lines 1 to 75, 140 to 156, 276 to 286 |
| P3 | same, `docs/guides/agent-developer/task-workflow.md`, `heartbeat-protocol.md`, `how-agents-work.md` | only lines matching a search for checkout, conflict, audit |
| P4 | same, file list of the repository (`git ls-files`) | file names only: `server/src/services/issue-execution-policy.ts` and seven files whose names contain `execution-policy` and end in `.test.ts` exist (three under `server/src/__tests__/`, one under `server/src/services/`, two under `server/src/services/native-runtime/`, one under `ui/src/lib/`). None opened, none run |
| G1 | `github/docs` at branch `main` (`6dd875c` by `git ls-remote`, as the first session recorded; the copies on disk are loose files with no git data, so the second session could not confirm the commit), `data/reusables/actions/jobs/section-using-concurrency.md` | first paragraph |
| G2 | same, `content/actions/reference/limits.md` | three table rows found by search |
| W1 | `mattpocock/skills` as cloned at `/home/claude/ext/pocock-skills`, `skills/engineering/wayfinder/SKILL.md` and `research/SKILL.md` | full |

`anthropics/claude-agent-sdk-typescript` was cloned and not read.

## 3. What was seen first-hand in this session

These are observations of two sessions, not documentation. The second session saw O1, O2, O3 and O5 again in its own instructions, tool list and binary, and saw the `code.claude.com` half of O4 again (`curl` refused with 403 on CONNECT); it did not test `docs.claude.com` or `raw.githubusercontent.com`.

| Id | Observation |
|---|---|
| O1 | This session is itself a worker started by another session: its instructions say its report reaches "the agent that spawned you" only through a hand-back tool, and that plain text at the end is not delivered. So the party that started it receives one report, not the steps. This agrees with D3 and D4. |
| O2 | The session's tool list includes a tool that creates a scheduled task ("each firing starts a FRESH SESSION in this environment, never this conversation"; minimum interval "normally hourly"), tools to list, change, delete and fire such tasks, and a tool that sends a message back into this same session after a delay. D8 says the `/schedule` command is not available inside a cloud session; the tools above exist in one anyway. Whether a worker session may create scheduled tasks under the owner's account is therefore not answered by D8 alone. None was called. |
| O3 | The commit trailer this session is told to use carries a session address of the form `https://claude.ai/code/session_…`, the same form D6 and D8 give for a cloud session. |
| O4 | `curl` to `code.claude.com` and `docs.claude.com` was refused by the proxy (403); `raw.githubusercontent.com` and `git clone` from `github.com` were allowed. |
| O5 | The installed program reports version 2.1.332, the same as the top entry of C1. This was the host's own binary asked for its version, not a program from a source being read. |

## 4. Which hosts are meant

The map's notes name the worker sessions as Claude Code sessions and the tracker as GitHub. This file therefore covers: Claude Code (Section 5), GitHub Actions with the vendor's action as a second place a session can run (Section 6), and Paperclip (Section 7). Paperclip is included because the owner's stored notes, read from the session's memory and not from the repository, name it as something he uses for other work; nothing in the repository or on the map says it is in use for this effort. Other hosts (OpenAI Codex, GitHub's own coding agent, Cursor, Linear's agent features) were not read.

## 5. Claude Code: each offering

For each: what it is, who holds the plan, what keeps parallel writers apart, documented limits and status, and **what a party outside the session can see of the run afterwards**. "Outside party" here means anyone who is not the account that ran the session: the map's coordinator when it is not that account, a second checker, or a stranger.

### 5.1 Subagents (workers inside one session)

- **What.** A worker the session starts for a side task; it "runs in its own context window" and "returns only the summary" (D3). By default one can start its own, "up to three layers below the main conversation" (D3; C1 has the changelog line for depth 3).
- **Who holds the plan.** The session's model, turn by turn (D2 table).
- **Parallel writers.** A subagent starts in the parent's working directory. Setting `isolation: worktree` runs it in a temporary git worktree, "an isolated copy of the repository" (D3). Without that setting nothing documented keeps two subagents from writing the same file.
- **Limits.** 20 running at once by default, after which another start fails; "no limit on the total number" over a session (D3). With the "ultracode" setting on, this limit "isn't enforced for the subagents Claude spawns with the Agent tool" (D2). In cloud sessions "subagents work the same way they do locally" (D6).
- **Packaged form.** `/batch` is a skill that "has Claude split one large change into 5 to 30 worktree-isolated subagents"; D1 calls it a packaged use of subagents and worktrees, not a separate way to coordinate. Its own page was not read.
- **Record.** One transcript file per subagent under the session's own directory, `~/.claude/projects/{project}/{sessionId}/subagents/agent-{agentId}.jsonl`, deleted after a retention period, "30 days by default" (D3). When a cloud session's machine is reclaimed, running subagents are lost and the session is told which stopped (D6).
- **What an outside party can see afterwards.** Nothing directly: the transcripts are files on the machine that ran the session. Through a shared cloud session (5.6) a reader sees the parent conversation with its tool calls and results (D9); whether a subagent's own transcript is shown to that reader is **not stated** in D9, D3 or D6 as read. One changelog line in C1 says nested background subagent results are saved in the parent subagent's transcript "so resumed subagents keep them and shared transcripts show the delivery"; that is a hint that some subagent results appear in a shared transcript, not a statement of what a reader sees.

### 5.2 Dynamic workflows (a script that starts many workers)

- **What.** "A JavaScript script that orchestrates many subagents at once. Claude writes the script for the task you describe, and a runtime executes it in the background" (D2). The script has three calls: one worker, one worker per item of a list, several at once.
- **Who holds the plan.** "The script" (D2 table). This is the only offering of the five for which the documentation says so. Because of that the plan can be read before it runs ("View raw script"), saved, rerun and diffed (D2).
- **Parallel writers.** Not automatic. D2's example prompt asks for "each file in its own isolated copy"; C1 has a changelog line about workflow agents started with `isolation: "worktree"`. So isolation is something the script asks for per worker.
- **Limits** (D2 table "Behavior and limits"): up to 16 workers at once by default, settable from 1 to 256; 1,000 workers per run; 4,096 items per list call; "no mid-run user input", and "for sign-off between stages, run each stage as its own workflow"; the script has no file or shell access of its own. A size setting ("small", "medium", "large") is "advice, not a cap". A run draws on the same plan limits as any session.
- **Where it can start.** Command line, desktop app, IDE, non-interactive mode and the SDK (D2). The trigger word does **not** start a workflow from a non-interactive prompt, a scheduled task prompt, or "a webhook payload or pull request comment relayed into the conversation" (D2); in those cases the launch goes through the session's ordinary permission rules.
- **Without being asked.** A setting ("ultracode") makes the session plan a workflow "for each substantive task" without waiting to be asked; it also removes the large-run warning, the subagent limit of 5.1, and, in the mode where a classifier model decides, the first-launch approval (D2). A warning shown when a run schedules more than 25 workers or a projected 1.5 million tokens "is advisory: it doesn't pause or limit the run" (D2).
- **Status.** Described as available on all paid plans; no "preview" label on the page; on the Pro plan it is switched on in a settings screen (D2).
- **Record.** "Every run writes its script to a file under your session's directory in `~/.claude/projects/`" (D2). The runtime keeps each worker's result, which is what makes a run resumable in the same session; in a cloud session the results are also saved "with the session's conversation history, which survives when the session's VM is reclaimed" (D2). A progress view lists phases, each worker's prompt, recent tool calls and result (D2). A saved script lives in `.claude/workflows/` in the repository, "shared with everyone who clones the repo", or in the user's home directory (D2).
- **What an outside party can see afterwards.** If the script was saved to the repository and committed: the plan, as a file, with history. Of the run itself: nothing outside the session, except what its workers pushed or posted. The page describes the progress view only for the person in the session; whether a reader of a shared session can open it is **not stated**. A committed script shows what was meant to run, not what ran.
- **Checking inside a workflow.** D2 says a workflow "can have independent agents adversarially review each other's findings before they're reported". The bundled research workflow "votes on each claim" and lists a claim as "unverified" when the checking agents could not check it "instead of counting it as refuted" (D2). No figure for how often this catches a wrong claim is given on the page.

### 5.3 Agent teams (several sessions with one lead)

- **What.** One session is the lead; others ("teammates") are separate instances that share a task list and message each other directly (D7).
- **Status.** "Experimental and disabled by default" (D1, D7). Not started in non-interactive mode or the SDK (D7). Can be switched on in a cloud session by an environment variable (D6).
- **Who holds the plan.** The lead's model, turn by turn (D2 table). "Lead is fixed" for the session's life; "no nested teams" (D7).
- **Parallel writers.** No isolation: "Agent teams don't isolate teammates in worktrees" (D1); "Two teammates editing the same file leads to overwrites" (D7). The only lock documented is on claiming a task: "Task claiming uses file locking" (D7).
- **Limits.** "No hard limit on the number of teammates"; the page suggests 3 to 5 (D7). Known faults listed by the vendor: task status "can lag", teammates not restored on resume, the lead may decide the team is finished early (D7).
- **Gates.** Three hook events (`TeammateIdle`, `TaskCreated`, `TaskCompleted`) can run a command that refuses the step by exit code 2 (D7; C1 names two of them). A plan-approval step exists, but by default "Claude Code approves the plan as soon as the request arrives, without the lead reviewing it" (D7).
- **Record.** Mailboxes and team configuration under `~/.claude/teams/…`, removed when the session ends; the task list under `~/.claude/tasks/…` stays until cleanup (D7).
- **What an outside party can see afterwards.** Nothing outside the machine, beyond what teammates pushed or posted.

### 5.4 Agent view and background sessions (many local sessions, one screen)

- **What.** A screen that starts and lists sessions which keep running with no terminal attached; a separate supervisor process runs them (D5). Research preview (D1, D5).
- **Who holds the plan.** The person: "You hand off independent tasks and check back later" (D1). Sessions "report results only to you" (D1). So the screen is a list of sessions with their state for a person. A program can read the same list: `claude agents --json` "is the supported way to read session state from outside Claude Code, for example from a status bar, a scheduler, or another Claude session that supervises background work" (D5, extract), and a session can be started from a shell with `claude --bg` (D5, extract). So a session on the same machine can start and poll others, though the page describes no directing agent.
- **Parallel writers.** Before editing, a session is moved "into an isolated git worktree under `.claude/worktrees/`"; outside a git repository sessions "aren't isolated from each other" (D5).
- **Limits.** The Limitations section gives no cap on the number of sessions; it says each draws on the subscription like an interactive session, that sessions "run on your machine" and "stop if the machine shuts down" (D5). An idle session unattached for about an hour has its process stopped and its conversation kept on disk (D5, extract).
- **Record and outside view.** The transcript "stays on your local machine" (D5). For an outside party: nothing of the session itself. The page's version history (entry for v2.1.198) says a background session that worked in its own worktree "commits, pushes its own isolated branch, never `main` or `master`, and opens a draft pull request when it finishes instead of asking first" (D5); I did not find or look for the same statement in the body of the page. If that holds, an outside party sees a branch and a draft pull request.

**Cross-session messaging** (D12, read by the second session). One session's model can list the account holder's other sessions and send one of them plain text: on the same machine over a per-session socket, to another machine or a cloud session through the vendor's servers (the sender must be connected to Remote Control to find them). What the page says that bears on an agent directing sessions:

- The receiver is told the message "came from another session, not from you". It "never counts as your consent", cannot answer a permission prompt, and the receiver is instructed never to change permission settings, `CLAUDE.md` or other configuration because another session asked. The sender is "instructed never to ask another session for an action that was denied or blocked in its own session". The first is described as what the program does; the two instructions are instructions to a model.
- A receiving session can be set to accept, hold or refuse such messages (`crossSessionInbound`); with no setting, a session that skips permission prompts holds every message for the person unless the sender skips them too.
- A non-interactive session can receive messages and appears in the list; a script or hook can post into its own session's socket.
- Limits: plain text only; about a million characters per message on one machine; repeated messages are rate-limited per sender and at most 50 are queued, "a message loop between two sessions therefore stops on its own".
- Record: a one-line preview that "stays in the conversation" of the receiver, with the full text in its transcript view. **What an outside party can see afterwards:** nothing unless the receiving session is a cloud session that is shared (5.6); whether a shared session shows these messages is not stated in D9 or D12.

### 5.5 Projects (a conversation that starts and tracks cloud sessions)

- **What.** "One long-running session where Claude acts as coordinator. It takes what you send, decides what becomes a thread, and keeps track of every thread it started. It sees what threads report back, not every step they take." Each thread is "a separate session with its own context window that does one piece of work and reports back" (D4). This is the documented form of an agent directing other sessions, and it directs them as black boxes.
- **Status.** "Public beta on Pro and Max plans"; "not offered on Team or Enterprise plans yet"; rolling out gradually (D4).
- **Parallel writers.** "A cloud thread works on its own branch and opens a pull request when the work calls for one"; each "clones its repositories into its own cloud sandbox" (D4).
- **Limits.** "There's no fixed number; Claude starts as many as the work calls for, and a limit you ask for is a preference rather than a cap. The enforced limit is 200 new threads per day across your projects" (D4). Instructions given to the coordinator "are instructions Claude keeps to, not enforced settings" (D4). Cloud threads "don't read permission rules from a repository's `.claude/settings.json`"; an approval a thread needs must be given inside that thread, and telling the coordinator to go ahead "doesn't reach it" (D4).
- **Record.** An overview pane sorts threads by state (ready for review, waiting on you, landing, resolved); tabs list files produced, pull requests opened and scheduled work (D4). A thread watches its own pull request and pushes fixes when checks fail (D4, D6).
- **What an outside party can see afterwards.** Only the branches and pull requests on GitHub. "A project belongs to one user. You can't share a project or its threads with another user, and thread transcripts don't have the share option other cloud sessions have" (D4). Deleting a project removes its threads; branches and pull requests "aren't affected" (D4).

### 5.6 A single cloud session, and several started by hand

- **What.** A session on a vendor-managed virtual machine, one per session (D6). Several can be started at once from a terminal, each independent (D6). A follow-up message can be queued into a running one from any signed-in machine, including from a script (D6).
- **Parallel writers.** Separate machines and clones. Git credentials stay outside the machine; a proxy attaches them (D6).
- **Limits.** Shares the account's rate limits; sessions stop after a period of inactivity and the machine is reclaimed, with conversation history restored on reopening and background work not (D6).
- **Record.** The conversation, a diff view against the base branch, and the branch or pull request (D6).
- **What an outside party can see afterwards.** If the account holder shares it: "the conversation so far, with Claude's tool calls and their results", including file contents read or written, commands and their output, and any credential that appeared (D9). On Pro and Max the choices are Private or Public, where Public means "anyone who has the link and is signed in to claude.ai"; on Team and Enterprise, Private or Team (D9). The view is not live but shows later messages on reload (D9). The link keeps working after the session is archived, and stops for good if the session is deleted (D9); deleting "permanently removes the session and its data" (D6). So the record exists at the account holder's choice and for as long as that account keeps it. Nothing read says the record cannot be changed or removed by the account that ran the session.

### 5.7 Scheduled tasks in the cloud (formerly "routines")

- **What.** A saved prompt, repositories and connectors, started by a schedule, by an HTTP call with the task's own token, or by a GitHub event (pull request, release or issue events) (D8). Each run is "a full Claude Code cloud session", a new one each time; "two PR updates produce two independent sessions" (D8).
- **Status.** Research preview (D8).
- **Limits.** Schedules more often than hourly are rejected; 100 scheduled runs an hour per account; 30 manual or API starts an hour per task (D8). GitHub events have hourly caps and "events beyond the limit are dropped" (D8).
- **Whose hands.** "Scheduled tasks belong to your individual claude.ai account. They are not shared with teammates"; what a run does on GitHub "appears as you" (D8). A run starts in the mode where a classifier model allows or blocks actions; it can still stop and wait for a person (D8). Pushes go to a `claude/` branch "unless your prompt directs" otherwise, and GitHub rules apply to the connected access, "so a rule that access can bypass doesn't block a run's push" (D8).
- **What the saved prompt can stand for.** "The trigger attests only that the prompt was stored ahead of time by an authorized session on your account. The fired prompt is therefore not live user input and can't act as approval or consent for actions during the run" (D8). Text sent with an API start arrives wrapped and labelled as untrusted data (D8).
- **Record.** A History list per task. Its statuses "say how the session ended, not whether Claude completed the work your prompt describes, so open the run and read its transcript" (D8). An API start returns the new session's address (D8). From a terminal, the account holder can ask for a task's recent runs and have a run's log read back, "including tool errors, permission denials, and the final result" (D8). In a project (5.5) a run "can continue a thread rather than start a new session" (D8).
- **What an outside party can see afterwards.** The list and the runs belong to one account. A run "works like any other session" (D8), which suggests it can be shared as in 5.6, but D8 names only rename, archive and delete; sharing a run is **not stated**. Otherwise: what the run pushed or posted to GitHub, under the account holder's name.

Two local schedulers (a desktop one and an in-session loop) are named in D8 and D0 and were **not read**.

### 5.8 Non-interactive mode and the SDK

Named in D0 and referred to throughout D2 and D7 as the way a program starts a session. The pages were **not read**. What D2 and D7 say about it in passing: a workflow can start there under the ordinary permission rules; agent teams do not start there; a run there does not pause for a usage limit, the affected worker fails instead.

### 5.9 Summary table

| Offering | Plan held by | Writers kept apart by | Hard limits read | Status | Outside party sees afterwards |
|---|---|---|---|---|---|
| Subagents | the session's model | optional worktree per worker | 20 at once; 3 levels | shipped | nothing directly; via a shared session, the parent conversation (subagent transcript: not stated) |
| Dynamic workflow | a script | per-worker isolation if the script asks | 16 at once (1 to 256); 1,000 per run | shipped, paid plans | the script if committed; of the run, only what workers pushed or posted |
| Agent team | the lead's model | nothing; partition by hand | none | experimental, off | nothing beyond pushes and posts |
| Agent view | the person (a program can read the list) | worktree per session | none on session count | research preview | nothing of the session; a branch and draft pull request if the version-history entry holds |
| Cross-session messages | each session's model | not applicable | 50 queued; about a million characters | shipped | nothing unless the receiver is a shared cloud session (not stated) |
| Project | a coordinating conversation | own clone, branch and pull request per thread | 200 new threads a day | public beta, Pro and Max only | branches and pull requests only; threads cannot be shared |
| Cloud sessions by hand | the person or a script | own machine and clone | account rate limits | shipped | the whole conversation with tool calls, if and while the account holder shares it |
| Cloud scheduled task | a saved prompt and a trigger | new session per run | hourly at most; 100 runs an hour | research preview | pushes and posts; sharing of a run not stated |

## 6. GitHub Actions as a place a session runs

- **Native means.** A workflow file is a pipeline definition held in the repository. A `concurrency` group ensures "only a single job or workflow using the same concurrency group will run at a time" (G1). A job matrix can make at most 256 jobs per run (G2). These are the only limits on parallel work read here that are enforced by a party the session does not control, provided the session's token cannot change the workflow file (see the map's decision on what GitHub can hold).
- **The vendor's action** (A1 to A3) runs the same program on a CI runner. As documented it "cannot submit formal GitHub PR reviews", "cannot approve pull requests", and by default can push only to the branch it was set up on (A1). On a pull request it "restores a fixed list of Claude configuration paths from the PR base branch before starting", so the change under judgment cannot rewrite the instructions of the session that judges it; the pull request's versions are kept aside "for reference only" (A3). Full session output in the job log is off by default, for reasons of secrets (A3). A progress comment is written in one mode and not in the other unless asked for (A2).
- **What an outside party can see afterwards.** The workflow run, its jobs and their logs in the repository's Actions tab, and any comment the run posted. On a public repository these are open to anyone who can read it; how long logs are kept was **not read**. With full output off, the log shows that a run happened and how it ended, not what the session did step by step.

## 7. Paperclip

Read from its own repository; not installed, not run. Included for the reason given in Section 4.

- **What.** A self-hosted server that hands tickets to agents of several kinds and records their runs (P1).
- **Parallel writers.** Claiming a ticket is "an atomic operation. If two agents race to checkout the same task, exactly one succeeds and the other gets `409 Conflict`" (P3). A design principle states that "only one agent run can be active per issue at a time" (P2).
- **Checker apart from worker.** A ticket can carry a policy of review and approval stages which "the runtime enforces"; for each stage "the runtime selects one to act, excluding the original executor to prevent self-review"; every decision is recorded "with actor, outcome, comment, and run ID" (P2). Every run must also leave a comment (P2). The exclusion is by identity within that server: two agents with different identities and the same model satisfy it.
- **Evidence it works.** Seven test files with matching names exist, two of them named for a review-stage race (P4). They were not opened or run.
- **What an outside party can see afterwards.** The ticket's thread, the decision table and run records, to users of that server (P2, P3). The server is run by whoever deploys it, so the record is held by that party.

## 8. Patterns that keep the checker apart from the worker

Ordered by how far the checker sits from the worker. "Evidence" is what the source read offers that the pattern works.

| Pattern | Where | What separates checker from worker | Evidence in the source read |
|---|---|---|---|
| Managed review service | D10 | Runs on the vendor's infrastructure, not in the worker's session; read-only on the repository; reads its instruction file "from the base or default branch and never from the pull request's own changes"; four stages (find, verify, rank, post) | None measured. The page itself says it "may miss bugs". Its check run "doesn't conclude as a failure" and it "never approves or blocks", so it is a report, not a gate. Team and Enterprise plans only |
| Policy check as a required check | D11 | A check, driven by a policy file, that "blocks a merge only where you make it a required check in GitHub" | None measured. Public beta. Team and Enterprise only. The page warns that with auto-merge and a policy needing no person "a change can merge without anyone acting" |
| CI action with configuration from the base branch | A1, A3 | The judging session's configuration comes from the branch the worker cannot write in that pull request; the action cannot approve | None measured. Documented behaviour only |
| Stage participant other than the one who did the work | P2 | A runtime rule on identity, outside any prompt | Seven test files by name (P4), not opened |
| Hook that refuses "task completed" | D7 | A command, not a model, decides; exit code 2 refuses | None. Where the hook's configuration lives and whether the worker can edit it was not read |
| Script-held fan-out with adversarial checking agents | D2 | Separate contexts; the script, not a model, decides who checks what | None measured. Same model, same permissions, script written by the session being checked |
| Generate, then evaluate, in a loop | K1, K2 | Two calls with different prompts | A toy example in a notebook; the text says it fits when "clear evaluation criteria" exist |
| A team told to disprove each other | D7 | Separate contexts and a prompt | The vendor's argument that it counters anchoring; no measurement |

Read across: the patterns in which the checker is a different party all place it **outside the worker's session and take its instructions from somewhere the worker cannot write**. The patterns that stay inside one session separate contexts only. The first two rows are stated to be for Team and Enterprise plans only; which plan this repository's owner is on was not checked. The third row is available to any repository with an API key or equivalent (D10's comparison table) and is the one that matches the map's open question on where a required check takes its code from.

## 9. The wayfinder rule against these offerings

W1 says "never resolve more than one ticket per session, with the exception of research tickets", sizes a ticket "to one 100K token agent session", and itself directs that research tickets be resolved in parallel by "a subagent with a fresh context window" each.

- A **project** starts one session per task. One thread per ticket keeps the rule as written, and the directing conversation sees reports, not steps, which is the black-box relation the map's notes describe. Its cost for this map: the threads cannot be opened by anyone but the account holder, and its limits on the director are advice.
- A **dynamic workflow** starts many workers inside one session. Each has its own context, which is what the rule's sizing protects, but they are not sessions in the tracker's sense: one claim, one hand-back. Whether a workflow worker counts as "a session" for the rule is a decision, not a fact found. W1 already allows it for research.
- Nothing read gives a multi-ticket run a record that the coordinator could open from the tracker alone. Under every offering the tracker receives what each worker chose to post.

## 10. Looked for and not found

- A measured result (error rate, catch rate, comparison) for any checker pattern in Section 8. None in the parts read.
- A lock, lease or queue that limits parallel writers to a **shared** record such as the map issue's body. Not found in any offering; all isolation is by separate copies of a repository.
- A statement that a session record cannot be altered or deleted by the account that ran it. Not found; D6 and D9 say the opposite for deletion.
- A statement of what a reader of a shared session sees of subagent transcripts or of a workflow's progress view. Not found in D2, D3, D6, D9 as read.
- A way to share a project thread or a project with a second party. D4 says there is none during the beta.
- A hard cap on how many sessions a directing conversation may start at once. D4 says there is none.
- A documented way for one session to start a cloud session for another piece of work and be told its result, outside a project. Found only in parts: `claude --cloud` starts one and a message can be queued into it (D6), a session connected to Remote Control can message it (D12), an API-started scheduled task returns its address (D8). No page read describes these joined into a directing agent, and the hand-back seen in O1 is not described in any page read.
- A statement of which identity a worker session's GitHub actions carry when started by another session, as distinct from the account holder's. D8 and D6 say actions appear as the account holder (replies in auto-fix are labelled as coming from the program). Nothing distinguishes worker from owner on GitHub.

## 11. Not read, or not verified

- Not read at all: the pages on non-interactive mode and the SDK, `/batch`, worktrees, hooks, permission modes, cloud environments (including the GitHub proxy, which is another ticket's subject), the local schedulers, the remote-control page, the session-storage and observability pages, PR Steward, Claude Approvals' own pages, ultrareview, the local review command, the costs page, the feature-availability page.
- Read only in part: D3 and D5 (an extract on named points for the first 100,000 characters of each), D4 (searched lines), and every repository file listed with a line range in Section 2.
- Not verified against the origin: every D source (Section 2). Two sessions received the same wording from the fetch tool on two occasions, which shows the tool is consistent, not that it matches the origin.
- Not verified at all: that any offering behaves as documented. Nothing was run.
- Plan facts (which plan this account is on, whether projects have reached it) were not checked.
- Hosts not read: OpenAI Codex, GitHub's coding agent, Cursor, Linear, Hermes and any other.
- Only `main` of each repository at one commit; no issue tracker, release notes or third-party account of any product was read.

## 12. The restart: what the second session checked, kept, corrected and added

The first session committed this file (commit `a74d49d`) and was stopped before posting a resolution. The second session did not rewrite that commit; its changes are a further commit.

**Checked again, by fetching or opening the source and comparing the quoted words and figures:**

- D1, D2, D6, D7, D8, D9, D10, D11: fetched again; each came back as apparent full text. Every quotation and figure this file takes from them was found in the text returned.
- D4: fetched again (apparent full text, saved to disk); every quotation this file takes from it was found by search. The page was still not read from end to end.
- D3: the first 100,000 characters came back only as a model-written extract of quoted sentences on the points asked for; every D3 quotation in this file appears among those quoted sentences. The end of the page, which the first session did not have, was read as apparent full text; it adds nothing this file uses.
- D5: the same split. The Limitations section and version history, which the first session did not have, were read as apparent full text.
- C1, A1, A2, A3, K1, K2, P1, P2, P3, G1, G2: the cloned files were opened at the stated places and the quotations found. Commits of the four git clones match Section 2.
- W1: read in the parts the brief names (the wayfinder skill from "Work through the map" back to "Ticket Types", and the research skill in full). The quotation "to one 100K token agent session" in Section 9 lies outside that part and was confirmed by search only.

**Kept:** the structure, the answer in brief, and every claim not listed below.

**Corrected:**

- P4 said four test files under `server/src/services/`. There is one there; seven exist across the repository. Sections 1, 2, 7 and 8 now say so.
- 5.4 said agent view's Limitations were not read and that agent view gives an agent no means to direct sessions. Both changed: the section is read, and the page names a supported way for a program, "another Claude session" included, to read session state.
- 5.4 said an outside party sees nothing of a background session. The page's version history says such a session opens a draft pull request when it finishes.
- Section 8 cited the owner's plan from the first session's memory. The second session found no such record in what it was given and removed the statement.
- A3's line range and C1's description of the search were made to match what is on disk.

**Added:** cross-session messaging (D12, in 5.4); the "ultracode" setting and the advisory large-run warning (5.1, 5.2); `/batch` (5.1); what a fired scheduled prompt can stand for, and reading a run's log from a terminal (5.7); one more "not found" (Section 10).

**Not checked again:** the first session's count of lines read in D4; `anthropics/claude-agent-sdk-typescript`, still cloned and not read; the G1 commit id.

