# Handoff

Carry-over for any session, human or agent, that picks this work up. Written 2026-11-28; corrected 2026-11-29 on issue 68, which lists what earlier wording got wrong; the State section and the sections "Not started", "The owner's tasks" and "Picking this up" were brought to `main` at `4d045e6` on 2026-11-30 (UTC) by a map-keeping pass, when the session that had directed the work was reported to be stopping. Update it at the end of every working session. Decisions and research findings are not kept here: they are on the tracker (see "The map and the tracker").

## State

As of 2026-11-30 (UTC), with `main` at `4d045e6`, except the lines "Library", "Front pages", "Next free numbers", "D-97" and "Pull requests", which a later session brought to `main` at `533689a` the same day. Each line was read from `origin/main` or from GitHub on that day unless it says otherwise.

- **Library:** fourteen manuals, ARA-001 to ARA-014. ARA-014 (questions to a person) is at issue 3; ARA-003 and ARA-007 are at issue 8. Glossary issue 10, 207 terms.
- **Front pages, three issue numbers:** the resolution log is at issue 13; "Read first" and the unified view are at issue 11. They no longer share one number (`library/front/log.html`, Sections 18 and 19).
- **Kernel and symptom index: one manual behind, and untested.** Kernel (ARA-000-K) issue 6 and symptom index (ARA-000-S) issue 4 are views of thirteen manuals and do not name ARA-014 (issue 126). Kernel issue 6 is not tested on a held-out case (issue 113).
- **Next free numbers:** difference D-103, term decision N-38. Check `library/front/log.html` before using either.
- **D-97: resolved in the library, on relayed words; his own confirmation is still asked** (issue 123, which stays open until he comments). Pull request 130 (`533689a`) wrote it. His answer, as the directing session relayed it (not typed by him on the tracker): "My preference is always to have a recommendation and why." The library records it as his preference for how he is asked. That a question to any person carries the recommended answer and its reason by default, and that a principal can set otherwise, is synthesis of ARA-014 (issue 3, Section 5, rule 3), as is "with the question" as the reading of his words. ARA-003 Section 4, questions, rule 8 and ARA-007 Section 3, the packet, rule 10 have words added at their ends which say that the sentence "this rule is not in force" has ended. The state COMPARED of ARA-014 Section 6 stays, set only by the person who writes a row; on the default path the evidence for asking less is later results and the sample, which the manual says is weaker (Section 6, rule 15). **D-102** (where "the work that is blocked" goes in the packet) is resolved by a placement marked synthesis: the part IF NO ANSWER. The kernel and the symptom index are not touched by this (issue 126).
- **Open with no D number:** whether approvals in a class with a pass rate near 100% count toward a grant under ARA-012 Section 6 (log Section 18; issue 124). Whether ARA-014 gets a sixth count, for the person's time (issue 125).
- **Published copy:** https://claude.ai/artifact/VtswaFtAK3ueEgGWfpKj1E. It is published by hand from `library/`, and it is behind `main`: issue 47 records that pull requests 111 and 112 were not followed by a republish, pull request 120 says "Site not published", and nothing on the tracker says it was republished after 122; so by the tracker it lacks ARA-013, kernel issue 6, ARA-014 and its issues 2 and 3 (issue 47 says it shows twelve manuals; pull request 130, which made issue 3, was merged after this line was first written, and its body does not speak of a republish). The pass that wrote this line did not open the page. Who or what may publish is not decided (issue 47); no session publishes.
- **Nothing has been run on a real system.** Every score below is a reading test or a rubric review. ARA-013 and ARA-014 each mark parts of their text as synthesis, parts as sourced and parts as assembled; none is tested. The session that wrote each manual "did not do the research and opened no source" (Appendix A, A1, of `library/sessions/s13/sources.html` and of `s14/sources.html`). The review of pull request 120, both readings of pull request 122 and both readings of pull request 130 say that no source was opened, and no session that wrote or read pull request 130 heard the owner's words on D-97: they are relayed; for the reviewers of ARA-013 the record is the map's line for issue 103, "no source was opened by writer or reviewer". The two readings of pull request 122, and the two of pull request 130, came from sessions of one host, one account and one model (issue 44).
- **Pull requests:** ten merged (1, 2, 73, 111, 112, 121, 120, 122, 129 and 130, in that order). Pull request 129 (this file and `operations/`) was merged at 2026-11-30T01:00:40Z as `853f7bb`; pull request 130 (the ruling on D-97, ARA-014 issue 3) at 2026-11-30T01:01:05Z as `533689a`, at its head `c341003`. None open besides the one that wrote this line. Pull request 120 (ARA-014) was merged at its first commit, `8b53711`, before the fixes of its review; pull request 122 (`4d045e6`) is those fixes, as issue 2 of the manual. `operations/STATE.md`, Section 7, has the account.
- **How the effort is run today** (the briefs given to worker sessions, the roles as practised, the known faults, what is not recovered): `operations/README.md`. A first home for recipes, pending issue 99.

## Test record

| Test | Result |
|---|---|
| Held-out cases 1 and 2 (33 seeded faults each), kernel issue 2 | Full library 33/33 both. Kernel first 33/33 both. Kernel only 32/33 and 28/33. |
| Held-out case 3 (33 faults, 20 on trust and risk; 8 decoys), kernel issue 4 | Full library 33/33, 8 decoys cleared. Kernel first 33/33, 8 cleared, about 14,300 words opened. Kernel only 31/33 plus 1 in part, 1 false positive. |
| Rubric review (16 questions, /32) | 21 (six manuals), 26 (eleven), 28 (eleven, kernel first), 27 (twelve, kernel issue 5). |

Limits of this record: the cases were written by sessions that had read the manuals; the coordinator who directed fixes also graded the readers; kernel issues 3 and 5 are each one repair past the issue that was tested; kernel issue 6, which adds ARA-013, is not tested on held-out cases, and issue 4 is the last kernel issue that was tested. The held-out cases and their answer keys are deliberately not in this repository.

## How a change is made

The binding rules are in `library/front/read.html` Section 7. It has ten rules; read them there. The list below only names them and is not a substitute:

1. Glossary first: a new term goes into the glossary before a manual uses it.
2. One word for one thing.
3. Test a term with a concrete case at its edges before accepting it.
4. When a new pass does not agree with an earlier manual, the difference gets the next D number, the resolution is written, and it is applied to the earlier manual in the same change.
5. Add a rule at the end of its list, so references stay correct.
6. Do not change a section number; add a new section at the end.
7. Raise the issue number of each manual that changed; add one log row for each change.
8. Do not change a transcript or a research report (one exception, an erasure of one value, is stated there).
9. Keep the glossary free of method.
10. Before publishing, search the manuals for each word on the "avoid" lines.

N numbers are not a rule of Section 7: the page names D numbers only. Giving each term decision an N number is the practice of `library/front/log.html` (Section 2, "Term decisions", N-01 onward; its last section gives the next free N number). Adding that rule to Section 7 would be a library change and has not been made.

Not from Section 7, stated by this file: `GLOSSARY.md` and `glossary.html` must hold the same content, as must both forms of the kernel and of the symptom index.

A new manual has been made in this order, one at a time, never in parallel. For ARA-014 the order was not kept: the research was not blind (the host gives every session `CLAUDE.md` and the owner's memory listing), a different session wrote the manual, the merge came before the fixes of the review, and steps 6 and 7 are not done. The order is for a new manual only. It is not a path for a correction or a reported gap, and it has no intake: no step says where a report arrives or who accepts it. How a reported gap becomes a reviewed change is not decided (issue 39), nor is whether "the library in use" is made by this order (issue 49).

1. **Blind research.** A session is given the question and the scales, not the library.
2. **Merge.** The same session then reads the library and adds one manual (manual, sources, transcript), citing overlap instead of repeating it.
3. **Independent review.** A session that did not write it checks consistency, evidence, the rest of the library, terms, front pages and intent.
4. **Fixes**, verified against the text before being applied.
5. **Mechanical checks:** `python3 tools/chk.py library`. The symptom index is made by `tools/mkidx.py`. `tools/vfy.py` compares each row of the symptom index with its manual, and the two forms of the index and of the kernel with each other. It only prints: it has no failing exit, so nothing stops when it reports a difference. Run on `main` at `a7d73a1` on 2026-11-29 it printed "cells not found 0", then "index forms: words 9068 9650 DIFFER" and a list of differences between the two kernel forms, and exited 0. Whether those differences are in the pages or come from how the script splits words was not examined. As committed, `tools/mkidx.py` and `tools/vfy.py` hold the section numbers of twelve manuals, and the library now has fourteen (issue 114). The symptom index of issue 4 was made and compared on 2026-11-29 with local copies that read thirteen; the copies are not in this repository, and `library/sessions/k1/sources.html`, A10 says what was changed in them. Run on that index, `tools/vfy.py` as committed stops with `KeyError: 13`.
6. **Kernel and symptom index** updated from the reviewed manual's words.
7. **Held-out test** of the new kernel issue; repairs from what readers lacked.
8. Commit, then publish.

## Eight review faults

This list of eight was written into this file on 2026-11-28. Nothing enforces any of them: `tools/chk.py` checks none. The research on issue 30 (reading only; no script written, no tool run) sorted them by what a script could do, shown after each:

- a rule stricter than the rule it cites, with no D number (a person only)
- evidence stated more strongly than the source was read (a person only)
- a new name that collides with a glossary term or an avoid-word (a script can flag; a person clears)
- a counted list with a different number of parts in different places (a script can flag; a person clears; exact for two forms of one page)
- a worked example that breaks the manual's own rule (a person only)
- synthesis not marked as synthesis (a script can flag; a person clears)
- find-and-replace damage inside links (a script can decide)
- wrong counts on front pages (a script can decide each count, once it is registered against what it counts)

Two statements this section used to make are withdrawn, on the same research:

- That the review finds these every time. The transcripts' own lists hold 8, 11, 14 and 15 kinds of fault and are not these eight. A named past instance was found for six of the eight; none was found for link damage, none for a wrong front-page count with its place named, and one transcript records its review as finding "no wrong count".
- That each should become a script. Three of the eight cannot be found by a script as worded.

The same research found that only one of the eight (the counted list) has a past instance whose faulty text is in a commit; each pass was committed after its fixes. Which faults get a check first is not decided (issue 63).

## Where our own process breaks the handbook

- The checks above are a reviewer's memory, not a mechanism (ARA-001).
- Publishing to a public page is an outside-reaching action with no trust-register row, no stated bound and an untested rollback (ARA-012).
- Writer, reviewer and grader are the same model, and the coordinator grades its own direction (ARA-005).
- Until this repository, the working copy lived in one session.
- Every session acts with the owner's admin rights on this repository. A session holds only a placeholder; a GitHub proxy outside the session attaches the owner's admin credential to each request it passes (issue 54: reading and read-only calls, no write attempted). So worker, checker and owner are one account, `getfatday`, and the tracker does not show which of them posted a comment, pushed a commit or merged. No GitHub rule is yet known to hold against a session (issues 27 and 54). Which identity sessions should act under is not decided (issue 53).

The library under `library/` is complete: every file its index lists is present, and the sixteen files recovered from the published page on 2026-11-28 were checked against the page's checksums.

## Guards

Each sentence here was confirmed on 2026-11-29 against `main` at `a7d73a1`, by reading the files and by read-only calls to GitHub, except where it says otherwise.

- `.github/workflows/library-check.yml` is on `main`. Its `check` job runs `python3 tools/chk.py library` on every `pull_request` event and on every push to `main`. On 2026-11-29, with `main` at `2e26d7f` and before the pull request that wrote this sentence, eight runs existed, and all eight passed: five on pull requests (one on 2, one on 73, three on 111) and three on pushes to `main` (`a7d73a1`, `f0fd4a0`, `2e26d7f`). On 2026-11-30 (UTC), with `main` at `4d045e6` and before the pull request that wrote this sentence, GitHub listed twenty-one runs, all with the conclusion success; the run on the push of `4d045e6` is among them. Pull request 1 was merged before the workflow existed and had no check.
- `tools/chk.py` exits 1 on any of three faults: unbalanced markup in an `.html` file; active content (a script, an event-handler attribute, a `javascript:` address, an `iframe` or a `form`) in an `.html` file other than an `index.html`; a file the index lists that is missing. It needs `node` to read the index. Seen on 2026-11-29: exit 0 on the library; exit 1 on a copy with two unclosed tags added to one page. The other two faults were not tried that day; pull request 2 says the script was seen to fail on 2026-11-28 on a copy with one file deleted and one page broken. It does not check any of the eight review faults listed above.
- `main` is not protected: GitHub reports `protected: false` and no rulesets (read again on 2026-11-30 UTC). So the guard is advisory: nothing stops a direct push. Setting protection (pull request required, this check required) is the owner's alone to do (issue 31). Because every session acts with the owner's admin rights, protection is not known to hold against a session even once set (issues 27 and 54).
- The first commits to `main`, up to `7430bd0` (the initial load, README, this file, `CLAUDE.md`), were pushed directly, with no pull request and no check run. They have not been independently reviewed; whether they will be is not decided (issue 52).
- The owner decides each merge; agents do not merge. GitHub records the ten merged pull requests (1, 2, 73, 111, 112, 121, 120, 122, 129 and 130, in the order of their merge times, as of 2026-11-30 UTC with `main` at `533689a`) as merged by `getfatday`, the account sessions also act through, so the record alone does not show that a person merged.

## The map and the tracker

- **The map.** Planning is run on GitHub issue 20 of this repository (label `wayfinder:map`): a destination, notes that every session reads, one line for each closed ticket under "Decisions so far", and what is not yet specified. Its tickets are sub-issues of it, except two: GitHub allows 100 sub-issues, the map has 100, and issues 127 and 128 could not be attached (the map's Notes, "Tracker", name them). The map makes decisions; no ticket on it edits `library/`. Its Destination is provisional until the owner confirms it (issue 21).
- **"Resolved when".** Every ticket body has a section `## Resolved when` that states the evidence that must appear on the ticket for its resolution to count. A resolution is judged from the tracker alone, against that section, whatever the session reports.
- **Research findings** are not on `main`, where `research/` holds only `drafts/`. Each research ticket pushed one file, `research/findings/<name>.md`, to a branch `research/<name>` that has no pull request and is not to be merged. As of 2026-11-29, with `main` at `2e26d7f`, there are twenty-four: `asking-less-as-trust-builds`, `decidable-from-repository`, `existing-audits`, `field-evidence-return`, `gap-to-change`, `github-mechanisms`, `index-forms-differ`, `licences`, `map-to-building-handoff`, `memory-rules-and-roles`, `named-solutions`, `networks-of-plans`, `one-party-directing-a-workflow`, `overlap-between-plans`, `packaging-a-rule-set`, `planning-methods-and-the-person`, `proxy-refusals`, `question-or-corpus`, `register-rules-decidable`, `revising-a-plan`, `sarif-specification`, `scriptable-review-faults`, `wayfinder-against-manuals`, `worker-hosts`. The ticket's resolution comment links the file at its commit.
- **No lock.** The map body and this file have several writers and nothing holds one writer at a time (issue 72).

## Not started

Each of these has a ticket and, as far as the tracker and the remote showed on 2026-11-30 (UTC), no work behind it.

- **The party that directs with a limited tool list** (issue 109), and the plan of the project's interface it waits on (issue 104). The session that directed the work until now is reported, by its own message to the pass that wrote this line, to stop after that pass. Nothing on the tracker names who directs next.
- **A manual from the networks-of-plans research**, the second half of issue 107: `research/findings/networks-of-plans.md` on branch `research/networks-of-plans`. No manual, branch or pull request for it exists.
- **The held-out test of kernel issue 6** (issue 113), and the refinement pass that waits on it (issue 119).
- **The kernel and the symptom index for ARA-014** (issue 126).
- **The owner's own confirmation of the D-97 ruling** (issue 123): the library change is merged (pull request 130); see the D-97 line under "State". The ticket stays open until he comments.
- **The tools and `README.md`:** `tools/mkidx.py` and `tools/vfy.py` hold twelve manuals (issue 114); `README.md` counts twelve manuals, twenty principles and thirty signs (issue 115).
- **Publishing** (issue 47).

## The owner's tasks

Things only the owner can do. No session attempts them.

- **Protect `main`** (issue 31). Until then the check is advice: pull request 120 was merged while its review said "Not ready to merge as it stands", and nothing on the pull request stood in the way.
- **The facts about the worker host that no session can read** (issue 69): four questions, the first of which is whether the host's proxy refuses a write to rulesets, branch protection or settings.
- **His own comment on issue 123** confirming the relayed words on D-97, and that the recommendation is to come with the question (`library/front/log.html`, Section 4).
- **Whether text from his private memory has reached this public repository or its tracker** (issue 127). Two phrases are known to have; a word search found nothing more and is not an audit.
- **The held-out cases.** They are on the directing session's machine only (`operations/STATE.md`, Section 6). No later session has them unless he keeps them.
- Each grilling ticket on the map resolves only on his own answer; issue 21 (the destination) comes first.

## Picking this up

1. Read this file, then the map (issue 20: its Destination and Notes), then `operations/README.md` and `operations/STATE.md`.
2. Read `library/front/KERNEL.md` before judging or changing any rule, and `library/front/read.html` Section 7 before any change under `library/`. The kernel is one manual behind: for questions to a person, read ARA-014 itself.
3. Open tickets are the open sub-issues of the map, and issues 127 and 128. Take one; do not start work that has no ticket; put the brief of any session you start on its ticket before it starts (issue 128).
4. `CLAUDE.md` binds every session. Its rule 4: "One writer at a time in `library/`. Never merge two manuals in parallel." The owner merges; a session does not.
5. On the tracker use the REST API through `gh api`. The map's Notes, "Tracker": "`gh issue` commands may fail where GraphQL is blocked; use the REST API through `gh api`." The pass that wrote this line was told that `gh pr` does not work here either; it used `gh api` for every call and tried neither command.
6. The tracker and this repository are meant to hold everything. Where this file differs from them, they win, and this file is corrected.

## Open items

- **Run something real.** Take one action class through ARA-012 Section 10 in shadow mode and publish the record. This is the largest gap.
- **A one-page "first grant" path** in ARA-012: what a first grant can skip.
- **Trust-register schema and validator**, so ARA-012 stops being prose about mechanisms.
- **A second kernel test condition:** words opened on demand must not rise from one issue to the next. The word limit was removed; nothing yet penalises growth.
- **A refinement pass** on the kernel: move text down a level where the held-out test still passes (issue 119).
- **A new manual, "the library in use":** field-evidence status per rule, the feedback record, how a gap becomes a change, the audit procedure by scale.
- **The audit itself,** read-only first. Build from what exists before designing anything new. The research on issue 23 (reading only, nothing installed or run) found no existing audit that carries rules like the handbook's, and named five things that could be built from as they are: skillsaw, SARIF 2.1.0, Conftest, agnix and the Agent Compatibility CLI. The published "correct" skill (`pstack/skills/correct/SKILL.md` in `cursor/plugins`) is not one of them: it changes the repository, so it is not an audit, and it carries no rule set. Its four levels, in its own words as issue 23 quotes them, are architecture; types, or a lint or CI check; a test of the behavior; docs or agent rules last. This item used to give them as "design, then static checks, then verification, then prose". Those are not the skill's words; the tier names match the slide named under "Smaller" below, which was never seen.
- **Licence and contribution process.**
- **Smaller:** which registers a one-person session keeps; the second party for solution and change tests at Span 1; the "shown to leave no loss" step in ARA-012 Section 7 rule 12 rests on one reader; the pyramid slide behind ARA-012 Section 5 was read from two write-ups and never seen; ARA-012's writer did not read ARA-004, 006 or 008 in full; no full program pass over every glossary avoid-word.
