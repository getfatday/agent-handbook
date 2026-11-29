# Which of the eight recurring review faults can a script decide?

Research for the ticket "Which of the eight recurring review faults can a script decide?" (issue 30, map issue 20). Written 2026-11-28 by one worker session.

**Status of this file.** Reading only. No script was written, and no tool named here was installed or run. Nothing below says a check works; it says what the library files hold that a check could read, and what an outside tool's own repository states. The library itself is unproven: nothing in it has been run on a real system. This file is on a throwaway branch and is not part of the library.

## Answer in brief

Of the eight faults in `HANDOFF.md`:

- **Two a script can decide exactly:** find-and-replace damage inside links (7), and wrong counts on front pages (8) once each count is registered against the thing it counts.
- **Three a script can only flag for a person:** a new name that collides with a glossary term or an avoid-word (3), a counted list with a different number of parts in different places (4), and synthesis not marked as synthesis (6). Each has one narrow sub-case that is exact.
- **Three need a person (or a judge that only advises):** a rule stricter than the rule it cites with no D number (1), evidence stated more strongly than the source was read (2), and a worked example that breaks the manual's own rule (5). For 1 and 2 a script can decide a narrower neighbouring fault, not the fault itself.

So "each should become a script" (`HANDOFF.md`) holds for two of eight as written, for three more as a flag that a person clears, and not for three.

**One finding cuts across all eight.** ARA-001 Section 5 asks that an enforcer is made to "fail on a real past fault". The repository's history holds one commit per pass, each made after the review's fixes ("reviewed and fixed" in the commit subjects). The faulty text the reviewers saw is therefore not in the history. I found **one** past fault whose faulty text is still in a commit (fault 4, the two forms of the glossary, below). For the other seven, the past instances are descriptions in transcripts and the log; a check could only be made to fail on a reconstruction of them, which is weaker than ARA-001 asks.

## How sources were read

Every claim carries one of these:

- **[local]** a file of this repository at `origin/main` commit `58f0a03`. "in full" means the whole text was displayed; "in part" means a line range or keyword search and the claim is limited to what that showed; "counted" means an ad hoc one-line pattern count run in the shell, not kept, and not checked by a second method.
- **[history]** the same pattern count run against earlier commits with `git grep` or `git show`.
- **[clone]** an outside tool's own repository, shallow-cloned 2026-11-28 and opened with shell tools. Commit given once per tool. Nothing in a clone was installed or run.

No web page was fetched. No claim rests on a model-written extract.

Local files read:

| File | How |
|---|---|
| `HANDOFF.md`, `CLAUDE.md` | in full (first from the `add-library-check` checkout, then the difference to `origin/main` was displayed: the fault list is identical; `main` lacks the "Guards" section) |
| `library/front/KERNEL.md` | Sections 0 to 2 up to principle 17 in full; the rest not read |
| `library/front/read.html` | in full, as text with markup stripped |
| `library/front/log.html` | in full, as text with markup stripped. Rows D-01 to D-90 were displayed with each row cut at 1,500 characters, so the ends of the longest rows (D-78, D-84, D-85 among them) were not seen |
| `library/sessions/s1/manual.html` Section 5 | in full |
| `library/sessions/s7` to `s12` and `k1`, `transcript.md` | in part: the sections on the review and on what the coordinator listed, found by keyword; the rest not read |
| `library/sessions/s1` to `s6`, `transcript.md` | keyword search for "review" only |
| manuals, `sources.html`, `GLOSSARY.md`, `glossary.html`, `index.html` | not read as prose; pattern counts and short samples only |
| `tools/chk.py`, `mkidx.py`, `vfy.py`, `vfy2.py`, `sec.py` | in full (lines over 600 characters cut) |
| `library/sessions/*/report*.md`, `research/drafts/` | not read |

## The table

"Decides" is one of: **exact** (a script's yes or no is the answer), **heuristic** (a script flags, a person decides each flag), **person only** (no script reading the files can find the fault; a judge could advise, and by ARA-005 Section 10 a judge with no calibration record does not block).

| # | Fault (`HANDOFF.md`) | Decides | Files a script would read | Named past instance | Existing tool |
|---|---|---|---|---|---|
| 1 | A rule stricter than the rule it cites, with no D number | **Person only.** Exact only for two neighbours: (a) a D number used in a manual that has no row in the log, or the reverse; (b) a sentence that itself says "stricter than" with no D number near it | Each `sessions/sN/manual.html` (rule text, citations of the form "ARA-00N Section X, rule Y", the "Resolved differences" section); `front/log.html` Section 3 | D-90: ARA-012's rule on a model or release change is stricter than ARA-007 Section 4, rule 8, and D-90 "was added" after the review of the twelfth pass (log Section 12; `s12/transcript.md` Section 7, item 2). Also `s8/transcript.md` Stage 3: "Three rules of Section 3 that widened ARA-001 checks are now marked as new rules". Faulty text not in history | None found that decides it. Vale's `conditional` rule type could hold neighbour (b) only |
| 2 | Evidence stated more strongly than the source was read | **Person only.** Heuristic for one neighbour: a figure in a manual that appears nowhere in its report or Appendix A | `sessions/sN/manual.html`; `sessions/sN/sources.html` (A1 basis, A3 figures, A8 not verified); `sessions/sN/report*.md`. The source pages themselves are not in the repository | ARA-009 Section 5, rule 13 "had said that one paper compared at equal time; the paper made what the experiments used equal, and not the tokens" (`s9/transcript.md`, Stage 3, Evidence). Also seven places in ARA-007 (`s7/transcript.md`, B5) and two statements in ARA-011 (`s11/transcript.md` Section 8). Faulty text not in history | None found |
| 3 | A new name that collides with a glossary term or an avoid-word | **Heuristic.** Exact for one sub-case: a newly added headword or capitalised value name that is spelled the same as an existing one | `front/GLOSSARY.md` (205 headwords as `**Term**:`, 205 `_Avoid_:` lines) [counted]; the added lines of the changed manual; the capitalised value names already in the manuals | N-29: the first form of ARA-012 used "notice", "stand-in", "permission" and "controls"; "The review of the twelfth pass found the four" (log Section 2). Also `s9/transcript.md` Stage 3, Names, and `s7/transcript.md` item 7. Faulty text not in history | Vale (`Vale.Avoid`, `Vale.Terms`) and textlint-rule-terminology match the words. Neither knows which sense a word is used in |
| 4 | A counted list with a different number of parts in different places | **Heuristic** in prose. **Exact** for one sub-case: the two forms of one page holding different numbers of entries | Each manual and front page: a number word followed by a noun, and the list or table it names; `front/GLOSSARY.md` against `front/glossary.html`, `KERNEL.md` against `kernel.html`, `SYMPTOMS.md` against `symptoms.html` | **In history.** "Terms that look alike": the glossary page had three rows that the plain-text glossary lacked; the eleventh pass found it (log Section 10). At commit `a9c5b5d` the plain text has about 39 entries and the page 42 rows; at `a436588` both have 51 [history, counted; the plain-text figure is a split on full stops, so approximate]. A check of the two forms can be made to fail on `a9c5b5d` | None found. In this repository `tools/vfy.py` and `vfy2.py` compare the two forms of the kernel and of the symptom index, not of the glossary, and print without failing |
| 5 | A worked example that breaks the manual's own rule | **Person only** | The "Worked example" section of each manual, its register rows, and every rule of every manual the example touches | ARA-010 Section 13 and the worked example of ARA-011 each had a session class "with all three of the rule TWO OF THREE and no person" (`s10/transcript.md` Section 8; `s11/transcript.md` Section 8). Faulty text not in history | None found |
| 6 | Synthesis not marked as synthesis | **Heuristic.** Exact for one sub-case: Appendix A2 names a section as synthesis and that section of the manual carries no mark | `sessions/sN/sources.html`, the section headed "A2 What is synthesis"; `sessions/sN/manual.html`, the strings "Synthesis" and "New here" | `s8/transcript.md` Stage 3: "Synthesis marks were added in the manual text where Appendix A2 already had them". `s11/transcript.md` Section 8: "Fifteen rules got the mark 'New here. Synthesis.'" Faulty text not in history. A candidate still in the files is given below | None found |
| 7 | Find-and-replace damage inside links | **Exact** | Every `href` in every `.html` under `library/`; the list of ids in the `LIBRARY` table of `library/index.html` (which `chk.py` already extracts); the link text beside each `href` | **None found for links.** Nearest: "Two words in the log that a replace had damaged were restored" (`s10/transcript.md` Section 8), which is words, not links, and "a reference that resolves to the wrong manual" as a kind of fault in the coordinator's list (`s10/transcript.md` line 62), with no place named. No commit holds such a link (below) | lychee and HTMLProofer check that a fragment exists in the target page. They do not fit as they are: see below. None found for "link text names a different manual than the target" |
| 8 | Wrong counts on front pages | **Exact** for each count that is registered against the thing it counts. Finding the count statements in prose is heuristic | `front/read.html`, `unified.html`, `kernel.html`/`KERNEL.md`, `glossary.html`/`GLOSSARY.md`, `symptoms.html`, `log.html`, `index.html`, `HANDOFF.md`; and what each count counts (headwords, manuals in `index.html`, rows of each register and fault table, D and N rows of the log) | **None found** with a place named. The fault kind is in three coordinator lists (`s8`, `s9`, `s10` transcripts) but `s8/transcript.md` Stage 3 records that review as finding "no broken page and no wrong count". Nearest: "Its counts and the rows of the register were corrected" for the worked example of ARA-010 (`s10/transcript.md` Section 8), which is a manual, not a front page | None found that checks a stated count. Existing practice is to generate the number, not check it: `tools/mkidx.py` here; `hack/verify-toc.sh` in kubernetes/enhancements |

## Notes per fault

### 1. Stricter rule, no D number

What the files give a script: citations in a fixed form, and a "Resolved differences" section per manual. What they do not give: any mark of how strict a rule is. Whether rule A asks more than rule B is a reading of two sentences.

The two exact neighbours:

- D numbers in manuals against rows of the log. Not checked today by any tool here.
- The word "stricter". It occurs seven times in the twelve manuals [counted]; five of those have a D number within 500 characters; the two without are not statements about a cited rule (ARA-009 "a stricter check in the pipeline"; ARA-012 "the stricter reading stays"). So the declared cases already carry numbers. The fault the review finds is the undeclared case, where the manual does not say "stricter" at all. A script cannot see that.

Outside tool: Vale's `conditional` rule type. `internal/check/conditional.go` [clone, in full to line 200]: "Conditional ensures that the present of First ensures the present of Second", looked for "in the same block as First" unless a scope is named. That could hold "a block that says 'stricter than' also names a D number". It does nothing for the undeclared case.

### 2. Evidence stronger than the source was read

The source pages are not in the repository, and the library's own record says most were read through a tool that writes a summary (for example `s8/sources.html` A1, sampled: "Each page was read through a tool that makes a summary of the page"). A script has the manual sentence and, at best, the appendix line about how the source was read. Deciding that the sentence says more than the reading allows is a judgment.

Neighbour a script can flag: a number in a manual that appears in neither the report nor Appendix A3 or A8. The coordinator's list for the tenth pass names it as its own kind: "a figure that is not in the report or in A8" (`s10/transcript.md` line 62). Heuristic, because numbers are written in several forms and many numbers in a manual are not evidence figures.

ARA-005's own split applies: a command can confirm that a pointer opens and a quote matches; that "shows that the source exists, not that it supports the claim" (kernel, principle 12, citing ARA-005 Sections 4 and 6).

### 3. Name collision

The glossary is regular enough to read by program: 205 lines of the form `**Term**:` and 205 lines of the form `_Avoid_:` in `GLOSSARY.md`, 205 `<dt` in `glossary.html` [counted].

Why matching avoid-words is not exact:

- The avoid lines hold 702 entries, 577 distinct [counted]. 183 of the distinct words occur in the twelve manuals, 8,691 times in all [counted, whole-word, case ignored, optional plural "s"]. The commonest are plain words: "state" 521, "test" 432, "run" 396.
- 38 avoid-words are themselves glossary terms ("owner", "claim", "layer", "plan", "judge" among them) [counted]: the line means "not for this thing", not "never".
- 14 entries carry a qualifier in words, such as "test (as a general word)" or "note (for a record; a note is one statement in a memory)" [counted]. The log says why one was written that way: "so that a search for the word can be decided" (Section 10).

"Read first" Section 7, rule 10 already describes the person's part: "A result is a fault, or a use that is not a term. Decide which." And the log records that the program half was never done: "A search for each word of each avoid line by a program was not done" (N-29; same in `s12/transcript.md` Section 8).

The exact sub-case: the fault as `HANDOFF.md` words it is about a *new* name. A script that reads only the added lines of a change, and compares each added headword and each added capitalised value name with those already in the library, gives a yes or no on "spelled the same". A person still decides whether the reuse is the same meaning: the log shows deliberate reuse ("NOT REVERSIBLE and READ ONLY are used with the meaning that ARA-005 and ARA-007 give them", Section 8). So an allow-list is needed, and the allow-list is a person's decision.

Outside tools:

- Vale, `github.com/errata-ai/vale` at `e2c4d97` (2026-11-28), MIT [clone]. `internal/check/definition.go` lines 115 to 180 [in part]: built-in rules `Vale.Avoid` (extends `existence`, message "Avoid using '%s'.") and `Vale.Terms` (extends `substitution`, "Use '%s' instead of '%s'."). `internal/core/format.go` line 156 lists `.html` among its formats [one line]. Test files sit beside each check (`existence_test.go`, `substitution_test.go`, `conditional_test.go`) [listing only; not opened]. The README's first 60 lines [read] call it "A command-line linter for prose" that runs "entirely offline".
- textlint-rule-terminology, `github.com/sapegin/textlint-rule-terminology` at `b866c04` (2025-11-20) [clone, README first 70 lines]: a list of terms and replacements, customisable.

Both would produce the 8,691-hit problem unless given per-word exceptions. Not run; the figure is from my own count, not from either tool.

### 4. Counted list with different numbers in different places

Two different things sit under this name.

- **Prose against list.** "Six kinds of residue" in one place and a list of five in another. A script must find the number, find the noun, find the list. A rough pattern over the front pages returned real counts mixed with noise ("ARA-001 layers" read as a count of layers; section numbers read as counts) [counted, one pattern, front pages only]. Heuristic. The twelfth pass did this check by hand and listed twelve counts (`s12/transcript.md` Section 8).
- **Form against form.** One page in two forms with different numbers of entries. Exact. This is the one fault with its faulty text in history: see the table. `vfy.py` and `vfy2.py` already do a word-for-word comparison for the kernel and the symptom index. Neither reads the glossary, and neither exits with a failure: there is no `exit` in `vfy.py`, `vfy2.py` or `mkidx.py` [searched], so a difference is a printed line that a session must read.

### 5. Worked example breaks the manual's own rule

Both named instances are the same rule (TWO OF THREE, ARA-002 Section 9) broken by a worked example in a later manual. The example is prose and tables; the rule is a sentence in another manual. A script would need each rule in a form it can evaluate and each example as data. Neither exists. `HANDOFF.md` lists a "trust-register schema and validator" as an open item; if registers got schemas, the register rows of a worked example could be checked against the register's own "row that is not permitted" rules. That is a different piece of work and would cover only the register rows, not the narrative.

### 6. Synthesis not marked

Appendix A2 exists under the heading "A2 What is synthesis" in `sources.html` for sessions 2 to 11; session 12 words the heading differently and lists rows by ground, not by section; session 1 has none [counted from headings]. Rows that name a "Section N": 6, 10, 14, 11, 12, 32, 23, 23, 24, 19 for sessions 2 to 11 [counted].

The exact sub-case is section level: A2 names Section N, and Section N of the manual has no mark. Below section level the rows are free text ("Section 2, the four content classes"), so matching a row to one rule is heuristic. And a script cannot find synthesis that A2 also leaves out; that is the person's part.

**A candidate still in the files.** The string "synthesis" (any case) occurs 0 times in the manuals ARA-003, ARA-004 and ARA-006, and once each in ARA-002 and ARA-005, while their A2 sections name 10, 14, 12, 6 and 11 sections [counted]. Manuals from ARA-008 on carry 21 to 72 marks. I did not read those five manuals, so I do not say this is a fault: they may mark it in other words, and the rule may be held to apply only from the eighth pass. If the owner rules that it is a fault, it is a real instance a section-level check could be made to fail on today.

### 7. Find-and-replace damage inside links

Why it is exact. Links inside the library are fragments such as `#s5-manual`. `library/index.html` resolves them in script from `location.hash` against its `LIBRARY` table (lines 260 and 280) [in part]. So "does this link open" is "is this fragment an id in that table". At `origin/main` every internal `href` value is one of 21 distinct fragments, and all 21 are ids in the table [counted]. A second exact check: all 3,658 links to a manual have the form `<a href="#sN-manual">ARA-00M</a>`, and N equals M in every one [counted].

No past instance in history: the same two counts over eleven commits from `49c578b` to `7430bd0` gave no mismatch and no unknown fragment [history]. Those commits are all after review, so this says only that no damaged link was committed.

Why the outside link checkers do not fit as they are:

- lychee, `github.com/lycheeverse/lychee` at `f10ac27` (2026-11-12), MIT or Apache [clone, README lines 257 to 288 and 625 to 634]: `--include-fragments` enables "the checking of fragments in links", with `anchor-only` for fragments "like `#section`".
- HTMLProofer, `github.com/gjtorikian/html-proofer` at `9357d77` (2026-10-16), MIT [clone, README by keyword]: checks "Whether your internal hash references (`#linkToMe`) are working"; option `check_internal_hash`.

Both look for the fragment as an anchor in the target document. Here the target is a route, not an element id: no file holds `id="s5-manual"`. I infer from that reading, without running either, that both would report every internal link as broken or check nothing useful. The check would be built from `chk.py`, which already pulls the `LIBRARY` list out of `index.html`.

A limit: this decides damage inside the `href` and a mismatch between link text and target. It does not decide a replace that damaged plain words outside a link, which is what the one recorded instance was.

### 8. Wrong counts on front pages

Counts that can be tied to something countable today, with today's values agreeing [counted]:

- "205 terms" (`HANDOFF.md`, `glossary.html`) against 205 headwords in each form of the glossary. The same held at seven earlier commits: 148, 166, 171, 183, 189, 199, 205 stated and counted alike in both forms [history].
- "247 fault rows" and "99 rules" (`symptoms.html`): `mkidx.py` computes them from the manuals and writes them into the page, so the page cannot disagree with the program that made it.

Counts that would each need a hand-written line saying what they count: "sixty-two decisions", "twelve registers", "fifteen scales", "thirty signs", "thirty terms" (of the kernel), "twenty principles", "nine patterns". Once such a line exists, the check is exact. Finding count statements without one is the heuristic of fault 4.

Existing practice, both read in clones, neither run:

- Generate, do not check. The "correct" skill, `github.com/backnotprop/pstack` at `942df8d`, `skills/correct/SKILL.md` line 19 [one line]: "Replace hand-synced lists with one source of truth." `hack/verify-toc.sh` in `github.com/kubernetes/enhancements` at `a94b303` (2026-11-26) [first 35 lines]: regenerates each table of contents in dry-run mode and fails if it differs.
- A house script with tests. `check-peps.py` in `github.com/python/peps` at `c245830` (2026-11-26) [first 60 lines, the list of function names, lines 359 to 371]: "Check PEPs for common mistakes", one small validator per header field; test files under `pep_sphinx_extensions/tests/pep_lint/` [listing only]; wired as a pre-commit hook (`.pre-commit-config.yaml` lines 133 to 136). It shows the form a corpus-specific check takes elsewhere. It checks none of the eight faults.

## What `HANDOFF.md` states that these findings do not support

1. **"Faults the review finds every time."** Not shown by the library's own record. The coordinator's lists in the transcripts are of eight kinds (eighth pass), eleven (ninth), fourteen (tenth) and fifteen (eleventh), and are not the same eight as `HANDOFF.md`. The review of the eighth pass is recorded as finding "no wrong count". "Find-and-replace damage inside links" appears in no transcript section I read; the one recorded replace damage was to two words in the log.
2. **"Each should become a script."** Three of the eight cannot, as worded: 1, 2 and 5.
3. **Step 5, "verified word for word by `tools/vfy.py`".** True of what it compares, but `vfy.py` prints and never exits with a failure, so the verification is a session reading its output. On `origin/main` the same is true of `chk.py`: it has no failing exit. (The version that fails is on the open branch `add-library-check`.)
4. **The "Guards" section** is not in `HANDOFF.md` on `origin/main`; it is on the branch `add-library-check`. The map's notes already say `main` has no workflow.

## Looked for and not found

- A past instance of a damaged link, in transcripts (keyword search: replace, link, href, damage) and in eleven commits.
- A past instance of a wrong count on a front page with its place named.
- The pre-review text of any pass. History has only the post-review commit of each.
- The reviewers' own lists of findings. The transcripts hold the worker's summary of what it changed, not the review. So every "past instance" above is the worker's account of a fix.
- An existing tested tool for faults 1 (as worded), 2, 4, 5, 6 and 8. "None found" means: none among Vale, lychee, HTMLProofer, textlint-rule-terminology, markdown-link-check (cloned, README headings only), the PEP and KEP check scripts, and this repository's five tools. No wider search was made; the ticket is local reading with no web.

## Not read, not verified

- No tool was run, so no statement about what Vale, lychee or HTMLProofer would report on this library is tested.
- The manuals were not read as prose. Every figure marked [counted] is one pattern run once, with no second method.
- The ends of the longest log rows; kernel principles 18 to 20 and Sections 3 to 7; transcripts of sessions 1 to 6 beyond one keyword; all research reports and drafts.
- Vale's test files were listed, not opened; "tested" for Vale rests on their presence and a test badge in its README.
- Whether the five early manuals mark synthesis in other words (fault 6 candidate).

## New questions

1. Is "made to fail on a real past fault" (ARA-001 Section 5) met by a reconstruction of a fault from a transcript's description, when the faulty text was never committed? Seven of the eight faults have nothing else.
2. Should a pass commit its text before review as well as after, so that the next fault of each kind leaves text a check can be made to fail on?
3. Do ARA-002 to ARA-006 fall under "synthesis marked in the manual", or only manuals from the eighth pass on?
4. For the three person-only faults, what holds them: a judge that advises, the independent reviewer as now, or nothing until a schema exists (fault 5)?
5. Should the front-page counts be generated from the files (as the symptom index already is) instead of checked?
