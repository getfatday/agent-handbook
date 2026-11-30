# State of the practice

Written 2026-11-29 by a worker session, with `main` at `8223040`, from the files and tracker pages named in each part; the file was corrected once the same day after a review on pull request 121 (this head, sections 3 and 4, a new section 5, and the last section renumbered to 6). Section 7 was added at the end on 2026-11-30 (UTC) by a later worker session, with `main` at `4d045e6`; nothing above it was changed then, so sections 1 to 6 are as of `8223040` and say "thirteen" where the library now has fourteen manuals. It records the practice as it is, faults included. It designs nothing and decides nothing.

**Who keeps this file.** It is a dated record, not a kept one: each part was made by one session on one day, and the paragraph above says which parts on which day. Sections 1 and 3 quote the map's Notes and the tracker, so they are a second copy that goes out of date. Where this file differs from the map (issue 20) or the tracker, they win. No session is yet charged with keeping it, and `CLAUDE.md` rule 9 names `HANDOFF.md` only. Whether it is kept at all, and by whom, is the owner's to decide; the tickets that will settle it are [72](https://github.com/getfatday/agent-handbook/issues/72) (the one writer of the map and of `HANDOFF.md`), [99](https://github.com/getfatday/agent-handbook/issues/99) (where recipes live) and [102](https://github.com/getfatday/agent-handbook/issues/102) (the session the owner teaches and the system becoming one thing).

Words: the map's Notes call the session that directs the work "the coordinator". The glossary lists that word as an avoid-word (stated on issue 32), and the names of the parties are not settled (issue 32). This file says "the directing session" and quotes the map's word where it quotes.

## 1. The roles as practised

From the map's Notes, "Who does what (the owner's words, until the ticket on naming the parties settles the terms)", read 2026-11-29:

- "_Worker sessions_ resolve tickets. They are treated as a black box: inputs and outputs only."
- "_The coordinator_ is a skeptic. It does not trust sessions to do the right thing, assumes they will ship quickly and skip the rigor, and checks by what was put into the issue and the results expected, not by inspecting their work. It does not correct mistakes outside Wayfinder, which is its interface: a failed resolution goes back through the tracker."
- "_The owner_ (the repository owner; in glossary terms the principal) decides and merges. Agents do not merge. Only he sets repository protection."
- "Output is measured by the handbook's own order of trust (ARA-012): mechanisms and checks first, prose and a person last. It is not assumed to be working."
- "Coordination passes to an agent only once that agent has shown enough rigor".

What worker sessions have done, each from the record named:

- **Research:** one ticket, one findings file on a branch `research/<name>` (the standing research brief; `HANDOFF.md`, "The map and the tracker").
- **Write:** change repository files in a worktree and open a pull request (the standing task brief; pull requests 73, 111, 112 and 120).
- **Review:** the map's line for issue 103 says each of pull requests 111 and 112 was "reviewed twice by a session reported not to be its writer".
- **Verify:** the map's line for issue 68 says "a second session quoted all ten corrections from `main`".
- **Keep the map:** sessions append to "Decisions so far" (the standing research brief, step 7) and passes over the map write "Found since charting" into tickets (issues 53 and 109).

**One account.** Every one of these acts under the account `getfatday`: "worker, checker and owner are one account, `getfatday`, and the tracker does not show which of them posted a comment, pushed a commit or merged" (`HANDOFF.md`). A worker session is started from the directing session and differs from it "by its brief and its context only: the same account, the same credential, the same session link, the same memory listing, the same tools" (issue 53).

## 2. How a ticket is worked

The steps are in the briefs and are not repeated here:

- A research ticket: `briefs/standing-research-brief.md`.
- A task ticket that changes repository files: `briefs/standing-task-brief.md`.
- A blind research pass for a new manual: the three briefs `briefs/s13a-research-brief-as-received.md`, `briefs/s14a-research-brief-as-received.md` and `briefs/s15a-research-brief-as-received.md`, with `briefs/tools-note.md` for what "blind" did and did not mean. The order of a new manual is in `HANDOFF.md`, "How a change is made".

What the briefs rest on, from the map's Notes: every ticket has a `## Resolved when` section and "The coordinator judges a resolution from the tracker alone, against that section"; grilling and prototype tickets resolve "only on his own answer"; `gh issue` commands may fail and the REST API through `gh api` is used.

How one verification and one writing task were instructed, message by message, is in `briefs/verifier-of-a-ticket-instructions-as-received.md` and `briefs/writer-of-the-kernel-update-instructions-as-received.md`. Not in any file: how a review or a pass over the map was instructed. See "Not recovered".

## 3. Known faults of the practice, and the ticket that holds each

Each row is taken from the map, a ticket or `HANDOFF.md`, and says which. The table is not complete: issue 43 ("Found since charting") and `HANDOFF.md` ("Where our own process breaks the handbook") hold the lists it was drawn from. No row's practice is changed by being listed here. Tracker state was read again on 2026-11-29 after issue 118 closed; every ticket named there as holding a fault was open then.

| Fault | Where it is recorded | Ticket that holds it |
|---|---|---|
| The owner's observation, in his words, of the session he speaks with: "because you're so willing and you have the tools, you can go do things yourself", and "more often than not, the session that I'm working in is very eager to help me, instead of simply helping and orchestrating a session and reporting back the results and judging that session on my behalf... this feels like an anti-pattern". Neither source names an act. The map does not record this as a break of the manuals: it records that the manuals do not hold the rule ("no rule holds the session that talks to the principal to directing and judging only, and sending out work that a party can do is a named fault, ARA-003 Sections 5 and 10"; research on issue 95, closed). | Map Notes, "An agent's role, trust and a clean boundary"; issue 32 | The map names the tickets for this pattern as 103 (closed; the pattern is now ARA-013), [104](https://github.com/getfatday/agent-handbook/issues/104) and [109](https://github.com/getfatday/agent-handbook/issues/109). His words are also on [32](https://github.com/getfatday/agent-handbook/issues/32) (what each party may do) and [101](https://github.com/getfatday/agent-handbook/issues/101) (the environment). |
| It started work before tickets existed: "started three research sessions before their tickets existed". | Map Notes, "Recorded 2026-11-29 from the tracker"; issue 109 | [43](https://github.com/getfatday/agent-handbook/issues/43), [32](https://github.com/getfatday/agent-handbook/issues/32), [109](https://github.com/getfatday/agent-handbook/issues/109) |
| It changed an acceptance condition through a brief: "The coordinator read down an acceptance line through a brief on both deep-research tickets". For those two tickets this is no longer open: issue 118 closed on 2026-11-29, and the map's line for it reads "both stand closed ... not the owner's answer: decided by the directing party under his rule to go back to the corpus ... the stricter reading applied by removing the passages that named no source or were withdrawn ... he can reverse it". The map's Notes still say "Whether those two tickets stand closed is the owner's". | Map Notes, "Recorded 2026-11-29 from the tracker"; the map's line for issue 118 | [43](https://github.com/getfatday/agent-handbook/issues/43) (the rule for every ticket). 118 is closed and no longer holds it. |
| Sessions called blind were not blind to this repository: "the host gives each one `CLAUDE.md`, the owner's memory listing and every tool the coordinator has, whatever its brief says". | Map Notes, same line; `briefs/tools-note.md`; comments on issues 105 and 106 | [101](https://github.com/getfatday/agent-handbook/issues/101) |
| Every session acts under the owner's credential: "a session holds only a placeholder, and a GitHub proxy outside the session attaches the owner's admin credential to each request it passes". "Nothing on the tracker names a session". | Map Notes, "Guards are mechanisms outside any session"; `HANDOFF.md`; issue 54 (closed research) | [53](https://github.com/getfatday/agent-handbook/issues/53); the token research it waits on is [70](https://github.com/getfatday/agent-handbook/issues/70); protection of `main` is [31](https://github.com/getfatday/agent-handbook/issues/31) |
| Workers close their own tickets and write the map's line: "The session that worked a ticket with nobody present closes it and writes the map's line". | Map Notes, "Found by research since" (issue 80, closed research) | [43](https://github.com/getfatday/agent-handbook/issues/43) (what a resolution must show), [72](https://github.com/getfatday/agent-handbook/issues/72) (the one writer of the map and of `HANDOFF.md`) |
| One directing party is in the path of every worker: "One coordinator is in the path of every worker". | Map Notes, same line | [44](https://github.com/getfatday/agent-handbook/issues/44) (the checker's independence) |
| The map body has several writers: "The map body has several writers and nothing locks it". | Map Notes, "Who does what" | [72](https://github.com/getfatday/agent-handbook/issues/72) |
| An acceptance line that no session could meet: the third line of issue 103 "asked the review to name the writing session", and "Line 3 of this ticket could not be met as written by any session." | Issue 43, "Found since charting", fact 3 | [43](https://github.com/getfatday/agent-handbook/issues/43), [53](https://github.com/getfatday/agent-handbook/issues/53) |
| A last commit merged without a second reader: "the last commit of pull request 111, `129801a`, was not read by a session other than its writer before the merge." Issue 43 adds that it was read afterwards and holds. | Issue 43, fact 4 | [43](https://github.com/getfatday/agent-handbook/issues/43) |
| No source was opened for ARA-013 by those who wrote and reviewed it: "no source was opened by writer or reviewer". | The map's line for issue 103 | [116](https://github.com/getfatday/agent-handbook/issues/116), [117](https://github.com/getfatday/agent-handbook/issues/117) (named by the map's "Not yet specified" as the two outside questions this leaves; 117 is about the fields outside AI that the research named and did not read, a neighbouring gap) |
| Publishing: "Publishing to a public page is an outside-reaching action with no trust-register row, no stated bound and an untested rollback (ARA-012)." | `HANDOFF.md`, "Where our own process breaks the handbook" | [47](https://github.com/getfatday/agent-handbook/issues/47) and [51](https://github.com/getfatday/agent-handbook/issues/51), by this session's reading of their titles |
| "Writer, reviewer and grader are the same model, and the coordinator grades its own direction (ARA-005)." | `HANDOFF.md`, same section | [44](https://github.com/getfatday/agent-handbook/issues/44), which quotes this sentence |
| "The checks above are a reviewer's memory, not a mechanism (ARA-001)." | `HANDOFF.md`, same section | [63](https://github.com/getfatday/agent-handbook/issues/63) (which review faults get a check first), named by `HANDOFF.md` |

The map names the three tickets for the rows on workers closing tickets and on one directing party as "the tickets on what a resolution must show, on the one writer and on the checker's independence"; the numbers 43, 72 and 44 are this session's matching of those words to ticket titles.

## 4. Not recovered

- **The instructions given message by message, in part.** The directing session instructed the sessions that keep the map, review pull requests and verify tickets in its own conversation, not from a file. Two sets have since been recovered from the sessions that received them and are under `briefs/`: those of the session that verified ticket 103 and of the session that wrote the kernel update (pull request 112). The rest is not recovered. This is the directing session's report, not checked by the session that wrote this file: it asked six sessions to write out what they had been given, and four could not be reached; the host reported that it had no saved settings for them and that they could not be resumed. The four were: the session that first charted the map and kept it through the first passes; a session that kept the map for one later pass; the session that reviewed the pull request of the thirteenth manual (111); and the session that wrote that manual. Their instructions exist nowhere but in the directing session's own conversation, which was compacted once.
- **The consequence the directing session states.** Recovering instructions after the fact does not work, because sessions cease to exist. So, it says, what a session is given has to be on the tracker or in the repository when the work starts. That sentence and the next are the directing session's statement, not the owner's and not the map's; they bind nothing. No remedy is designed here. In its view it needs a ticket: none of the map's sub-issues, read 2026-11-29, has this as its question. Those that bear on it: [43](https://github.com/getfatday/agent-handbook/issues/43) (what a ticket must show for its resolution to be accepted from the tracker alone), [71](https://github.com/getfatday/agent-handbook/issues/71) (what a worker inside a workflow must post), [101](https://github.com/getfatday/agent-handbook/issues/101) (the environment each purpose runs in), [104](https://github.com/getfatday/agent-handbook/issues/104) (the interface: what is given to the party that directs, in what form and where), [102](https://github.com/getfatday/agent-handbook/issues/102) (the session the owner teaches and the system becoming one thing) and [98](https://github.com/getfatday/agent-handbook/issues/98) (rules held in memory).
- **The instruction that produced this directory.** It too was a message, not a file. The pull request that added this directory says what it asked for.
- **What the host adds to a brief.** The host wraps each brief in blocks the directing session "did not write and could not see" (`briefs/tools-note.md`). The written-out briefs leave those blocks out and say so.
- **Rules held in memory.** Which rules about this effort are held in a session's or the account's memory is not listed anywhere (issue 98, open).
- **The owner's spoken words.** The map quotes him "by voice to the coordinator, as the coordinator took it down". No recording or transcript is in the repository; none was looked for on the machine.
- **The thirteen-manual copies of `tools/mkidx.py` and `tools/vfy.py`.** `HANDOFF.md` says the symptom index of issue 4 was made with local copies that are not in the repository. On the directing session's machine, every `mkidx.py` and `vfy.py` found outside `/home/claude/heldout` and `/home/claude/ext` is byte-for-byte the committed one. The copies were not located. The work is ticket [114](https://github.com/getfatday/agent-handbook/issues/114).

## 5. Open for the owner: what the copied records make public

This repository is public. The copies under `briefs/` are word for word, so two things in them are published as they stand. Neither is decided here; both are the owner's.

- `briefs/tools-note.md` quotes two phrases from the one-line description of a file in the owner's stored memory ("Agent Rule Architecture manuals", "Agent Handbook repo"). The reviewer on pull request 121 reports the same text is already in comments on issues 105 and 106. A word-for-word copy cannot drop it without a marker saying so.
- The directing session's link is in the two standing briefs and in `briefs/writer-of-the-kernel-update-instructions-as-received.md`. It is already in commit messages and pull-request bodies.

Tickets that bear on it: [101](https://github.com/getfatday/agent-handbook/issues/101) (which memory each purpose holds), [98](https://github.com/getfatday/agent-handbook/issues/98) (rules held in memory), [53](https://github.com/getfatday/agent-handbook/issues/53) (what names a session). No ticket has "what of a session's memory or link may be published" as its question.

## 6. On the directing session's machine, outside the repository

Seen 2026-11-29 by listing `/home/claude` (top level), `/home/claude/wf`, `/home/claude/ext` and `/home/claude/wt`, and by the comparisons named. A directory is described as far as it was opened and no further.

**Not known to survive.** The directing session's instruction, which is itself not recorded, says this machine belongs to that session. What is listed below and is not on GitHub is gone if the machine is. How long the machine is kept was not checked.

| Path | What is there | Also on GitHub? |
|---|---|---|
| `agent-handbook/` | The shared clone, on `main`, three commits behind `origin/main` when looked at. The briefs tell workers not to read from it. | Yes. |
| `wt/` | Twenty-nine git worktrees of that clone, one for each branch worked: the twenty-four `research/<name>` branches, `ara-013`, `ara-014`, `correct-instruction-files`, `kernel-6`, and `operations` (this change). Also `rv-tmp/`, working files that are not a worktree. | The branches, yes: no worktree but this one had uncommitted or unpushed work when checked. `rv-tmp/` no. |
| `wf/` | The two standing briefs; `briefs/` with the three written-out briefs and the tools note, and `briefs/received/` with two sessions' instructions as received; `chart.py` and `ids.json`. | The eight brief files are now under `operations/briefs/`. `chart.py` (its first thirty lines read: it creates the `wayfinder:` labels and the body of an earlier map) and `ids.json` (names set against issues 3 to 19) are not copied. |
| `passes/` | Research drafts `s7` to `s15a`, one `draft.md` each, and a `report.md` for `s7` to `s12b`. | Drafts s7 to s12b are byte-for-byte `research/drafts/<pass>-draft.md` on `main`. The rest: see the next table. The `report.md` files were not compared. |
| `ext/` | Clones and downloads of other projects, read as sources by research sessions. With a git remote at the top: `pocock-skills` (`mattpocock/skills`, at `bbadaa6`; the planning skills the briefs point to), `spec-kit`, `BMAD-METHOD`, `superpowers`, `OpenSpec`, `get-shit-done`, `model_spec`, `sarif-spec`. Holding several clones named `owner_repo`: `audits`, `faults`, `licences`, `pkg`, `worker-hosts`, `proxy-refusals`, `g2c`. Holding loose files or nothing: `nop-src`, `g2c-web`, `sarif-oasis-dl`, `abstracts`. | No. All are copies of public projects, except that which commit each is at is recorded only where a findings file says so. |
| `lib/` | A copy of the library's layout (`front`, `index.html`, `sessions`). The blind briefs name it as a path to stay out of. Not compared with `library/`. | Not known. |
| `chk/` | Earlier copies of the tools (`chk.py` differs from the committed one; `mkidx.py` and `vfy.py` are the same), with `idx.js`, `sec.py`, `vfy2.py`, `local.txt`, `pub.txt`, `out/`. | `tools/` holds `chk.py`, `mkidx.py`, `sec.py`, `vfy.py`, `vfy2.py`. The rest no. |
| `heldout/` | **Not opened.** The held-out test cases and their answer keys. They are kept outside the repository on purpose (`CLAUDE.md` rule 7). No session after the directing session will have them unless the owner keeps them. Ticket [113](https://github.com/getfatday/agent-handbook/issues/113) needs a held-out case kept outside the repository. | No, by rule. |
| `eval/` | Three files, `case.md`, `case2.md`, `case3.md`. **Not opened**, because they may be test cases. | Not known. |
| `scratch/`, `scratch29/`, `scratch84/`, `scratch105/`, `tmp/`, `tmp80/`, `work26/`, `work58/` | Working files of worker sessions: drafts of comments, copies of the map, extracted text of manuals, small scripts. Several carry a number in the name that is also an issue number; that they belong to those issues was not checked. | No. What each session meant to keep is in its ticket comment or findings file. |
| `karpathy.txt`, `txt/` | One text file whose first line is the title of a reviewer persona, and eleven files with names of downloaded artifact pages. Not read. | Not known. |

### The research drafts, and where each already is

None is copied into `operations/`.

| Draft on the machine | Where it is in the repository or on a branch |
|---|---|
| `passes/s13a/draft.md` | Word for word in `library/sessions/s13/report.md` on `main`, from its heading "Role and workspace boundaries for agents" to the end (compared byte for byte, 2026-11-29). |
| `passes/s14a/draft.md` | The starting text of `research/findings/networks-of-plans.md` on branch `research/networks-of-plans` (seen at `8bd72fe`), for issue 106. The findings file has the same title and opening and is about twice the size; the two are not the same file, and what was changed was not listed. |
| `passes/s15a/draft.md` | The starting text of `research/findings/planning-methods-and-the-person.md` on branch `research/planning-methods-and-the-person` (seen at `a433a5d`), for issue 105. Same title and opening, larger; not the same file, changes not listed. |

So the s14a and s15a drafts as first written exist only on the machine. Whether an earlier commit of either branch holds the draft unchanged was not checked. How long a research branch is kept is ticket [110](https://github.com/getfatday/agent-handbook/issues/110).

## 7. The night of 2026-11-29 to 30 (UTC): a merge before its fixes, and the directing session stopping

Added 2026-11-30 (UTC) by a worker session doing one pass over the map, with `main` at `4d045e6`. Times are GitHub's, in universal time; the sessions' host is six hours behind, so its pages date the same events 2026-11-29. Each row says where it was read. Like the rest of this file it records and decides nothing.

| What happened | Where it is recorded |
|---|---|
| Pull request 121 (this directory) was merged under `getfatday` at 00:02:29, merge commit `e1a3dc3`. | Pull request 121. |
| Pull request 120 (ARA-014, questions to a person) was merged under `getfatday` at 00:03:24, merge commit `8b53711`, at its first and only commit `0d93077`. Its review had been posted at 00:01:59 with the verdict "PASS WITH FIXES. Not ready to merge as it stands", eighteen findings. So the library held, for fourteen minutes, a manual as its review found it: among other things a rule written into ARA-003 and ARA-007 on a matter that was the owner's to decide (D-97). | Pull request 120 and [its review](https://github.com/getfatday/agent-handbook/pull/120#issuecomment-7264911703); `library/front/log.html`, Section 18. |
| Why it was merged then: the directing session's message to this pass says the owner said he was closing things out for a handoff. No words of his on these merges are on the tracker. | That message only. Not checked. |
| The repair. The writer session did not change the merged text in place. It made pull request 122 from `main`: ARA-014 issue 2, ARA-003 and ARA-007 issue 7, the log at issue 12, D-101, N-37, D-97 marked open in every place, and an Appendix D beside the Appendix C that could no longer be changed. A session that says it did not write it read it twice (verdict "READY TO MERGE" both times; six more points after the first reading, fixed in `2108d80`). `check` passed on `2108d80`. Merged under `getfatday` at 00:17:31, merge commit `4d045e6`. | Pull request 122 and its comments [first reading](https://github.com/getfatday/agent-handbook/pull/122#issuecomment-7265052026), [second reading](https://github.com/getfatday/agent-handbook/pull/122#issuecomment-7265089636). |
| What the repair could not undo. Appendix C keeps passages that were taken out of the research file. The log and the other front pages have different issue numbers. The merged session record grew by a section. Both readings are from one host, one account and one model. | The second reading, "What the owner accepts by merging"; `log.html`, Section 18. |
| What nothing stopped. `main` is not protected, the `check` job had passed on 120, and a review in progress shows nowhere that a merge passes through. | `HANDOFF.md`, "Guards"; issues [31](https://github.com/getfatday/agent-handbook/issues/31) and [43](https://github.com/getfatday/agent-handbook/issues/43) (its comment of this pass). |
| The owner's answer on D-97, relayed. The directing session's message to this pass gives his words as "My preference is always to have a recommendation and why.", said to it at 18:23 on 2026-11-29 (America/Chicago). He did not type them on the tracker. The library did not hold the ruling at `4d045e6`; pull request 130 (`533689a`) wrote it, as ARA-014 issue 3, on the relayed words. | Issue [123](https://github.com/getfatday/agent-handbook/issues/123), its first comment. |
| This pass. One worker session opened six tickets (123 to 128), commented on the tickets whose facts had changed, and brought `HANDOFF.md` and this file up to date by one pull request. Its brief was a message, and is copied into its comment on the map, posted at the end of the work and not at its start. | The comment "Map-keeping pass after pull request 122" on issue [20](https://github.com/getfatday/agent-handbook/issues/20). |
| The directing session stops. Its message to this pass: "The coordinating session is about to stop for good; after this pass the tracker and the repository must be the only truth, with nothing held only in a session." Whether it did stop cannot be seen from the tracker. Nothing names a party that directs next: issues [104](https://github.com/getfatday/agent-handbook/issues/104) and [109](https://github.com/getfatday/agent-handbook/issues/109) are not started. | That message only. |

**What goes with the directing session, if its machine goes.** Everything in section 6 that is marked as not on GitHub: among it the held-out cases (`heldout/`), the first drafts s14a and s15a, and the working files. Section 4 lists what was already not recovered.

**The path for a session that picks this up.**

1. Read `HANDOFF.md`. Its sections "Not started", "The owner's tasks" and "Picking this up" were written for this.
2. Read the map, issue 20: the Destination and the Notes. Open tickets are its open sub-issues, and issues 127 and 128, which GitHub's limit of 100 sub-issues kept from being attached.
3. Read `operations/README.md`, then this file. Sections 1 to 6 describe the practice with a directing session that is no longer there; the briefs under `briefs/` are records of what it told workers, with paths on its machine.
4. `CLAUDE.md` binds. The owner merges; a session does not.
