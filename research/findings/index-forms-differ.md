# Do the two forms of the symptom index and of the kernel differ in content, and what do the check scripts miss?

Research for issue 74 of `getfatday/agent-handbook`. Written 2026-11-28 by one worker session.

## Answer in brief

- **Symptom index: the two forms do not differ in content.** `symptoms.html` and `SYMPTOMS.md` hold the same 1,031 blocks of text (headings, paragraphs, table cells, empty cells included) in the same order, character for character once whitespace is normalised. The "DIFFER" that `tools/vfy.py` prints is a fault of the script.
- **Kernel: the two forms hold the same sentences, with five classes of difference, all in how a part is set out.** One of them is a difference of words: the header row of the sign table, "No. | Sign | Open", is in `kernel.html` and not in `KERNEL.md`. The other four are punctuation that the Markdown form adds or drops (69 lines). No sentence, number, section reference or term differs. With those five classes applied, the two forms are equal block for block (217 blocks).
- **`tools/vfy.py` cannot tell either answer.** It removes HTML tags and puts nothing in their place, so words on both sides of a tag run together ("ARA-000-SISSUE"). That alone accounts for the whole difference in the index count and most of the difference in the kernel count. It exits 0 whatever it finds, prints 80 of 1,006 lines of the kernel comparison, and no workflow runs it.
- **`tools/chk.py`:** all three faults were seen to fail on made copies (exit 1). The active-content skip applies to one path in the library, `library/index.html`, where it hides one match, the page's own script. The skip, and four other gaps, let seeded faults pass with exit 0 (cases E to K below).

## What was read and run, and how

All from a clean copy of `origin/main` at commit `a7d73a1`, made with `git archive a7d73a1 | tar -x -C /tmp/t74/clean`, outside the working directory. Python 3.13.18, node v22.23.5.

| Source | How read |
|---|---|
| `tools/chk.py` (35 lines), `tools/vfy.py` (36), `tools/vfy2.py` (19), `tools/sec.py` (9) | Full file |
| `tools/mkidx.py` (119 lines) | Lines 1 to 30 read; run once with an output directory under `/tmp` |
| `library/front/kernel.html`, `KERNEL.md`, `symptoms.html`, `SYMPTOMS.md` | Compared whole by program; read by eye only at the places listed below and the first 40 or so lines of each |
| `library/index.html` (284 lines) | Searched by pattern; lines 138 to 142 and 234 to 280 read |
| `HANDOFF.md`, `.github/workflows/library-check.yml` | Full file |

Nothing under `library/` or `tools/` was changed; `git status` in the worktree showed no change before the findings file was added. The comparison programs were written and kept under `/tmp/t74/work`, outside the repository, and are not in this branch. Their method is stated below so it can be done again. The made copies for `chk.py` were under `/tmp/t74/cases`.

Limits: one session, one reading. The comparison method is mine and nobody checked it. "Same content" below means the same visible text; it does not cover styling, and the links are treated separately.

## 1. The scripts as they stand

Command, run in `/tmp/t74/clean`:

```
$ python3 tools/vfy.py library
fault rows 247 register rules 99 cells not found 0
index forms: words 9068 9650 DIFFER
3 [] []
kernel forms: words 5565 5628
--- 
+++ 
@@ -2,9 +2,12 @@
 start
 here
 DOC
-ARA-000-KISSUE
-52026-11-28VENDOR-NEUTRAL
-0Opening
+ARA-000-K
+ISSUE
+5
+2026-11-28
+VENDOR-NEUTRAL
+Opening
 This
 library
 is
@@ -171,7 +174,7 @@
 manual
 is
 correct.
-1What
+What
 this
 page
 is
@@ -375,7 +378,8 @@
 STATE
 OF
 THE
-TESTSThe
+TESTS
+The
 load
 of
 this
@@ -501,7 +505,7 @@
 are
 not
 tested.
-2Twenty
+Twenty
 principles
 A
 principle
@@ -547,7 +551,7 @@
 from
 records.
 THE
-WORK
+WORK.
 1
 TEST
 FIRST
@@ -768,7 +772,7 @@
 THAT
 WORK
 IS
-DONE
+DONE.
 3
 A
 CLAIM
@@ -1166,7 +1170,7 @@
 PARTIES
 AND
 THE
-PERSON
+PERSON.
 7
 ONE
 WRITER
@@ -1433,7 +1437,7 @@
 READS
 AND
 ACTS
-THROUGH
+THROUGH.
 10
exit 0
```

(84 lines of output; the last line above is the shell's report of the exit result.) The repository's second script, which the ticket does not name:

```
$ python3 tools/vfy2.py library
front/kernel.html 5836 5836 DIFFER
---  +++  @@ -3881,5 +3881,5 @@  to  ARA- -007 +007,  ARA-  010
front/symptoms.html 9684 9684 SAME

exit 0
```

And the index made again from the manuals by the repository's own program, into a directory outside the repository:

```
$ python3 tools/mkidx.py library /tmp/t74/mk     -> exit 0
$ cmp /tmp/t74/mk/symptoms.html library/front/symptoms.html   -> exit 0 (identical)
$ cmp /tmp/t74/mk/SYMPTOMS.md  library/front/SYMPTOMS.md      -> exit 0 (identical)
```

So both committed forms of the symptom index are byte for byte what `mkidx.py` makes from the twelve manuals today.

## 2. Method of my own comparison

Each form was turned into a list of blocks. HTML: every opening or closing tag of `h1 h2 h3 p li td th dt dd div tr br ol ul table thead tbody section header article dl` ends a block; other tags are removed; entities are decoded; an empty `<td>` is kept as an empty block; `<span class="n">N</span>` becomes "N. "; the spans of the `meta` line are joined with " · ". Markdown: every non-empty line is a block with a leading `#` run or `- ` removed; a table row is split at each `|` that has no backslash before it, one block per cell, empty cells kept; the `|---|` rule lines are dropped. Runs of whitespace become one space. The two lists were compared with Python's `difflib.SequenceMatcher`, and the joined text with all whitespace removed was compared as well.

## 3. Symptom index: no difference of content

Result: 1,031 blocks in each form, the lists equal; 41,211 characters without whitespace in each, equal. No place differs. The 27 links of `symptoms.html` (25 of the form "ARA-0NN" to `#sNN-manual`, one "Appendix K", one "kernel") have no counterpart in the Markdown form; in each, the link text and its target agree.

### What in `vfy.py` accounts for "9068 9650 DIFFER"

`vfy.py` line 4, `plain()`, removes each tag with `re.sub(r"<[^>]+>","",s)`: nothing is put where the tag was. Adjacent cells and blocks therefore join into one word: "ARA-000-SISSUE", "32026-11-28VENDOR-NEUTRAL", "SymptomProbable", "DRIFTThe", "enforcer.15".

Measured with `vfy.py`'s own functions copied out: the two word lists differ at 554 places. At 552 of them the HTML words, joined, are exactly the Markdown words, joined, so the only difference is the missing space. The other 2 are the section headings: "1Fault" against "1." "Fault", and "2Rules" against "2." "Rules" (the HTML form holds the number in a `span` with no full stop; the Markdown heading is "## 1. Fault rows"). When the one change is made of putting a space where a tag was, the count for the HTML form is 9,650, the same as the Markdown form, and three words differ in their last character only ("1"/"1.", "2"/"2.", and one "K"/"K," where a comma follows a link). The 582 words of difference are all joins.

The line "3 [] []" is a second fault of the script. Line 29 prints `wa[i-5:i+8]` for the first differing position `i`. Here `i` is 3, so the slice starts at -2 and is empty. The script therefore shows nothing of the first difference.

## 4. Kernel: differences found, every one

Block comparison as it stands: 311 blocks in `kernel.html`, 217 in `KERNEL.md`. All differences fall in the classes below. After applying exactly these classes to the HTML blocks, the two lists are equal, 217 blocks each. Line numbers are of the files at `a7d73a1`.

| # | Place | `kernel.html` | `KERNEL.md` | Count |
|---|---|---|---|---|
| K1 | Section 4, the sign table. html line 166; md: no line, the list starts at line 231 | A header row: "No." "Sign" "Open" | No header row. The three words are absent | 1 row, 3 words |
| K2 | Section 4, each of the thirty signs. html lines 168 to 197; md lines 231 to 260 | Three cells: number; sign; the sections to open, ending with a full stop. Row 1: "1" / "More than one agent does the work, an owner must see or stop other sessions, or a second platform, account or principal takes part." / "ARA-002 Section 2, then Sections 3, 6, 7, 8 and 9. ARA-008 Section 8. ARA-003 Section 6." | One numbered line; the third cell is in square brackets and its last full stop is dropped: "1. More than one agent does the work, an owner must see or stop other sessions, or a second platform, account or principal takes part. [ARA-002 Section 2, then Sections 3, 6, 7, 8 and 9. ARA-008 Section 8. ARA-003 Section 6]" | 30 rows |
| K3 | Section 2, the eight group headings. html lines 44, 51, 64, 74, 84, 91, 101, 108; md lines 42, 56, 82, 102, 122, 136, 156, 170 | No full stop: "THE WORK", "WHAT DECIDES THAT WORK IS DONE", "THE PARTIES AND THE PERSON", "WHAT THE AGENT READS AND ACTS THROUGH", "WHAT IS KEPT", "WHAT HOLDS A RULE", "HOW THE SYSTEM CHANGES", "WHAT AN AGENT DOES ALONE" | Each with a full stop: "THE WORK." and so on | 8 |
| K4 | Section 1, the note. html line 37; md line 34 | A bold label, a line break, then the text: "STATE OF THE TESTS" / "The load of this page has not passed the EFFECT test of ARA-001 Section 8. ..." | One paragraph with a colon: "STATE OF THE TESTS: The load of this page has not passed the EFFECT test of ARA-001 Section 8. ..." | 1 |
| K5 | Section 6, the thirty terms. html lines 223 to 252; md lines 280 to 309 | Term and definition as `dt` and `dd`: "Principal" / "The person who has authority for a goal." | One list line with a colon: "Principal: The person who has authority for a goal." | 30 |

In K2, K4 and K5 the words inside each row are the same in both forms; I compared all 30 rows of K2 and all 30 of K5 by program, not row 1 only.

Not counted as differences, because the two forms say the same thing in their own notation: section numbers ("0" in a `span` against "## 0."); the numbers of the three ordered lists of Section 3 (the HTML form numbers them with `<ol>`, `<ol start="6">`, `<ol start="9">` at lines 133, 141, 147, which gives 1 to 11 as the Markdown form writes them); the " · " between the four parts of the DOC line.

Links: `kernel.html` has 245 links and `KERNEL.md` none. For the 199 whose text is "ARA-0NN" the target is `#sNN-manual` in every case; the other 46 go to `#glossary` (33, of which 30 are the terms of Section 6), `#read-first` (4), `#unified-view` (2), `#resolution-log` (1), `#k1-sources` (5) and `#symptoms` (1). These counts were taken by pattern, and whether each target exists in the viewer was not tested. That the terms of Section 6 point at the glossary is carried by the HTML form only.

**Reading.** Whether K1 to K5 are "a difference of content" depends on what the rule in `HANDOFF.md` means by content. No rule sentence differs. K1 is three words in one form only. K3 changes how a line reads to a program: the kernel's Section 1 calls "the eight headings of Section 2" labels of the page, and the two forms spell them differently. I name K1 and K3 as possible library faults for the map and K2, K4 and K5 as notation, to be confirmed by whoever owns the rule. None is fixed here.

### What in `vfy.py` accounts for "5565 5628"

- Joins, as for the index. With a space put where each tag was, the HTML form has 5,669 words by the script's own pattern, not 5,565: 104 words are lost to joins.
- The remaining 5,669 against 5,628 is 41 words that the script takes from the HTML form and removes from, or never finds in, the Markdown form: the 8 section numbers (line 31 strips a leading "N." from Markdown lines, and the same pattern strips the heading numbers once `#` is turned into a space), the 30 sign numbers (same line), and the 3 words of the header row (K1, a real difference).
- The script's word pattern keeps a trailing full stop or comma as part of a word, so K3 shows as "WORK" against "WORK." (a real difference) and K2's dropped full stop shows as "6." against "6". K4 and K5 (colons) and the brackets of K2 are invisible to it: line 31 and 32 turn brackets into spaces, and the pattern never includes a colon.
- With the space fix, 57 places still differ: 8 are K3; 31 are in the sign table (K1, the dropped full stop of K2, the sign numbers, and the number of Section 5 that follows the table); 7 are the other section numbers; and 11 are a comma or full stop that follows a link ("K" / "K,", "glossary" / "glossary.", "ARA-007" / "ARA-007,"), which is the space fix's own artefact and not a difference in the files.

`vfy2.py`'s one kernel difference ("007" against "007,") is the same artefact: it puts a space where each tag was, so "ARA-007</a>," gives "007" and the Markdown gives "007,". It is the only place in `kernel.html` where a comma follows a link whose text ends in a digit. `vfy2.py` reports no other kernel difference because it removes the `thead` (K1), removes the sign numbers on both sides, and its word pattern drops all punctuation (K2 to K5).

## 5. What `vfy.py` misses

1. **It cannot fail.** No `sys.exit` with a fault; exit 0 with "DIFFER" printed, as shown above. Nothing can be gated on it.
2. **Its form comparison is wrong for both pages** (Section 3 and 4 above): it reports a difference for the index where there is none.
3. **It hides the first index difference** ("3 [] []") and stops at the first.
4. **For the kernel it prints no verdict** ("same" or "DIFFER"), and prints the first 80 lines of a comparison that is 1,006 lines and 76 hunks long. K1 and K2 are past line 80 and are never shown.
5. **It does not see K4, K5 or the brackets of K2** at all.
6. **No workflow runs it.** `.github/workflows/library-check.yml` runs `tools/chk.py library` only.
7. Its first part ("cells not found 0") checks cells of `symptoms.html` against the manuals: for a fault row the first two cells, for a register rule the second cell. The Kernel column is not checked against anything, and `SYMPTOMS.md` is checked only through the form comparison that does not work. (Today the `cmp` against a fresh `mkidx.py` run covers this; see Section 1.) Not tested here: whether this part fails on a changed row; it also only prints.
8. It does not look at the glossary's two forms, which `HANDOFF.md` puts under the same rule.

## 6. `tools/chk.py`

### The skip

Line 23 runs the active-content pattern on a file only if the string `index.html` is not anywhere in its path as joined from the argument: `if 'index.html' not in p`. So the skip applies to any file named `index.html` in any directory, any file whose name contains it (`myindex.html`, `index.html.html`), and every file under a directory whose name contains it.

In the library at `a7d73a1` one path matches: `library/index.html` (`find library | grep 'index\.html'`; 32 `.html` files, 61 files in all). In that file the pattern (`<script|\bon\w+\s*=|javascript:|<iframe|<form`) matches once: `<script`, the page's one inline script, which `chk.py` line 26 itself needs. There is no `on...=` attribute, `javascript:`, `iframe` or `form` in it. **So today the skip hides one match, and it is the expected one.** Not in the pattern, so not hidden by the skip but not examined either: the page loads a stylesheet from `https://fonts.googleapis.com` (three `link` elements), calls `fetch(it.src)` once and assigns `innerHTML` six times, one of them (line 257) with the fetched text of a library page.

### The three faults on made copies

Each case is a fresh copy of the clean `library/` with one change. Command form: `(cd /tmp/t74/cases/<case> && python3 /tmp/t74/clean/tools/chk.py library)`. Output lines of the index listing are left out.

| Case | Change to the copy | Output | Exit |
|---|---|---|---|
| A | none (the clean copy itself, run in `/tmp/t74/clean`) | `html files with faults: 0` / `missing locally: []` / `CHECK PASSED` | 0 |
| B, markup | one `</p>` removed from `sessions/s1/manual.html` | `UNBALANCED library/sessions/s1/manual.html [('section', (29, 0)), ('article', (374, 0))] ['article', 'section', 'p']` / `html files with faults: 1` / `CHECK FAILED` | 1 |
| C, active content | `<script>var x=1;</script>` appended to `sessions/s1/sources.html` | `ACTIVE library/sessions/s1/sources.html <script` / `html files with faults: 0` / `CHECK FAILED` | 1 |
| D, missing file | `sessions/s1/transcript.md` deleted | `missing locally: ['sessions/s1/transcript.md']` / `CHECK FAILED` | 1 |

All three faults were seen to fail. (In case C the line "html files with faults: 0" is printed above "CHECK FAILED": that count is of markup faults only.)

### Seeded faults that passed

| Case | Change to the copy | Output | Exit |
|---|---|---|---|
| E, the skip | new pages `sessions/s1/index.html`, `front/myindex.html`, `front/index.html.html`, each `<p>x</p><script>var x=1;</script><iframe src="http://example.invalid/"></iframe>` | `CHECK PASSED` | 0 |
| F, the skip | `<iframe>`, `<form>` and `<script src="http://example.invalid/x.js">` appended to `library/index.html` | `CHECK PASSED` | 0 |
| G, letter case | `<SCRIPT>var x=1;</SCRIPT><IFRAME src=...></IFRAME>` appended to `sessions/s1/sources.html` | `CHECK PASSED` | 0 |
| H, `.git` in the path | the copy of case B with the script of case C added, placed in a directory named `H.git`; command `(cd /tmp/t74/cases && python3 /tmp/t74/clean/tools/chk.py H.git/library)` | `html files with faults: 0` / `CHECK PASSED` | 0 |
| I, other elements | `<object data=...>`, `<meta http-equiv="refresh" ...>`, an outside `<img>`, an `<a href="data:text/html,x">`, an outside stylesheet `<link>` appended to `sessions/s1/sources.html` | `CHECK PASSED` | 0 |
| J, other file types | `<script>var x=1;</script><p>` appended to `sessions/s1/transcript.md` and put in a new `front/extra.htm` | `CHECK PASSED` | 0 |
| K, the index list | `sessions/s1/transcript.md` emptied to 0 bytes; `front/unlisted.html` added, which the index does not list | `CHECK PASSED` | 0 |

Why, from the code:

- E, F: the skip of line 23, above.
- G: the pattern of line 23 is case-sensitive. (The markup test is not: the parser lowers tag names.)
- H: line 17, `if '.git' in d: continue`, skips every directory whose path contains `.git` anywhere, the argument included. A library checked out under any directory with `.git` or `.github` in its name gets no markup and no active-content test, and passes. Under `actions/checkout` the path does not contain it, as far as the passing run on `main` shows; I did not test the workflow.
- I: the pattern names five things only.
- J: line 20 tests files ending `.html` only. Of the 61 library files, 29 are `.md`, and the viewer shows a file of kind `raw` as text, through `textContent` (line 251), so this matters less for the `.md` files than for a page given a different ending.
- K: line 31 asks only whether each listed path exists. An empty file passes, and a file in the library that the index does not list is not reported. At `a7d73a1` the two sets agree: 60 `src` entries, 60 files other than `index.html`.

Other observations, each seen:

- **A false alarm.** Case L: the prose `<p>Set once = 1 in the file.</p>` appended to `sessions/s1/sources.html` gives `ACTIVE library/sessions/s1/sources.html once =` / `CHECK FAILED`, exit 1. `\bon\w+\s*=` matches any word that begins with "on" and is followed by "=" in running text.
- **Without node the check stops with a traceback, not a verdict.** Case M: clean copy, `PATH=/nonexistent /usr/local/bin/python3 /tmp/t74/clean/tools/chk.py library` ends `FileNotFoundError: [Errno 2] No such file or directory: 'node'`, exit 1. It fails closed, with no "CHECK FAILED" line.
- **The check runs code taken from the page it checks.** Lines 26 to 28 cut the inline script of `index.html` at `var cache`, write it to a fixed name in the temp directory (`ara_idx.js`) and run it with node. Read from the code, not tested with a hostile page: whatever is in that part of the script runs on the machine that runs the check, in a pull request as well. Two runs at once would share the one temp file.
- Not checked by `chk.py` at all, from reading: whether a link's target exists, whether two forms of a page agree, and any of the recurring review faults (`HANDOFF.md` says the last itself).

## 7. For the map

Possible library faults (none fixed, none judged):

1. `KERNEL.md` lacks the header row "No. | Sign | Open" that `kernel.html` line 166 has (K1).
2. The eight group headings of Section 2 end with a full stop in `KERNEL.md` and without one in `kernel.html` (K3).
3. Notation that differs and may or may not be meant: the brackets and dropped full stop in the thirty signs (K2), the colon after "STATE OF THE TESTS" (K4), the colon between term and definition (K5). Unlike the symptom index, no program makes the two kernel forms, so nothing keeps them in step.

Script faults: Sections 5 and 6.

## 8. What `HANDOFF.md` states that these findings bear on

- "`GLOSSARY.md` and `glossary.html` must hold the same content, as must both forms of the kernel and of the symptom index." For the symptom index it holds at `a7d73a1`. For the kernel it holds for every sentence and fails for the header row and, if punctuation counts, for 69 lines. The glossary pair was not examined.
- "The symptom index is made by `tools/mkidx.py` and verified word for word by `tools/vfy.py`." The first half was confirmed (a fresh make is identical). The second half overstates: the script prints a count and cannot fail, and its comparison of the two forms gives a wrong "DIFFER".
- "It fails on unbalanced markup, active content in a page, or a file the index lists that is missing." True of the three cases B, C, D. Stated more widely than the script holds: cases E to K pass.
- "It was seen to fail on a deliberately broken copy on 2026-11-28." Consistent with case B; the file does not say which fault was broken.

## 9. Looked for and not found

- Any sentence, number, section reference or term that differs between the two forms of either page: none.
- Any second path in the library that contains `index.html`: none.
- Any `on...=` attribute, `javascript:`, `iframe` or `form` in `library/index.html`: none.
- Any link in `kernel.html` or `symptoms.html` whose text "ARA-0NN" points at a different manual: none.
- Any place where `vfy.py` or `vfy2.py` sets an exit result: none.

## 10. Not done, not verified

- The two forms of the glossary were not compared.
- `kernel.html` and `KERNEL.md` were not compared with the manuals; this ticket asks only whether the two forms agree with each other.
- The kernel's own word counts ("179 words", "5,600 words with marks") were not checked.
- Whether each link target exists in the viewer was not tested; no browser was used.
- The workflow was not run; the cases were run by hand on one machine with Python 3.13 and node 22, not the workflow's Python 3.12 and node 20.
- `mkidx.py` was read in part (30 of 119 lines).
- My comparison programs are not in the repository and were reviewed by nobody.
