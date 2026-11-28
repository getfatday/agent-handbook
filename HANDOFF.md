# Handoff

Carry-over for any session, human or agent, that picks this work up. Written 2026-11-28. Update it at the end of every working session; it is the only memory this project has.

## State

- **Library:** twelve manuals, ARA-001 to ARA-012. Kernel (ARA-000-K) issue 5. Symptom index (ARA-000-S) issue 3. Front pages (read, unified, log) issue 9. Glossary issue 8, 205 terms.
- **Next free numbers:** difference D-91, term decision N-30. Check `library/front/log.html` before using either.
- **Published copy:** https://claude.ai/artifact/VtswaFtAK3ueEgGWfpKj1E. Until this repository builds it, the page is published by hand from `library/`.
- **Nothing has been run on a real system.** Every score below is a reading test or a rubric review.

## Test record

| Test | Result |
|---|---|
| Held-out cases 1 and 2 (33 seeded faults each), kernel issue 2 | Full library 33/33 both. Kernel first 33/33 both. Kernel only 32/33 and 28/33. |
| Held-out case 3 (33 faults, 20 on trust and risk; 8 decoys), kernel issue 4 | Full library 33/33, 8 decoys cleared. Kernel first 33/33, 8 cleared, about 14,300 words opened. Kernel only 31/33 plus 1 in part, 1 false positive. |
| Rubric review (16 questions, /32) | 21 (six manuals), 26 (eleven), 28 (eleven, kernel first), 27 (twelve, kernel issue 5). |

Limits of this record: the cases were written by sessions that had read the manuals; the coordinator who directed fixes also graded the readers; kernel issues 3 and 5 are each one repair past the issue that was tested. The held-out cases and their answer keys are deliberately not in this repository.

## How a change is made

The binding rules are in `library/front/read.html` Section 7. In short: glossary first; add at the ends; never renumber; a D number for every place a new rule differs from or is stricter than an existing one; an N number for every term decision; raise issue numbers; add log rows. `GLOSSARY.md` and `glossary.html` must hold the same content, as must both forms of the kernel and of the symptom index.

A new manual has been made in this order, one at a time, never in parallel:

1. **Blind research.** A session is given the question and the scales, not the library.
2. **Merge.** The same session then reads the library and adds one manual (manual, sources, transcript), citing overlap instead of repeating it.
3. **Independent review.** A session that did not write it checks consistency, evidence, the rest of the library, terms, front pages and intent.
4. **Fixes**, verified against the text before being applied.
5. **Mechanical checks:** `python3 tools/chk.py library`. The symptom index is made by `tools/mkidx.py` and verified word for word by `tools/vfy.py`.
6. **Kernel and symptom index** updated from the reviewed manual's words.
7. **Held-out test** of the new kernel issue; repairs from what readers lacked.
8. Commit, then publish.

## Faults the review finds every time

These recur on every pass. They are rules with no enforcer, and each should become a script:

- a rule stricter than the rule it cites, with no D number
- evidence stated more strongly than the source was read
- a new name that collides with a glossary term or an avoid-word
- a counted list with a different number of parts in different places
- a worked example that breaks the manual's own rule
- synthesis not marked as synthesis
- find-and-replace damage inside links
- wrong counts on front pages

## Where our own process breaks the handbook

- The checks above are a reviewer's memory, not a mechanism (ARA-001).
- Publishing to a public page is an outside-reaching action with no trust-register row, no stated bound and an untested rollback (ARA-012).
- Writer, reviewer and grader are the same model, and the coordinator grades its own direction (ARA-005).
- Until this repository, the working copy lived in one session.

The library under `library/` is complete: every file its index lists is present, and the sixteen files recovered from the published page on 2026-11-28 were checked against the page's checksums.

## Guards

- `tools/chk.py library` runs on every pull request and on `main` (`.github/workflows/library-check.yml`). It fails on unbalanced markup, active content in a page, or a file the index lists that is missing. It was seen to fail on a deliberately broken copy on 2026-11-28. It does not check any of the recurring review faults listed above.
- Until `main` is protected in the repository settings (pull request required, this check required), the guard is advisory: nothing stops a direct push. Only the repository owner should set that.
- The first commits to `main` (the initial load, README, this file, `CLAUDE.md`) went in with no review and no check. They have not been independently reviewed.
- Merging is by the owner's approval, each time.

## Open items

- **Run something real.** Take one action class through ARA-012 Section 10 in shadow mode and publish the record. This is the largest gap.
- **A one-page "first grant" path** in ARA-012: what a first grant can skip.
- **Trust-register schema and validator**, so ARA-012 stops being prose about mechanisms.
- **A second kernel test condition:** words opened on demand must not rise from one issue to the next. The word limit was removed; nothing yet penalises growth.
- **A refinement pass** on the kernel: move text down a level where the held-out test still passes.
- **A new manual, "the library in use":** field-evidence status per rule, the feedback record, how a gap becomes a change, the audit procedure by scale.
- **The audit itself,** read-only first. Build from what exists (for code, the published "correct" skill pattern: design, then static checks, then verification, then prose) before designing anything new.
- **Licence and contribution process.**
- **Smaller:** which registers a one-person session keeps; the second party for solution and change tests at Span 1; the "shown to leave no loss" step in ARA-012 Section 7 rule 12 rests on one reader; the pyramid slide behind ARA-012 Section 5 was read from two write-ups and never seen; ARA-012's writer did not read ARA-004, 006 or 008 in full; no full program pass over every glossary avoid-word.
