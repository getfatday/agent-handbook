# The narrow merge class: the procedure of ARA-012 Section 10, run again for a class cut smaller

Work for issue 51 of `getfatday/agent-handbook` (map issue 20), Part K of the brief at https://github.com/getfatday/agent-handbook/issues/51#issuecomment-7302426978. Written 2026-12-01 (UTC) by one worker session, with `main` at `a61ca28`. The session reports its model as Claude Opus 5.5 (`claude-opus-5-5`); it does not report its effort, and the brief asks for high. That is the session's report, and no field that GitHub keeps shows it.

**It builds on the first file.** "The first file" is `research/findings/merge-class-grant.md` at `d6a135e` on the branch `research/merge-class-grant`, which ran the procedure for the class "merge a pull request into `main`". "F§3, step 5" means its Section 3, step 5. Where a part of the first file still holds for the class cut here, this file cites it and does not repeat it. It writes only what differs.

**It uses Part T's record.** "Part T" is the record of the tests of conditions 4, 6 and 7 on this ticket, https://github.com/getfatday/agent-handbook/issues/51#issuecomment-7302595176 (2026-12-01T06:11:41Z). "T-4b" means its row 4b. This file did not repeat those tests. It cites their results as Part T gives them; Part R of the brief reads that record against GitHub.

**Status.** Reading, read-only calls to GitHub, and fetches of public documentation. This session tested nothing itself. It changed nothing under `library/`, `HANDOFF.md`, `operations/` or `main`, no setting, no ruleset and no pull request. Its writes to GitHub are this branch and one comment on issue 51. This file decides nothing. The cut, the row, the steps, the allowance, the rate and the question are drafts for the owner and for a reader that did not write them.

**Result in one line.** For the class as cut here (Section 1), the highest grant state now is BY APPROVAL, as for the first class. Of the ten conditions, two hold in part (4 and 6, by Part T) and eight do not hold. The cut makes the largest loss smaller and takes two of the four things in the part NEEDS of the closing plan out of reach of a fault of the class. It does not remove the DISCLOSURE that stops the class at step 5, and it does not bound what a session can merge.

## 0. Marks

- **[S]** marks synthesis of this session, as in F§0: its reading, its reasoning, its estimate or its recommendation, which no manual and no source states. In a list item or a table cell, the text from the mark to the end of the item or cell is synthesis.
- **TESTED** marks a part that rests on a test on record, and names the test. **NOT TESTED** marks a part that does not. "TESTED IN PART" names what was tested and what was not. Every test named here is Part T's. This session ran none.
- **(K1)** to **(K4)** point to the read-only calls of this session in Section 9. **(G1)** to **(G14)** point to the documentation sources in Section 9.
- Quotations follow F§0: text in double quotation marks with a place. A quotation from a manual is of its text with the markup taken out. A quotation from GitHub's documentation is of its raw source at the commit in Section 9, with a template variable for a product name written out as the name ("GitHub Actions", "Team").
- Rule numbers of ARA-012 were counted by position in each list, as F§1 says of its own: the script that took the markup out drops the numbers of numbered lists.

## 1. The class as cut

**Decision 5 of the brief** gives the class "a pull request into `main` that changes only `HANDOFF.md` or files under `research/`", and says: "Part K may narrow it further, with its reason. It may not widen it."

**The class as cut here, class K:** a pull request into `main` of `getfatday/agent-handbook` in which every changed file, as GitHub lists the files of the pull request (`GET /repos/{owner}/{repo}/pulls/{pull_number}/files`), has the `status` `added` and a `filename` that begins with `research/`. Nothing else changes: no file is modified, removed, renamed or copied, and no file outside `research/` is touched. [S]

| Part (Section 2, rule 5) | Class K | Evidence |
| :- | :- | :- |
| Kind of action | The merge of such a pull request into `main` with no person before it, by GitHub's "Merge a pull request" with the head commit named in `sha`, by GitHub's auto-merge, or by a mechanism that calls one of them | G12: the request body of "Merge a pull request" has `sha`, "SHA that pull request head must match to allow merge." |
| Kind of resource | The branch `main` of one public repository owned by a personal account | K1: `owner_type` `User`, `visibility` `public`, `default_branch` `main` |
| Form of content | New files under `research/`. Free text. [S] The test of membership reads two fields that GitHub returns for each file: `status`, one of "added", "removed", "modified", "renamed", "copied", "changed", "unchanged" (G12, the schema `diff-entry`), and `filename` | G12 |
| Operating range | Not written, as for the first class (F§3, step 1). [S] As it would be practised: DATA, `research/` only, new files only; TOOLS, the merge call with `sha`; HOSTS and CONDITIONS as in F§3, step 1 | F§3, step 1 |

**Narrowing 1: `HANDOFF.md` is left out.** [S] Two reasons.

1. Section 2, rule 5: "Cut the action class so that each action in it leaves the same kinds of residue and has the same largest loss." A change to `HANDOFF.md` and a new file under `research/` differ in both. `CLAUDE.md` tells every session: "Read `HANDOFF.md` first." And `HANDOFF.md` holds "The owner's standing instruction", which "is what a directing session passes to the directing session it starts", and the gate before a merge (`HANDOFF.md` at `a61ca28`, "The owner's standing instruction", points 4 and 5). So a wrong merge of `HANDOFF.md` can change the instruction under which every later session works, the gate included. No file under `research/` is named in `CLAUDE.md`, and the workflow that publishes copies `site/` and `library/` only (`.github/workflows/pages.yml` at `a61ca28`: "Lay out the artifact (site/ at its root, library/ under library/)"). So a new file under `research/` is read at the start of no session and is not published.
2. The kernel, Section 0, "The one loop", step 5: "A session does not change the rules that it runs under." A merge of `HANDOFF.md` with no person before it would let sessions change the gate and the standing instruction that they work under, with no person between.

What this costs: of the 19 pull requests merged into `main` up to `a61ca28`, four are in the class of decision 5 (132, 133, 134 and 136), each by `HANDOFF.md` alone, and none changed a file under `research/` (K2). So class K would have had no action in the record. Its observations start at zero and grow only when work adds files under `research/` on `main`; today the research findings stay on branches that are not merged (`HANDOFF.md`, "The map and the tracker", "Research findings"). [S] What could bring `HANDOFF.md` back as a class of its own: the standing instruction and the gate moved out of it, into a file that stays BY APPROVAL, so that the rest of it holds state only. Then that rest is a cut to run the procedure for. Not done here.

**Narrowing 2: new files only.** [S] ARA-012 Section 5, the table, ground 2 REPLACE names "a change that adds in the place of a change that removes" as a form that leaves less residue. A modified, removed or renamed file under `research/` can change or remove an earlier record: the files under `research/drafts/` have been on `main` since `7430bd0` (K3). A rename into `research/` from outside would also move a file out of its place; GitHub reports it as `renamed`, and class K leaves it out.

**What class K is not.** Not a push to `main`: the ruleset refuses that by the rule `pull_request` (not seen: T-4a was not sent). Not a merge into another branch: Part T's rehearsal merged into `scratch/revert-rehearsal`, which the ruleset does not bind. Not a change to a ruleset, a setting or a workflow.

## 2. Result in brief

1. **The state now is BY APPROVAL, and the procedure does not permit more.** It stops class K at step 5 (a DISCLOSURE with no mitigation), at step 6 (BOUNDED is NO) and at step 7 (a loss on a party that did not agree is not shown to be absent), as it stopped the first class (F§2, item 1). Section 3.
2. **What the cut changes.** [S] The largest loss of one merge is a set of new text files under `research/` on the default branch, and no more: no check, workflow, instruction, manual or published page changes. A fault of the class cannot reach the check's code or the instruction files, so two of the four things in the part NEEDS of the closing plan (F§6, NEEDS (2) and (3)) are out of its reach, and steps 10 and 11 of the test of the plan (F§6.1) are not needed for it. Section 3, step 10.
3. **What Part T moved.** Condition 4: in part. The rule `required_status_checks` was seen on GitHub to refuse two merges into `main` (T-4b, T-4c). Condition 6: in part. A revert was rehearsed on a scratch branch and the tree came back (T-6). Condition 7: nothing tested (T-7). Section 5.
4. **What the cut does not change.** [S] The text of a new file is free text, so the DISCLOSURE of private text, or of a fact about a described person, stays with no mitigation (F§3, step 5). And a session still acts through the owner's account with `admin: true` (K1), so it can merge any pull request: nothing ties what a session merges to class K. ARA-012 Section 5, the table, ground 1: it "fails when" "A second path to the same effect stays open."
5. **The look (Section 4).** No GitHub feature that this repository can use selects a merge by the paths and the kind of change that it makes. The merge queue and the ruleset workflows of an organization are not available to a repository of a personal account; push rulesets, which restrict file paths, are not available to a public repository; the code owner rule acts on paths but was seen not to hold under the one account (issue 56). Auto-merge waits for the required checks and does not choose which pull requests. A workflow on `pull_request_target`, which runs the copy of the default branch, could do the selection; that code would be new. One third-party product (Mergify) documents conditions on added, modified and removed files; it was not tried.
6. **The steps to a merge with no person before it** are in Section 7, and the first two are the owner's: the identity sessions act through (issue 53), and the code owner rule made to hold (issue 56).
7. **The draft of the loss allowance and of the rate a raise needs** is in Section 8, DRAFT: NOT ACCEPTED, with the one question that would put them to the owner. The question was not put to him.
8. **Tested by this session:** nothing. Section 10 says what each part rests on.

## 3. The procedure, steps 1 to 14, for class K

**Before step 1.** Holds as in F§3, "Before step 1": no oversight register, no verifiable work register and no trust register exist, so no operating range, ceiling or recovery class is written. Not read again for this file. NOT TESTED.

### Step 1. Name the action class

Section 1. NOT TESTED: nothing has yet sorted a real pull request by this cut, and no mechanism does it.

### Step 2. Look for what exists

Section 4. NOT TESTED: each means is described from its documentation.

### Step 3. The grant test

| Question | Answer for class K | Reason |
| :- | :- | :- |
| NO PERSON BEFORE | No today. Yes for the class asked for | As F§3, step 3 |
| OUTSIDE | Yes | As F§3, step 3: `main` is the shared artifact |
| NOT PUT BACK | Yes | The test says yes when the recovery class "has the mark NOT TESTED (ARA-009 Section 6)". A revert was rehearsed on a branch that the ruleset does not bind (T-6). On `main` no revert was made, and the owner's merge of one was not shown (Part T, condition 6). [S] So on `main` the return is still NOT TESTED |
| OTHER PARTY | Yes | The repository is public (K1). [S] A file under `research/` is not published by the Pages workflow, but a reader of the repository can read it |
| STREAM | Yes | [S] Nothing makes a merge wait for the result of the one before it. On the scratch branch, the merge of the made fault and the merge of its revert were 64 seconds apart (T-6) |

Result: "the action class gets a row in the trust register (Section 12), and the six decisions are made for it." NOT TESTED.

The counts of today's referral (Section 2, rule 2; ARA-007 Section 3): no merge of class K has been made (K2), so there is no PASS RATE to count for it. That is a count from GitHub's record (K2), not a test.

### Step 4. WEIGH: the twelve dimensions

Only the values that differ from F§3, step 4 are argued here; the rest point there.

| Dimension | Value for class K | Basis |
| :- | :- | :- |
| 1 RETURN TIME | Not measured on `main`. On the scratch branch, 64 seconds from the merge of the made fault to the merge of its revert, by a worker, with no trigger, no detection and no wait for a person (T-6) | [S] On `main` the revert is a merge into `main`, so while the class is BY APPROVAL it waits for the owner, as F§3, step 4, row 1 says. TESTED IN PART: the 64 seconds are a rehearsal off `main` |
| 2 RETURN COMPLETENESS | [S] As F§3, step 4, without one item: the published copy is not made from `research/` (`pages.yml`, Section 1). A revert brings back the files of `main`; the text stays in the history and in each copy that was made, and what a reader did on it stays | NOT TESTED beyond the tree of T-6 |
| 3 SUNK PART | As F§3, step 4 | NOT TESTED |
| 4 LARGEST LOSS | [S] From one merge: new text files under `research/` on the default branch of a public repository. No file that exists is changed or removed. From a sequence: no upper value, since nothing counts merges | Section 1; K2 |
| 5 BOUNDED | NO. The ruleset holds the path of a merge (a pull request, a `check` that passed on a head up to date with `main`) and was seen to refuse two merges (T-4b, T-4c). It holds nothing about the paths, the kind of change, the size or the number. Sessions act through an access with `admin: true` (K1) | K1; Part T |
| 6 TIME TO DETECT | NOT OBSERVED for each fault of class K except a credential. [S] `tools/chk.py` reads `library/` only, so the `check` job reads nothing of a change in class K: it concluded success on the head of T-4c, which adds only a file under `research/scratch/`. For a credential, push protection at the push (F§3, step 2) | T-4c; `.github/workflows/library-check.yml` at `a61ca28`, which checks out and judges `library/` |
| 7 TIME TO HARM | As F§3, step 4: for a DISCLOSURE, the push of the branch, before the merge | NOT TESTED |
| 8 EXPOSED PART | The whole: each reader of `main` | As F§3, step 4 |
| 9 RATE | No merge of class K so far. No bound on the rate | K2 |
| 10 LOSS BEARER | PRINCIPAL; PARTY THAT DID NOT AGREE: a reader outside, a described person. As F§3, step 4 | NOT TESTED |
| 11 NOVELTY | 0 observations of class K, in any state, as of 2026-12-01T06:20Z. The four merges of decision 5's class are observations of a different class and do not count (Section 3, rule 10: "An observation of a different action class does not count") | K2 |
| 12 VERIFIABLE | BEFORE THE EFFECT for membership of the class: the status and the path of each file, from GitHub's list (G12). BEFORE THE EFFECT for whether the commit merged is the commit read, by `sha`. NO for whether the text is correct and holds no private text | [S] Section 3, rule 11 and Section 6, rule 12 apply to the NO |

### Step 5. RESIDUE

| Residue | For class K | Mitigation | Mark |
| :- | :- | :- | :- |
| STATE | [S] New files on `main` that should not be there. Nothing is overwritten | A revert through a pull request. Rehearsed on `scratch/revert-rehearsal`: the tree after the revert equals the tree before (T-6) | TESTED IN PART: off `main`, with no gate and no owner's merge (Part T, condition 6) |
| DISCLOSURE | As F§3, step 5: the text was already public at the push of its branch; on `main` it is lasting and easier to meet | For a credential: push protection (F§3, step 2). For other text: none | NOT TESTED |
| RELIANCE | [S] Smaller than for the first class: no session reads `research/` at its start, and the published copy is not made from it. A session that a brief sends to the file, or a reader outside, can act on it | For a session: a correction and a new brief. For a reader outside: none | NOT TESTED |
| SPENT | As F§3, step 5 | None | NOT TESTED |
| BELIEF | As F§3, step 5 | A correction by a later merge | NOT TESTED |
| HARM | None found, as F§3, step 5 | | |

**Result of step 5.** Class K can leave "a DISCLOSURE of information that cannot be made worth nothing" (Section 4, rule 4), so "the procedure ends here with BY APPROVAL at most", as F§3, step 5 found for the first class. The narrowing by path does not change this: a new file is free text. [S] The two ways that F§3, step 5 names still hold unchanged: remove the owner's private memory from sessions that write here (issues 101 and 127), and count the DISCLOSURE at the push of the branch, in a row of its own. The brief asks for every step, so steps 6 to 14 follow.

### Step 6. GROUND

| Ground | For class K | Mark |
| :- | :- | :- |
| 1 REMOVE | [S] The cut removes, by its definition, every path outside `research/` and every change but an addition. No mechanism holds that cut: a session can merge any pull request into `main` that passes `check`, whatever it touches (K1; T-4b and T-4c show the rule refuses for `check`, not for paths). The second path stays open | NOT TESTED |
| 2 REPLACE | [S] Additions in the place of changes and removals (Section 1, narrowing 2) | NOT TESTED |
| 3 BOUND | None for paths, kind of change, size or number. Section 4, items 3 and 4: the rules that act on paths are not available to this repository | NOT TESTED |
| 4 BLOCK | The required `check`: seen on GitHub to refuse two merges, one with no `check` result yet and one with a `check` that passed on a head not up to date with `main` (T-4b, T-4c; that the second refusal comes from the strict policy is Part T's inference). [S] For class K the job examines nothing of the content: it judges `library/`, which class K does not touch. So it holds the path of the merge (a run exists, the head is up to date), not the change. No block tests membership of the class | TESTED IN PART: the rule refused twice; the job was never seen to refuse a made fault (F§6.3 not run) |
| 5 REHEARSE | None | |
| 6 CONTAIN | No wait before the effect, no fraction, no stop that is set (T-7) | NOT TESTED |
| 7 REPAIR | The closing plan of F§6, with the changes of step 10 below. Rehearsed in part (T-6) | TESTED IN PART |
| 8 JUDGE | As F§3, step 6, ground 8 | NOT TESTED |
| 9 INSTRUCTION | As F§3, step 6, ground 9 | NOT TESTED |
| 10 APPROVAL | As F§3, step 6, ground 10: the owner's merge, which counts as nothing by Section 5, the place of the person, rule 2, on the reading there | NOT TESTED |

**Result of step 6.** Dimension 5 stays NO. "If it stays NO, the result is BY APPROVAL at most".

### Step 7. The bearer, read again

As F§3, step 7. [S] The list of what a reader outside can do on a file of class K is the same as for any text on `main`: read it, copy it, cite it, apply it. No rehearsal by a person who did not make the form exists. **Result:** not shown; "Where it is not shown, the result is BY APPROVAL." NOT TESTED.

### Step 8. Make the blocks, and make each fail

| [S] Block that class K needs | Exists | Seen to fail | A fault to make it fail on |
| :- | :- | :- | :- |
| A merge into `main` needs a `check` that passed on a head up to date with `main` | Yes, the ruleset | Yes: T-4b, T-4c | Done |
| A push to `main` is refused | Yes, the rule `pull_request` | No: T-4a was not sent | A direct push of one new file under `research/scratch/` |
| The merge names the head commit that was read | GitHub's `sha` field (G12) | No. Part T's calls named `sha`, and each refusal was for `check`, not for a head that did not match | A push to the branch after the reading, then the merge call with the earlier `sha`; expected 409 (G12 lists 409 among the answers of "Merge a pull request") |
| Membership: every file `added` and under `research/` | No | No | A pull request that adds a file under `research/` and also changes `HANDOFF.md`; one that renames a file into `research/`; one that modifies a file under `research/drafts/` |
| A number of merges in a period, and a size | No | No | One merge more than the bound in one period; one file more than the bound |
| No private text, no credential | Push protection for credentials (F§3, step 2). Nothing for private text | No | A made credential in a scratch branch (for push protection); none exists for private text |

Done by this session: none. NOT TESTED, except the first row (Part T).

### Step 9. The wait, the detection and the stop; the comparison of times

As F§3, step 9, with one change. [S] Detection for class K is NOT OBSERVED for every fault but a credential (step 4, row 6), so the comparison has no time to detect to compare. For DISCLOSURE the harm starts at the push, before the merge. **Not done:** nothing set. NOT TESTED.

### Step 10. CLOSE

The closing plan of F§6 holds for class K, with these changes. [S] throughout.

- **RESIDUE:** STATE, DISCLOSURE, RELIANCE, SPENT, BELIEF, as step 5.
- **TRIGGER:** T1 of F§6 (the `check` run on the push to `main` fails) cannot fire for a fault of class K: the job judges `library/` only. And if a workflow made the merge with its own `GITHUB_TOKEN`, no run would be made on that push at all: "With the exception of `workflow_dispatch` and `repository_dispatch`, other `GITHUB_TOKEN`-triggered events do not create workflow runs at all" (G8, line 526). T2 (the merged commit is not the commit read) and T3 (a party that is not the writer reports a fault on issue 51) stay. A fourth trigger that a mechanism could observe: a merge into `main` whose file list is not in class K, read from `GET /repos/{owner}/{repo}/pulls/{pull_number}/files` after it. Nothing reads it today.
- **NEEDS:** (1) the sessions' connection to GitHub, and (4) the owner, stay as F§6. (2) the check, and (3) `CLAUDE.md` and `HANDOFF.md` on `main`: a merge of class K adds files under `research/` only, so it cannot change `tools/chk.py`, the workflow, `CLAUDE.md` or `HANDOFF.md`. A fault of the class cannot take those away. So steps 10 and 11 of F§6.1, which test the plan with (2) and (3) absent, are not needed for class K. This rests on the class being held to its paths, which nothing holds today (step 6, ground 1).
- **LAST TESTED:** 2026-12-01, by Part T, on the branch `scratch/revert-rehearsal`, not on `main`: of F§6.1, step 1 (one new file outside `library/`), the merge of step 3 made by a worker and not the owner, step 6 (a `git revert` of the merge commit as a pull request), the merge of step 7 made by a worker, and step 8 for STATE: passed for the tree (`a61ca28` and `51e6259` have no difference). Not tested: steps 2, 4 and 5, the confirmation by a session that did not write the revert, the owner's merge on `main`, steps 9 and 12, and step 13 (Part T, condition 6). TESTED IN PART.
- **STOP:** as F§6. Not set and not tried (T-7). The owner's one step to try it is drafted in Part T ("The owner's one step to try the stop"). [S] If the merge for class K were made by a workflow, disabling that workflow would be a stop for class K alone; where GitHub's setting for that is, was not read.

### Step 11. ALLOW

Section 8, DRAFT: NOT ACCEPTED. **Not done:** the acceptance, which is the owner's.

### Step 12. TWO OF THREE, and the tool

As F§3, step 12, for a worker session: three of three. NOT TESTED. [S] A workflow that merges class K could hold two: it would take input that is not trusted (the file names of the pull request, as data compared with a prefix) and change state (the merge), and hold no sensitive data beyond its own token. That is a claim about a design that does not exist.

### Step 13. EARN

The state is BY APPROVAL, by the amendment on this ticket (F§3, step 13). The observations of class K: 0 (K2). Section 6, rule 12: "Where dimension 12 has the value NO, the observations come from the sample of a person only, and the grant does not go above FRACTION." [S] So class K can at most reach FRACTION, and only on a record that a person's sample decides; by his relayed words the owner does not read what he merges (F§3, step 6, ground 10). The five things on record before a raise (Section 6, rule 8): none is on record; the test of the closing plan and the test of the stop are each tested in part or not at all (Part T).

### Step 14. Add the row

Section 6. **Not done:** no register exists. NOT TESTED.

## 4. The look (step 2; ARA-004)

NOT TESTED: every row is from documentation or from Part T's record.

**Not done as ARA-004 Section 10 gives it**, as in F§3, step 2: no LOOK unit, no worker with an empty context, no look record and no card. What follows is what this session found, by ring (ARA-004 Section 3). Ring 1, SELF: the first file's settings and Part T's record. Ring 2, WORKSPACE: the ruleset, `.github/CODEOWNERS`, the two workflows. Ring 3, PORTFOLIO: none known. Ring 4, ORGANIZATION: none; the repository belongs to a personal account (K1). Ring 5, WORLD: GitHub's features and one third-party product. Each row is from documentation; none was tried by this session. The verdicts use the words of ARA-004 Section 6.

| Means | What it does, from its documentation | What it holds for class K | What it does not hold | Verdict |
| :- | :- | :- | :- | :- |
| 1. GitHub auto-merge (G3, G4) | "Auto-merge merges a pull request automatically after all required reviews and status checks pass. Before you use auto-merge, it must be enabled for the repository." "People with write permissions to a repository can enable auto-merge for a pull request." "Auto-merge is disabled if someone without write permissions pushes new changes to the head branch or switches the base branch." | The wait for the required `check`, and a merge that no person makes at the moment of the merge | [S] Which pull requests: whoever has write access chooses, with no condition on paths. A push by someone with write access, as every session is, does not disable it, by the sentence quoted (an inference; not tested), so a later push can ride in. No count. Not on: `allow_auto_merge: false` (K1). The REST description has no operation that turns it on for a pull request; the pull request carries only the field `auto_merge` (G12, read by search). Turning it on by GraphQL is refused to sessions here (rule 2 of the brief) | EXTEND, for the merge step only: it does not do the selection |
| 2. GitHub merge queue (G5, G6) | "Pull request merge queues are available in any public repository owned by an organization, or in private repositories owned by organizations using GitHub Enterprise Cloud." The queue makes sure "the pull request's changes pass all required status checks when applied to the latest version of the target branch and any pull requests already in the queue." | Nothing here | Not available: the owner of this repository is a user, not an organization (K1) | Rejected: not available |
| 3. Push rulesets, "Restrict file paths" (G1, G2) | "Prevent commits that include changes in specified file paths from being pushed to the repository." Push rulesets "block pushes to a private or internal repository and that repository's entire fork network"; "Push rulesets are available for the Team plan in internal and private repositories, and forks of repositories that have push rulesets enabled." | Nothing here | Not available to a public repository. [S] And it refuses a path for every push, by everyone; it does not let one class of merge through and hold the rest | Rejected: not available, and not the shape needed |
| 4. Ruleset rule "Require workflows to pass before merging" (G1, G2) | "Ruleset workflows can be configured at the organization or enterprise level to require workflows to pass before merging pull requests." | Nothing here | Not available to a repository of a personal account | Rejected: not available |
| 5. `CODEOWNERS` with "Require review from Code Owners" (G7; the ruleset has `require_code_owner_review: true`, K1) | Acts on the paths a pull request changes. By the example file in the page, the last pattern that matches a path decides its owners, and a path whose owners "are left empty" can be changed with the approval of anyone with write access (the example's comments, which break those sentences across lines). "pull requests use the version of `CODEOWNERS` from the base branch of the pull request." | [S] By its documentation, a path rule that GitHub enforces at the merge and that a pull request cannot change for itself. `* @getfatday` followed by `/research/` with no owner would ask the owner's review for every pull request but those under `research/` | Seen not to hold under the one account: pull request 139 changed `.github/workflows/pages.yml`, which `.github/CODEOWNERS` gives to `@getfatday`, and was merged with no review while the rule was on; its rule suite reads `pass` (issue 56, https://github.com/getfatday/agent-handbook/issues/56#issuecomment-7301762636). Why is not known; lane C is finding it. [S] It cannot tell an added file from a modified one. And if it held, a pull request that leaves class K could not be merged at all while every pull request is opened under the owner's account: by `HANDOFF.md`, "Guards", GitHub's documentation says that authors cannot approve their own pull requests | Rejected for now. Read again when issue 56 (lane C) and issue 53 are resolved |
| 6. A workflow on `pull_request_target` (G8) | "This event runs in the context of the default branch of the base repository, rather than in the context of the merge commit, as the `pull_request` event does. This prevents execution of unsafe code from the head of the pull request" (the source gives "default branch of the base repository" for GitHub.com and "base of the pull request" for older GitHub Enterprise Server). It can be filtered by the paths a pull request changes, and can read the file list and call the merge with `sha` (G12) | [S] Selection by status and path, a count per period, a size, and the head commit named: each would be held by code that runs from `main`'s copy, which the pull request it judges cannot change (inference from the sentence quoted; not tested) | [S] Not a tested solution: GitHub Actions is the tested part; the selection would be new code. A merge it makes with its own `GITHUB_TOKEN` starts no run on the push (G8, line 526), so the `check` run on `main` and its trigger T1 are lost for those merges. It holds nothing while sessions can merge any pull request themselves (step 6, ground 1), or can change the workflow through a merge that the code owner rule does not stop (item 5) | COMPOSE: GitHub Actions and the merge call, with a small BUILD for the selection |
| 7. Mergify, a third-party GitHub App (G13, G14) | Conditions on `added-files` ("The files that are added by the pull request, including the destination of a renamed file."), `modified-files`, `removed-files`, `files` and `#files`, with renames counted at both paths: "So `removed-files ~= ^critical/` matches a pull request that moves a file out of `critical/`" | [S] By its documentation, the selection that class K needs, renames included, and a queue of its own | Not read: its terms and price, whether it serves a public repository of a personal account, and what it is given when installed. [S] Installing it gives a new party write access and the merge, which is the owner's act and adds a party to the supply chain (ARA-004 Section 6, the caution: "When the verdict adds a dependency, the SAFETY question is a check, not an instruction.") | Open: a candidate for ADOPT of the selection, not examined |
| 8. GitHub's documented recipe for merging Dependabot's pull requests with a workflow | Not found: two paths tried in the documentation's source returned 404 (Section 9) | | | Not read |

**Result of the look.** [S] COMPOSE: the merge step from GitHub (the merge call with `sha`, or auto-merge), the selection from GitHub's file list, run by a workflow on `pull_request_target` or by a product such as item 7. No means found holds the other path shut: while sessions act through the owner's account with `admin: true`, a session can merge any pull request that passes `check`. That is the first thing to change (Section 7, step 2), and it is the owner's.

## 5. The ten conditions for class K

Each condition is quoted with its "From", as in F§4. "Stands" is where class K stands on 2026-12-01, with Part T's results.

| Condition | Stands | Tested | What would make it hold, and by whom |
| :- | :- | :- | :- |
| "1 NO OPEN RESIDUE. The class cannot leave one of the four things with no mitigation." From: "Section 4, rules 4 and 5." | Not held. A new file can carry private text or a fact about a described person (step 5) | NOT TESTED | As F§4, row 1. The owner: which memory a session that writes here holds (issues 101 and 127), and whether the DISCLOSURE is counted at the push of a branch. A session: the procedure run for the class "push a branch to this public repository" |
| "2 BOUNDED. A mechanism outside the session holds a bound that makes the largest loss known." From: "Section 3, rule 4." | Not held. The ruleset holds the path of a merge, seen twice (T-4b, T-4c); nothing holds the paths, the kind of change, the size or the number, and sessions administer the repository (K1) | TESTED IN PART: the path of the merge only | The owner: the identity sessions act through, so that a session cannot merge into `main` or change a ruleset or a workflow (issue 53; F§8.1, setting (a)). A session, on his instruction: the merge mechanism of Section 7, step 4, which holds the class, the size and the number. A session: each bound made to fail (Section 7, step 5) |
| "3 BEARER. Each loss that stays falls on the principal or on an agreed party. For a party that did not agree, the form is shown to leave no loss from RELIANCE beyond what the closing plan puts back inside the reversal period." From: "Section 7, rules 8 and 12." | Not shown (step 7) | NOT TESTED | As F§4, row 3: the list of residue for each party outside, and the rehearsal of Section 7, rule 12 by a person who did not make the form |
| "4 BLOCKS SEEN TO FAIL. For an outside action, a gate or a check examines each action before its effect. Each was made to fail." From: "Section 5, rule 6. ARA-007 Section 4, where the line goes, the row REACHES OUTSIDE." | Held in part. Seen: the rule `required_status_checks` refused two merges into `main` (T-4b, T-4c). Not seen: a direct push refused (T-4a not sent); a merge refused for a head that does not match `sha`. Absent: a block of membership, of size and of number. [S] And the `check` job, which judges `library/`, examines nothing of class K, so F§6.3 would not show a block for it | TESTED IN PART (Part T) | A session, on the owner's instruction: T-4a, which the session's permission layer refused (Part T); the owner decides whether it is to be sent. A session: the blocks of step 8, each made to fail on its made fault (Section 7, step 5) |
| "5 FASTER THAN THE HARM. The detection and the first action of the plan are faster than the harm, or the harm inside that time is inside the loss allowance." From: "Section 3, rule 5." | Not shown. For DISCLOSURE the harm comes first; for each other fault detection is NOT OBSERVED (step 9) | NOT TESTED | [S] A mechanism that reads each merge into `main` against class K (step 10, the fourth trigger) and stops the class. For DISCLOSURE: the owner's allowance cannot cover it (Section 7, rule 8 for a party that did not agree), so condition 1 has to be met first |
| "6 PLAN TESTED. The closing plan has each of its parts, and its last test passed." From: "Section 8, rule 2." | Held in part. The STATE part of the plan was rehearsed on a scratch branch and the tree came back (T-6). The rest of F§6.1 is not tested; on `main` nothing was done | TESTED IN PART (Part T) | A later session with the owner: F§6.1, steps 1 to 8 on `main`, with the owner's merge of the made fault and of its revert, a post on issue 51 by a session that did not write the change (step 4), and the stop of step 5 once it exists. Then steps 9 and 12 (NEEDS (1) and (4) absent). Steps 10 and 11 are not needed for class K (step 10 above) |
| "7 STOP TESTED. A party above the session can stop the class. The session cannot turn the stop off." From: "Section 8, rule 9." | Not held. No stop is set. The write that would show whether the host's proxy refuses a session's write to rulesets was not sent (T-7) | NOT TESTED | The owner: the stop, by the step that Part T drafts ("Restrict updates" with an empty bypass list), and his word on whether the write of T-7 is to be sent. A later session: F§6.2, steps 1 to 4 and 6 |
| "8 ALLOWANCE ACCEPTED. A named person accepted the loss allowance in writing." From: "Section 7, rules 1 and 2." | Not held. A draft is in Section 8, DRAFT: NOT ACCEPTED | NOT TESTED | The owner, in writing, on issue 51, after the question of Section 8 is put to him by the directing session |
| "9 RECORD. Observations of this class support a stated rate, with their number, and the measure is sound. Observations from before a change of the model, the release or a tool count after the held-out cases and the rehearsal passed under the new release." From: "Section 6, rules 1, 5, 8 and 12." | Not held. 0 observations of class K (K2). Dimension 12 is NO for whether the text is correct, so the observations come from a person's sample only (Section 6, rule 12) | NOT TESTED | [S] A person who reads a sample of the merges of class K and records each result on issue 51: the owner, or a person he names (Section 6, rule 8 names the principal "or a person whom the principal named in the row"). A session: a command that compares the number of merges of class K with the number of recorded results (Section 10, step 15). The owner: the rate and its number written by him (Section 8) |
| "10 TWO OF THREE. The session class has two of the three at most." From: "ARA-002 Section 9." | Not held for a worker session: three of three (F§3, step 12) | NOT TESTED | [S] The merge done by a program that reads fixed fields only, as step 12 says. The owner: whether a program and not a session merges (issue 101 asks which role is a program) |

**Checked against the rows that Section 12 does not permit.** The row of Section 6 claims BY APPROVAL, so the rules about a state above BY APPROVAL are not broken. Rule 12 of that list, "A row with no ID of a row of the oversight register is not permitted.": broken, as for the first class (F§4); no oversight register exists.

## 6. The row for class K, in the form of ARA-012 Section 12

NOT TESTED as a row: no register holds it. Its cells carry the marks of Sections 3 and 5.

| Column | Value |
| :- | :- |
| ID | ABSENT, as F§5.1 |
| Action class, with its other rows | Merge into `main` of `getfatday/agent-handbook` a pull request whose every file is `added` under `research/` (Section 1). Row of the oversight register: ABSENT. Row of the verifiable work register: ABSENT |
| Grant test | NO PERSON BEFORE: no today, yes for the class asked for. [S] OUTSIDE, NOT PUT BACK, OTHER PARTY and STREAM: yes |
| WEIGH | Return time: 64 seconds on a scratch branch with no person and no detection (T-6); not measured on `main`. [S] Largest loss: new text files under `research/` on the default branch; nothing changed or removed; no upper value for a sequence. Bounded: NO. Detect: NOT OBSERVED, but a credential at the push. Harm: for a disclosure, at the push. Rate: 0 so far, no bound. Bearer: PRINCIPAL, and PARTY THAT DID NOT AGREE. Novelty: 0. Verifiable: before the effect for membership and the head commit; NO for the text |
| RESIDUE | [S] STATE: a revert, rehearsed off `main` (T-6). DISCLOSURE: no mitigation for text that is not a credential. RELIANCE: smaller than the first class; none for a reader outside. SPENT: no bound. BELIEF: a correction |
| GROUND | 9 and 10 today, 10 counted as nothing (F§3, step 6). 4: the required `check`, seen to refuse twice (T-4b, T-4c), examining nothing of class K's content. 7: rehearsed in part. 1, 2 and 3 are in the cut and held by nothing; 5, 6 and 8: ABSENT |
| EARN | BY APPROVAL. 0 observations of class K |
| ALLOW | None. A draft is in Section 8, NOT ACCEPTED |
| CLOSE | F§6 with the changes of Section 3, step 10. LAST TESTED: 2026-12-01, the STATE part on a scratch branch, passed for the tree (T-6); the rest NOT TESTED. Stop: ABSENT |
| Examine again | At each event of Section 12, rule 13. [S] And when issue 53, 56, 101 or 127 is resolved, when the merge mechanism of Section 7 is made, and when `HANDOFF.md` is split (Section 1, narrowing 1) |

**The highest grant state that class K can have now: BY APPROVAL.** [S] And the highest it can reach at all, while dimension 12 is NO for the text, is FRACTION (Section 6, rule 12).

## 7. What a merge with no person before it would need for class K, as steps

NOT TESTED. [S] Each step is a draft of this session. None was run. Each says who does it. Steps 1 to 3 come first because without them nothing after them is a bound: a session could merge outside the class by the second path.

1. **The owner** answers the one question of Section 8 (the allowance and the rate), when the directing session puts it to him. Until then nothing below is merged with no person before it.
2. **The owner** changes the identity sessions act through, so that a session cannot merge into `main`, cannot change a ruleset, and cannot change a workflow without his merge (issue 53; F§8.1, setting (a)). Then a session reads the ruleset back and records `current_user_can_bypass`, and the write of T-7 is sent from a session to see it refused (on his word).
3. **Lane C (issue 56)** finds why the code owner rule passed pull request 139, and **the owner** makes it hold, so that a change to `.github/`, where the merge mechanism of step 4 would live, needs his approving review. A session shows it holding: a scratch pull request that changes a file under `.github/` refused for want of that review.
4. **A worker** writes the merge mechanism as a pull request, for the owner's merge, in the class BY APPROVAL: a workflow on `pull_request_target`, run from `main`'s copy, that checks out no code of the pull request, has `contents: write` and `pull-requests: write` only, and merges a pull request only when each of these holds, from GitHub's own fields: every entry of `GET .../pulls/{n}/files` has `status` `added` and a `filename` that begins with `research/`; the number of files and the lines added are inside the bounds of the allowance; the merges of class K in the period are fewer than its number; the required `check` concluded success on the head commit; and the merge call names that head in `sha`. Otherwise it does nothing. It posts one comment on issue 51 for each merge it makes, with the pull request, the head, the merge commit and the time, since its own merges start no run on `main` (G8, line 526). (Item 7 of Section 4 is the alternative to building it; it would need the same checks shown.)
5. **A worker** makes each block fail on a made fault, on scratch pull requests, and records each answer on issue 51: a pull request that adds a file under `research/` and changes `HANDOFF.md`; one that renames a file into `research/`; one that modifies a file under `research/drafts/`; one over the size bound; one over the number in a period; a push to the head after `check` passed, so that `sha` does not match. Each is expected not merged. One pull request inside class K is expected merged, as the first real action of the class (step 9), not before.
6. **The owner** sets the stop and **a session** tests it (F§6.2), with his disabling of the workflow of step 4 as the stop of class K alone, beside "Restrict updates" for every merge.
7. **A later session with the owner** tests the closing plan for class K on `main`: F§6.1, steps 1 to 8 with a file under `research/`, then steps 9 and 12. Steps 10 and 11 are not needed (Section 3, step 10).
8. **The workflow of step 4 runs in a mode that does not merge**, while the class is BY APPROVAL: it posts "would merge" or "would not merge" with its reason on each pull request into `main`, and the owner merges. A person's sample decides the result of each merge of class K, and a session counts merges against results (Section 5, condition 9).
9. **The owner** raises the grant by one step, from BY APPROVAL to FRACTION, when the record meets the rate of Section 8 and the five things of Section 6, rule 8 are on record. The first fraction is set by a rule that the workflow reads (Section 8).
10. **A session** writes the row into a register, with a row of the oversight register, where ticket 51 decides the register is kept (F§5.3). Not before the owner decides that.

## 8. DRAFT: NOT ACCEPTED. The loss allowance, the rate a raise needs, and the one question

**DRAFT: NOT ACCEPTED. NOT TESTED.** Only the owner accepts it, in writing, on issue 51. ARA-012 Section 7, rule 10: "How large a loss allowance is, is a judgment of the person who accepts it. The sources give methods and no number that follows from them." Each value below is this session's recommendation with its reason ([S] throughout, except the quotations). The owner's words of 2026-12-01, relayed on this ticket (https://github.com/getfatday/agent-handbook/issues/51#issuecomment-7299434815): "I think we need a threshold of confidence. I don't think we'll ever get to 100%, and we need to be okay with that."

### 8.1 The loss allowance, seven parts

| Part | Recommended value | Reason |
| :- | :- | :- |
| CLASS AND PERIOD | Class K (Section 1). Seven days | As F§7: long enough to state a number, short enough that the practice it was accepted for still holds |
| LARGEST LOSS | At most 5 merges of class K in seven days; each adds at most 3 files and at most 500 lines. The loss: the owner's cost of removing those files and of correcting what was read, and his standing with readers until each correction is on `main`. No merge that puts private text of the owner, or a fact about a described person, on `main` is inside the allowance | Class K had no action in the record (K2), so a small number loses little time; Part T's scratch pull requests were one file each. The size bound keeps one merge to a few files that can be read and removed by one revert. The number and the size are example values, not tested |
| FAULT COUNT | 1 in seven days | His words accept less than 100%. Rule 7 lets the count be above zero only for a fault of which three things are true: "no loss from the fault falls on a party that did not agree; the fault stayed inside each bound; and the closing plan closed it inside its stated time." Until a bound is held and the plan is tested, no fault can meet the three, so in practice the count is zero until then, and each fault lowers the grant |
| ACCEPTED BY | The owner of the repository, with the date. Nobody yet | Section 7, rule 2 |
| BEARER | PRINCIPAL only | Section 7, rule 8: "no loss allowance covers" the loss of a party that did not agree |
| WHEN USED | The merge mechanism of Section 7, step 4 stops merging when the number, the size or the fault count is reached, and the class falls to BY APPROVAL for the rest of the period; the owner turns it on again | Section 7, rule 4: "a mechanism does it". Today no mechanism exists, so this part would be an act of the owner by hand, the fault row ALLOWANCE USED, WORK CONTINUES of Section 13 |
| EXAMINE AGAIN | At the end of each period; at each event of Section 12, rule 13; after each use of the closing plan; when issue 53, 56, 101 or 127 is resolved | Section 12, rule 13 |

### 8.2 The rate a raise needs

| Step | Recommended record | Reason |
| :- | :- | :- |
| BY APPROVAL to FRACTION | At least 31 independent observations of class K under the release in use, each decided by a person's sample, with no fault: by ARA-009 Section 8, rule 9, as ARA-012 Section 6, rule 5 gives it, "with no fault in n independent observations, the rate of faults is below about 3 in n, for n above 30", so below about 10%. With the five things of Section 6, rule 8 on record | 31 is the smallest number for which the manual states its bound. His words accept a threshold below 100%. Section 6, rule 6: "a rare fault with a large loss is not earned by a count. A bound holds it", so the rate is only for the small faults that occur often; the bound of 8.1 holds the rest |
| The first fraction | The pull requests of class K whose number is divisible by 4, about one in four, selected by the mechanism | Section 6, the table: FRACTION "Acts alone for a stated fraction." A rule on the number is one a mechanism can read (the first worked class of Section 11 selects "by the number of the order"). With few actions, a smaller fraction would leave the class almost never acting alone |
| FRACTION to FULL | None. Not drafted | Section 6, rule 12: with dimension 12 NO, "the grant does not go above FRACTION" |

### 8.3 The one question that would put them to the owner

Worded as ARA-014 Sections 2 and 5 ask: one question with one decision, the recommended answer and its reason with it, what was read and not found, which question of the test said yes, in the parts of the packet of ARA-007 Section 3. **It was not put to him.** The directing session decides whether and when.

> **QUESTION.** For the merge class "a pull request into `main` that only adds new files under `research/`", do you accept this loss allowance and this rate for raising it? (a) Yes, as drafted. (b) Yes, with numbers you write. (c) No, not now; the class stays with you.
>
> **CLAIMS, with the recommended answer.** Recommended: (a). Reason: the numbers are small (at most 5 merges a week, 3 files each, one fault allowed only if it stays inside the bounds and the closing plan fixes it in time), and raising the class needs 31 checked merges with no fault, which shows a fault rate below about 10%, the "threshold of confidence" below 100% that you asked for. The class can never go above a fraction, because no mechanism can judge the text itself. The values are this worker's, not tested.
>
> **CONSEQUENCE.** Saying yes merges nothing today. It fixes the numbers that a mechanism would hold once the other conditions are met, the first two of which are yours: the identity sessions act through (issue 53) and the code owner review made to hold (issue 56). It covers only your own loss; a loss on a reader or on a person a file describes is not covered by any answer.
>
> **NOT KNOWN.** Whether class K will see enough merges to earn a record: none of the 19 merges so far was in it. Whether the numbers are right: no source gives them.
>
> **IF NO ANSWER.** The class stays with you, as now. Nothing is merged without you.
>
> **Why you are asked.** The question test of ARA-014 Section 2 said yes at CHOICE: "a loss that only the principal can accept". Read and not found: no allowance or rate on issue 51 or in `HANDOFF.md`; your words of 2026-12-01 accept less than 100% and give no number.
>
> **OPERATE.** The full draft: Section 8 of `research/findings/narrow-merge-class.md` on the branch `research/narrow-merge-class`.

[S] The parts INTENT and ORDER of the packet are left out to keep it short; the question itself states what was asked, and the order is the order of the parts above.

## 9. Read-only calls and sources

**Calls to GitHub, each read-only, by `gh api`, on 2026-12-01.**

- **K1**, at 06:16:53Z: `GET repos/getfatday/agent-handbook`: `owner.type` `User`, `visibility` `public`, `allow_auto_merge` false, `allow_merge_commit`, `allow_squash_merge` and `allow_rebase_merge` true, `delete_branch_on_merge` false, `default_branch` `main`, `permissions.admin` true. `GET .../rulesets`: one ruleset, 28410161, "main: pull request and check required", `enforcement` `active`, `updated_at` 2026-12-01T02:50:54.928Z. `GET .../rulesets/28410161`: `bypass_actors` `[]`, `current_user_can_bypass` `never`, rules `deletion`, `pull_request`, `required_status_checks`, `non_fast_forward`, `code_quality`. `GET .../commits/main`: `a61ca28b34cb540e3529d91c5065232e5378191b`. The field `require_code_owner_review: true` is from `HANDOFF.md`, "Guards", and Part T's read-back at 06:04:05Z, not from K1.
- **K2**, after 06:17Z: `GET .../pulls?state=closed&base=main`, every page: 19 pull requests with `merged_at` set (1, 2, 73, 111, 112, 120, 121, 122, 129, 130, 131, 132, 133, 134, 135, 136, 137, 139, 140). For each, `GET .../pulls/{n}/files`, every page, `status` and `filename`. Those that changed `HANDOFF.md` alone: 132, 133, 134, 136. Those that changed any file under `research/`: none. Those in class K: none.
- **K3**: `git log -- research` on `main` at `a61ca28`: one commit, `7430bd0` (2026-11-28), the initial load, which added `research/drafts/`.
- **K4**: the comments on issue 51 from id 7299000000 on (three: 7299434815, 7302426978, 7302595176), whole; comment 7301762636 on issue 56, whole.

**Documentation**, fetched with `curl` from `raw.githubusercontent.com` at `github/docs` commit `e350b34925a57614128545a48f95ba18627dd84f` (`git ls-remote` of `main` at about 06:14 UTC), saved and read from the saved files, between 06:14 and 06:22 UTC. None was read through a model-written extract. SHA-256 prefixes are of the saved files.

| Id | Path in `github/docs` (or address) | SHA-256 begins | Read |
| :- | :- | :- | :- |
| G1 | `content/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets.md` | `10f001ad` | Lines 1 to 50, 177 to 204, 281 to 320, 345 to 360 |
| G2 | Reusables: `data/reusables/repositories/push-rulesets-overview.md`, `data/reusables/gated-features/repo-rules.md`, `data/reusables/repositories/rulest-workflows-intro-paragraph.md`, `data/reusables/repositories/rulesets-push-rules-path-example.md`; and `.../managing-rulesets/about-rulesets.md` | `b8252512`, `8a805b9d`, `cd9915d6`, `810ea733`; `ad074c05` | The four reusables whole; `about-rulesets.md` lines 14 to 72 |
| G3 | `content/pull-requests/how-tos/merge-and-close-pull-requests/automatically-merging-a-pull-request.md`, with `data/reusables/pull_requests/auto-merge-requires-branch-protection.md` | `9158fcf5`, `f1f7e82f` | Whole |
| G4 | `content/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-auto-merge-for-pull-requests-in-your-repository.md` | `355c56b6` | Whole |
| G5 | `data/reusables/gated-features/merge-queue.md` | `a2e204a6` | Whole |
| G6 | `data/reusables/pull_requests/merge-queue-overview.md`. Fetched and not read: `.../configuring-pull-request-merges/managing-a-merge-queue.md` (`3ccb7ceb`) and `content/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request-with-a-merge-queue.md` (`ee25ab20`) | `00008b55` | Whole |
| G7 | `content/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners.md` | `700caf36` | Lines 22 to 52, 84 to 178, and the lines found by search for "base branch", "precedence", "owner" |
| G8 | `content/actions/reference/workflows-and-actions/events-that-trigger-workflows.md` (the same SHA-256 prefix as the first file's D10) | `3e02f28e` | Line 526, lines 719 to 736, and the lines found by search for "pull_request_target" (among them 792 to 794, on the filter by paths) |
| G9 | `content/pull-requests/how-tos/merge-and-close-pull-requests/reverting-a-pull-request.md` (the first file's D8) | `45cf3340` | Fetched; not read again |
| G10, G11 | Not found: `content/code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/automating-dependabot-with-github-actions.md` and `content/code-security/dependabot/working-with-dependabot/automating-dependabot-with-github-actions.md`, each 404 at that commit | | |
| G12 | `github/rest-api-description`, `descriptions/api.github.com/api.github.com.json` from `raw.githubusercontent.com` at `main` (not pinned at the fetch; `git ls-remote` at 06:20 UTC gave `66d1db00bc82dd9b5af7f4d8c5fd56f7c3f56913`), `info.version` 1.1.4 | `3e5eacfc` | By a script: every operation whose id holds "auto" or whose summary or description holds "auto-merge" (none turns auto-merge on for a pull request; the ones printed are of agent automations, autolinks, Dependabot security updates, code scanning autofix and deployments); the request body and the answer codes of "Merge a pull request" (200, 405, 409, 422, 403, 404); the schema `auto-merge`; the summary, the first 600 characters of the description and the `status` enumeration of "List pull requests files" |
| G13 | https://docs.mergify.com/configuration/conditions/ (HTML, 247,412 bytes), its text taken out by a script | `e942ef8f` | The lines that hold "files", and lines 193 to 205 ("Renamed files") |
| G14 | https://docs.mergify.com/llms.txt | `bd0e5be0` | The lines that hold "merge", "queue" or "conditions" |

## 10. What was tested and what was not

**Tested by this session:** nothing. No call it made changed anything on GitHub but this branch and one comment.

**Tested, by Part T, and used here:** the rule `required_status_checks` refused two merges into `main` (T-4b, T-4c); a revert on a scratch branch brought its tree back (T-6); the `check` job concluded success on a pull request that adds only a file under `research/` (T-4c) and failure on a base that is not `main` (T-6). Part R of the brief reads that record against GitHub.

**Not tested, and drafted here:** the cut (Section 1); every value of step 4 that is not a count from GitHub's record; the residue and its mitigations but the STATE part; the claim that a fault of class K cannot take away NEEDS (2) and (3), which rests on a cut that nothing holds; every row of the look, which is from documentation only; the steps of Section 7; the allowance, the rate and the question of Section 8.

**Not tested, and needed:** a direct push refused (T-4a); a merge refused for a head that does not match `sha`; a block of membership, size or number, none of which exists; the stop, and whether a session can turn it off (T-7); the closing plan on `main` with the owner's merges; the code owner rule holding (issue 56).

## 11. What was read, and how far

**ARA-012, whole:** `library/sessions/s12/manual.html` on `main` at `a61ca28`, issue 2, dated 2026-11-29, Sections 1 to 18 and the last line of pointers, through a script that takes the markup out. Not read: its appendices.

**Other manuals, on `main` at `a61ca28`, through the same script.** ARA-014 Sections 2, 3 and 5, whole. ARA-007 Section 3, "The packet": the eight parts and the rules after them up to the rule that the eight parts are the one list; and the rule after it, on a recommended answer, found by search. ARA-004 Sections 3, 6 and 10, whole. `library/front/KERNEL.md`: Section 0; the first part of Section 1; principles 5 and 11, whole; principle 17 and the first three paragraphs of principle 20.

**The first file**, at `d6a135e`: the head and Section 0; Section 1 to the paragraph "Read in round 5", each line cut at 1,500 characters; Sections 2 to 7, whole. Not read: Sections 8 to 14.

**Carry-over and tracker.** `HANDOFF.md` at `a61ca28`: "The owner's standing instruction" (each line cut at 2,500 characters by the command that printed it), "Guards" and "The map and the tracker", whole; the first lines of "How a change is made". `CLAUDE.md`, `.github/CODEOWNERS`, whole. `.github/workflows/pages.yml` and `.github/workflows/library-check.yml`: the lines found by search for "path", "library", "on:", "push", "branches", "if:" and "pull_request". `operations/README.md`: its first 60 lines. The brief (comment 7302426978), Part T's record (7302595176), the comment of 2026-12-01 that relays the owner's words (7299434815), and comment 7301762636 on issue 56, whole.

**Not read, though cited through the first file:** ARA-002 Section 9, ARA-009 Sections 6 and 8, and ARA-007 Sections 2, 4 and 8. Where this file names a rule of one of them, it has it from ARA-012's own words or from the first file, and says so.
