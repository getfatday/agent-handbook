# Handoff

Carry-over for any session, human or agent, that picks this work up. Written 2026-11-28; corrected 2026-11-29 on issue 68, which lists what earlier wording got wrong. Update it at the end of every working session. Decisions and research findings are not kept here: they are on the tracker (see "The map and the tracker").

## State

- **Library:** thirteen manuals, ARA-001 to ARA-013. Kernel (ARA-000-K) issue 6. Symptom index (ARA-000-S) issue 4. Front pages (read, unified, log) issue 10. Glossary issue 9, 206 terms.
- **Next free numbers:** difference D-97, term decision N-34. Check `library/front/log.html` before using either.
- **Published copy:** https://claude.ai/artifact/VtswaFtAK3ueEgGWfpKj1E. Until this repository builds it, the page is published by hand from `library/`.
- **Nothing has been run on a real system.** Every score below is a reading test or a rubric review.
- **Pull requests:** five merged (1, 2, 73, 111 and 112). One open besides the one that wrote this line: 120, "Add ARA-014: which questions of an agent go to a person (first half of #107)", branch `ara-014-when-to-ask`, `check` passed on `0d93077`, not merged. As of 2026-11-29 with `main` at `8223040`.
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

A new manual has been made in this order, one at a time, never in parallel. The order is for a new manual only. It is not a path for a correction or a reported gap, and it has no intake: no step says where a report arrives or who accepts it. How a reported gap becomes a reviewed change is not decided (issue 39), nor is whether "the library in use" is made by this order (issue 49).

1. **Blind research.** A session is given the question and the scales, not the library.
2. **Merge.** The same session then reads the library and adds one manual (manual, sources, transcript), citing overlap instead of repeating it.
3. **Independent review.** A session that did not write it checks consistency, evidence, the rest of the library, terms, front pages and intent.
4. **Fixes**, verified against the text before being applied.
5. **Mechanical checks:** `python3 tools/chk.py library`. The symptom index is made by `tools/mkidx.py`. `tools/vfy.py` compares each row of the symptom index with its manual, and the two forms of the index and of the kernel with each other. It only prints: it has no failing exit, so nothing stops when it reports a difference. Run on `main` at `a7d73a1` on 2026-11-29 it printed "cells not found 0", then "index forms: words 9068 9650 DIFFER" and a list of differences between the two kernel forms, and exited 0. Whether those differences are in the pages or come from how the script splits words was not examined. As committed, `tools/mkidx.py` and `tools/vfy.py` hold the section numbers of twelve manuals. The symptom index of issue 4 was made and compared on 2026-11-29 with local copies that read thirteen; the copies are not in this repository, and `library/sessions/k1/sources.html`, A10 says what was changed in them. Run on that index, `tools/vfy.py` as committed stops with `KeyError: 13`.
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

- `.github/workflows/library-check.yml` is on `main`. Its `check` job runs `python3 tools/chk.py library` on every `pull_request` event and on every push to `main`. On 2026-11-29, with `main` at `2e26d7f` and before the pull request that wrote this sentence, eight runs existed, and all eight passed: five on pull requests (one on 2, one on 73, three on 111) and three on pushes to `main` (`a7d73a1`, `f0fd4a0`, `2e26d7f`). Pull request 1 was merged before the workflow existed and had no check.
- `tools/chk.py` exits 1 on any of three faults: unbalanced markup in an `.html` file; active content (a script, an event-handler attribute, a `javascript:` address, an `iframe` or a `form`) in an `.html` file other than an `index.html`; a file the index lists that is missing. It needs `node` to read the index. Seen on 2026-11-29: exit 0 on the library; exit 1 on a copy with two unclosed tags added to one page. The other two faults were not tried that day; pull request 2 says the script was seen to fail on 2026-11-28 on a copy with one file deleted and one page broken. It does not check any of the eight review faults listed above.
- `main` is not protected: GitHub reports `protected: false` and no rulesets. So the guard is advisory: nothing stops a direct push. Setting protection (pull request required, this check required) is the owner's alone to do (issue 31). Because every session acts with the owner's admin rights, protection is not known to hold against a session even once set (issues 27 and 54).
- The first commits to `main`, up to `7430bd0` (the initial load, README, this file, `CLAUDE.md`), were pushed directly, with no pull request and no check run. They have not been independently reviewed; whether they will be is not decided (issue 52).
- The owner decides each merge; agents do not merge. GitHub records the five merged pull requests (1, 2, 73, 111 and 112, as of 2026-11-29 with `main` at `8223040`) as merged by `getfatday`, the account sessions also act through, so the record alone does not show that a person merged.

## The map and the tracker

- **The map.** Planning is run on GitHub issue 20 of this repository (label `wayfinder:map`): a destination, notes that every session reads, one line for each closed ticket under "Decisions so far", and what is not yet specified. Its tickets are sub-issues of it. The map makes decisions; no ticket on it edits `library/`. Its Destination is provisional until the owner confirms it (issue 21).
- **"Resolved when".** Every ticket body has a section `## Resolved when` that states the evidence that must appear on the ticket for its resolution to count. A resolution is judged from the tracker alone, against that section, whatever the session reports.
- **Research findings** are not on `main`, where `research/` holds only `drafts/`. Each research ticket pushed one file, `research/findings/<name>.md`, to a branch `research/<name>` that has no pull request and is not to be merged. As of 2026-11-29, with `main` at `2e26d7f`, there are twenty-four: `asking-less-as-trust-builds`, `decidable-from-repository`, `existing-audits`, `field-evidence-return`, `gap-to-change`, `github-mechanisms`, `index-forms-differ`, `licences`, `map-to-building-handoff`, `memory-rules-and-roles`, `named-solutions`, `networks-of-plans`, `one-party-directing-a-workflow`, `overlap-between-plans`, `packaging-a-rule-set`, `planning-methods-and-the-person`, `proxy-refusals`, `question-or-corpus`, `register-rules-decidable`, `revising-a-plan`, `sarif-specification`, `scriptable-review-faults`, `wayfinder-against-manuals`, `worker-hosts`. The ticket's resolution comment links the file at its commit.
- **No lock.** The map body and this file have several writers and nothing holds one writer at a time (issue 72).

## Open items

- **Run something real.** Take one action class through ARA-012 Section 10 in shadow mode and publish the record. This is the largest gap.
- **A one-page "first grant" path** in ARA-012: what a first grant can skip.
- **Trust-register schema and validator**, so ARA-012 stops being prose about mechanisms.
- **A second kernel test condition:** words opened on demand must not rise from one issue to the next. The word limit was removed; nothing yet penalises growth.
- **A refinement pass** on the kernel: move text down a level where the held-out test still passes.
- **A new manual, "the library in use":** field-evidence status per rule, the feedback record, how a gap becomes a change, the audit procedure by scale.
- **The audit itself,** read-only first. Build from what exists before designing anything new. The research on issue 23 (reading only, nothing installed or run) found no existing audit that carries rules like the handbook's, and named five things that could be built from as they are: skillsaw, SARIF 2.1.0, Conftest, agnix and the Agent Compatibility CLI. The published "correct" skill (`pstack/skills/correct/SKILL.md` in `cursor/plugins`) is not one of them: it changes the repository, so it is not an audit, and it carries no rule set. Its four levels, in its own words as issue 23 quotes them, are architecture; types, or a lint or CI check; a test of the behavior; docs or agent rules last. This item used to give them as "design, then static checks, then verification, then prose". Those are not the skill's words; the tier names match the slide named under "Smaller" below, which was never seen.
- **Licence and contribution process.**
- **Smaller:** which registers a one-person session keeps; the second party for solution and change tests at Span 1; the "shown to leave no loss" step in ARA-012 Section 7 rule 12 rests on one reader; the pyramid slide behind ARA-012 Section 5 was read from two write-ups and never seen; ARA-012's writer did not read ARA-004, 006 or 008 in full; no full program pass over every glossary avoid-word.
