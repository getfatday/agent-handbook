# Which kernel ASK questions and symptom rows can be decided from a repository's contents alone

Research for the ticket "Which kernel ASK questions and symptom rows can be decided from a repository's contents alone?" (issue 29, map issue 20). Written 2026-11-28 by one worker session.

**Status of this file.** Reading only. No audit was run on any repository, this one included. Every class below is the judgment of one session that read the cited text; no second party examined a cell. The library itself is unproven, so this file says what its text implies for an audit, not what an audit will find. This file is on a throwaway branch and is not part of the library.

## Answer in brief

- Of the **20 ASK questions**, 7 can be decided from repository files, 13 need host or runtime configuration, and none needs a person only. All 13 host-class questions have a part that repository files can still report.
- Of a **sample of 36 symptom rows** (every seventh of the 247, all twelve manuals covered), the occurrence of the fault can be decided from repository files for 7, needs host or runtime records for 24, and needs a person for 5. For 14 of the 36 the repository shows the row's probable cause or the absence of its remedy in full, for 20 in part, for 2 not at all.
- So a repository-only audit can mostly report three things: **a record is present or absent, a record has its parts, and a condition that the manual names as a probable cause is present**. It cannot report that a fault occurred, that a mechanism held, or who wrote a record.
- The manuals themselves put much of the deciding evidence outside the repository by rule (Section 2 below). That is not a gap in a particular repository; it is the handbook's design.

## 1. How sources were read

All sources are files of this repository at `origin/main`, commit `58f0a03`. `library/` is identical on that commit and on the branch this session's clone had checked out (`git diff --stat` showed three changed files, none under `library/`).

| Source | How read |
|---|---|
| `library/front/KERNEL.md` (issue 5) | In full, displayed directly. |
| `library/front/SYMPTOMS.md` (issue 3) | In full, displayed directly. Its Section 2 is the source for every "register rule N" cited below; per its own header those rows are word-for-word copies made by a program, and this session did not compare them with the manuals. |
| Manual sections, from `library/sessions/sN/manual.html` | Through a small script of this session that cuts one numbered section out of the page and removes the markup. Figures arrive as flattened text. Sections read this way, in full: ARA-001 Sections 2, 3, 4, 5, 7, 8, 9. ARA-002 Sections 5, 9, 10, 13. ARA-003 Sections 3, 4, 5. ARA-004 Section 5. ARA-005 Sections 6, 7, 8, 9. ARA-007 Sections 2, 3, 11. ARA-008 Sections 3, 7, 9. ARA-009 Sections 2, 14. ARA-010 Section 2. ARA-011 Sections 2, 3, 12. ARA-012 Sections 10, 12. |
| Fault isolation sections of ARA-002 to ARA-012 | In part: only the line of each sampled row (symptom, probable cause, action), pulled by script, plus two more lines of ARA-011 Section 13. |
| Register sections of ARA-003, 004, 005, 006, 008, 010 | In part: the first lines only (where the register is kept, the column heads, one or two example rows). |
| `library/front/GLOSSARY.md` | In part: the entries Workspace, Scope, Store location, Package, Session record. |
| `README.md`, `HANDOFF.md`, `CLAUDE.md`, `tools/chk.py` | In full, except `tools/chk.py`: first 30 lines. |

Not read: see Section 8.

**Existing partitions this file builds from (CLAUDE.md rule 6).** The library already divides "who can decide" in four places, and the classes below reuse them instead of inventing a scale: the scopes of ARA-001 Section 3; the store locations of ARA-002 Section 5; the column "Who can check it" of ARA-005 Section 6 (a command, a model, a person); and ARA-004 Section 5, rule 9, which lists what a check can and cannot confirm about a record. ARA-001 Section 8 also has seven audit checks (Section 6 below).

## 2. What "a repository's contents" is, in the handbook's own terms

The classes rest on these passages. Quotations are from the sections read as stated above.

1. **The repository is two scopes of six.** ARA-001 Section 3 gives PROJECT as "All people who work in this repository" and PATH as "One area of the repository". ORGANIZATION, HOST, USER and SESSION are outside it. The same section: "Do not put host facts in a project. The project does not know which host runs it", and the counterpart "is a session fact".
2. **The repository is one store location of four.** ARA-002 Section 5: FILE is "The workspace, under version control"; SERVICE is "A shared store with identities and history". A record at CONTEXT, SCRIPT or SERVICE is not in the repository.
3. **Record content that can hold a credential or a value about a described person is kept out of the repository by rule.** ARA-011 Section 3, rule 6: such content "does not go into a history that cannot erase one content. The record line and the pointer do." The session record is "The full record of one session that the runtime keeps" (glossary). ARA-011 Section 13 lists RECORDS IN THE HISTORY ("Files of the runtime are in the history of a workspace") as a fault. So an ASK that needs a session record is, by the handbook's own rule, mostly not answerable from the repository of a setup that follows the handbook.
4. **Checks and measures are kept away from the worker by rule.** ARA-005 Section 8, rule 3: "Keep the check outside the workspace of the worker, or make it read-only there." Rule 4: "Keep a part of the checks out of the view of the worker." ARA-009 Section 14, example row V-02: "the timing command is outside the workspace."
5. **Limits are held by the runtime.** ARA-002 Section 10: "Put each limit in the runtime. A limit in the brief only is an instruction."
6. **Where the twelve registers are kept.** Four are kept with the corpus package: the rule register "with the rules it lists" (ARA-001 Section 7), and the improvement, working context and tool registers "with the ARA-001 rule register" (ARA-006 Section 15, ARA-008 Section 13, ARA-010 Section 14). Eight are kept with the coordination register, which is kept "in the store that holds their records" (ARA-002 Section 13): the party, solution, evidence, oversight, verifiable work, records and trust registers (ARA-003 Section 9, ARA-004 Section 12, ARA-005 Section 14, ARA-007 Section 11, ARA-009 Section 14, ARA-011 Section 12, ARA-012 Section 12). That store can be FILE or SERVICE. So the manuals do not promise that any register is in the repository an audit reads: the first four travel with a package that can be bound at another scope, and the other eight follow the goal records.
7. **A file does not show who wrote it.** The glossary defines the workspace as "The files that a session can change". ARA-005 Section 8, rule 2: "Do not let it accept a record that the claimant wrote." ARA-001 Section 7, rule 5: "A statement that the agent wrote is not a proof." A run record, a look record or a register row in the repository is therefore a claim until something outside the repository shows that the runtime or a second party wrote it. The map's note on GitHub (ticket "What can GitHub hold as a mechanism outside any session", gist read on the map only) says the same of this repository today.

## 3. The classes

- **REPOSITORY.** The question as written can be settled from files under version control and their history, when the record it asks about is kept at FILE.
- **HOST.** The full answer needs something outside the repository: runtime or host configuration, a store at SERVICE, the session records the runtime keeps, the identity or permission system, the platform's settings, or a new run.
- **PERSON.** Only a person can settle it: what a person understood, read or agreed to, or a fact about the world outside every record.

Rules used to assign a class:

- A row gets the class of the **least source that settles the whole question as written**. What the repository can still say for a HOST or PERSON row is in its own column.
- **Completeness is a standing limit, not a class.** Many questions say "each". A repository shows the rows that exist; it does not show a store, tool, session class or action class that nobody registered. This applies to every REPOSITORY row and is marked (C).
- **Authorship is a standing limit** (Section 2, point 7). Where the ASK itself asks whether the runtime recorded or holds a thing, the class is HOST. Where it asks only whether a record exists, the class is REPOSITORY and the limit is marked (W).
- **(J)** marks a repository answer that needs a model or a person to judge meaning, not a command to compare form (ARA-005 Section 6: RELEVANT and SUPPORTS are decided by a model or a person).
- For a symptom row, the class is for the **occurrence**: that the symptom, as its two cells state it, is happening. A symptom is behavior over time, so most rows are HOST. The last column says whether the repository shows the **exposure**: the probable cause, or the absence of the action the manual gives.

A repository that never adopted the handbook has none of the registers. For it, every REPOSITORY row returns "no such record", which is decidable but is a finding about adoption, not about behavior.

## 4. The twenty ASK questions

Section citations are the ones the kernel gives for the ASK, plus the section that holds the evidence.

| # | Principle and ASK (short) | Class | Manual section | Example of the evidence | What repository files can still report |
|---|---|---|---|---|---|
| 1 | TEST FIRST. Does the register row show the answers of the test? | REPOSITORY (C) | ARA-009 Section 2, rule 8, and Section 14; ARA-010 Section 2; ARA-011 Sections 2 and 12 | The QUALIFY cell of a verifiable work row holds PUT BACK, DO AGAIN, SETTLED; the "Record test" cell of a records row holds its five answers. A command reads the cell. | All of it, where the register is a file. A tool or record kind with all answers no has no row by rule, so an absent row is not a fault by itself. |
| 2 | SMALLEST FIRST. A reason for each span above 1, and a size for each text that loads at START? | REPOSITORY (C) | ARA-002 Section 13, rule 3; ARA-008 Section 3, rules 1 and 10 | A coordination row with span 2 and no reason. The BASE cell of a working context row ("Map. 12 tools. Memory. 9% of FILL."). | The sizes of texts that are repository files can be measured directly. Texts that load from the host, the user scope or memory are not visible (ARA-008 Section 3, row "Text from outside the package"). |
| 3 | A CLAIM IS NOT EVIDENCE. Did the runtime record the run, on this version, with a check seen to fail? | HOST | ARA-005 Section 9, row RUN and rule 2; Section 6, rule 4 | The pipeline's own record of the run for a commit: command, exit result, output. | That a run record exists, that the version in it matches a commit in the history, and that a red-then-green record exists. Not that the runtime wrote them (W). |
| 4 | THE WORKER CANNOT REACH THE CHECK. Can the worker change the check, the measure or the run record? | HOST | ARA-005 Section 8, rules 3 and 4 | The write permissions of the worker's identity on the path of the check; a read-only mount; a required check the worker's credential cannot edit. | Where the check is. A check that is an ordinary file of the workspace, with nothing in the repository that names a holder, is an exposure. The answer "no" always comes from outside. |
| 5 | PROPOSE, THEN MAKE. Is each change of state made by a command, or by a party that did not do the work? | HOST | ARA-005 Section 8; ARA-002 Section 7 (kernel citation; Section 7 not read) | The store's record of which identity wrote each state; the platform's record of who merged. | Author and committer fields of the history, which are self-stated. The improvement register's "Promoted by" cell (ARA-006 Section 15, rule 2), which is a claim (W). |
| 6 | A MECHANISM DECIDES. Are there records of a run that put the start state back, of the cost of one round, and of a run in which the check failed? | REPOSITORY (C)(W) | ARA-009 Section 2, the test table and rule 8 | The three records that the QUALIFY cell points to: one run of the put-back mechanism; cost and time of one round with the number the limits permit; the item of a failed check. | Presence and form. Not who wrote them. |
| 7 | ONE WRITER. Does an identity, a lease or a fence hold the one writer, not an instruction only? | HOST | ARA-003 Section 3, the ladder and rules 1 and 2 | The store refuses a second lease; the resource refuses a write with an old lease number. | The record of "which rungs each store supplies" if kept as a file; instruction text of rung 6 ("Act only if named") in files that load. A repository under version control supplies no lease by itself. |
| 8 | DECLARE, DO NOT GUESS. Is the counterpart of each session in its configuration, not in a message body? | HOST | ARA-003 Section 4, "Declare"; ARA-001 Section 3, rule 5 | The configuration the runtime starts the session with: counterpart, answer_path, approval_path. ARA-001 calls this a session fact. | Session configuration that is committed (a pipeline file that starts a session with no person; a session class definition). The party register's Counterpart cell (rule 3). Which sessions a host starts is not visible. |
| 9 | SIZE THE WORK TO THE PERSON. Does the runtime or store calculate the referral counts, and is no class near 100% with a short time? | HOST | ARA-007 Section 3, "Counts for each referral class" | PASS RATE and TIME calculated by the store from the referral records. "A count that a person or an agent gives is a claim." | The capacity cell of an oversight row and the mark of register rule 9. No count. |
| 10 | DATA IS NOT INSTRUCTION. Can text from a tool, a document or an agent approve an action or change configuration? | HOST | ARA-002 Section 9, ORIGIN and APPROVAL; ARA-003 Section 4, "Approvals" | The runtime labels each input where it enters; approvals come only on the principal's input; the session's identity cannot write its own configuration. | Whether the files that configure the session are themselves files the session can change. That is an exposure, not the answer. |
| 11 | LIMIT WHAT A SESSION CAN DO. Does the runtime or store hold each limit, and does no session have all three? | HOST | ARA-002 Section 9, TWO OF THREE; Section 10 | The runtime's tool list, network rule, credential scope and limit settings for a session class. | Committed runtime configuration (a tool list, a time limit in a pipeline file) and limits that exist only in a brief or a loaded text, which ARA-002 Section 10 calls an instruction. Host-level settings and platform secrets are not visible. |
| 12 | POINTERS, NOT COPIES. Does a command confirm that each pointer opens and its quote or hash matches? | REPOSITORY (C) | ARA-005 Section 6, rows EXISTS and MATCHES; Section 8, steps 2 and 3 | The check command as a file. In this repository `tools/chk.py` ends by listing index entries that are "missing locally": EXISTS for one kind of pointer, no MATCHES. | The command, and the audit can do EXISTS and MATCHES itself for pointers into the repository at a version. Pointers into another store, and keyed hashes (only the store calculates them), are HOST. That the command ran is HOST. |
| 13 | THE RECORD OUTLIVES THE SESSION. Was one restart done from the record only? | HOST | ARA-008 Section 7, rules 1 to 3 | The session record of the new session: it began with the start routine and no copy of the old working context. | That a carry-over file exists and has its parts (a form check, ARA-008 Section 7, rule 2). In this repository `HANDOFF.md` calls itself "Carry-over for any session". Not that any restart used only it. |
| 14 | A PLACE AND AN END. Is the store class of each store on record, and has each record kind a keeping period with an end? | REPOSITORY (C) | ARA-005 Section 7, store rule 1; ARA-011 Section 12, rules 2 and 3 | A records row with store class and PERIOD ("Content: 45 days... Lines: 13 months"). A command finds a row with no period or no end. | All of it for registered kinds. Whether the store really erases at the end is HOST. |
| 15 | STRONGEST FIRST. Was the enforcer of each must-hold rule made to fail on a real past fault? | REPOSITORY (C)(W) | ARA-001 Section 5, step 7; Section 7, the Proof column and rule 5 | Proof cell "RED on a recorded past fault. REFERENCE passes. NULL does not pass", with the item it names. | Presence of the proof item, and whether it names a real past fault or a made one. Not who witnessed it. |
| 16 | EVENTS, NOT MEMORY. Does each enforcer exist, and does a session record show that it ran at its event? | HOST | ARA-001 Section 8, check ENFORCER; Section 4 | The session record or pipeline record that shows the enforcer ran at STOP or MERGE. | The first half for enforcers that are files (a test command, a schema validator, a pipeline file). An enforcer that is a permission denial at ORGANIZATION or HOST scope (example row R-03) is not in the repository. |
| 17 | THE CONSEQUENCE SETS THE LINE. Is each action that cannot be reversed named, and does it wait for approval or act inside a grant? | HOST | ARA-002 Section 9, RISK; ARA-007 Section 2; ARA-012 Section 10 | The gate in the runtime that holds the action until the principal answers. | The naming half: an oversight or tool row with NOT REVERSIBLE; a trust row for the grant. Committed permission rules, if any. |
| 18 | LOOK BEFORE YOU BUILD. Has each solution a look record in which each named source has a search call the runtime recorded? | HOST | ARA-004 Section 5, rules 4, 5 and 9 | The search calls in the session record; the NOT IN REACH state "comes from the error of the tool. The worker does not write it." | Two of the three things rule 9 says a check can confirm: the look record exists with each part, and each pointer opens with a matching quote. Rule 9 also says no check confirms that the assessment is correct. |
| 19 | PROVE BY A DIFFERENCE. Is there a trial record, with and without, for each text that loads in every session? | REPOSITORY (C)(W) | ARA-008 Section 9, test EFFECT and rule 1; ARA-001 Section 8, check EFFECT | A trial record with the paired difference and the spread, pointed to from a rule row or a working context row. | Presence, and whether it has a difference and a spread. Texts that load from outside the repository are not listed (C). |
| 20 | EARN, BOUND AND CLOSE. Has the trust row an item for each of the ten conditions, and can the session change a bound, the stop or its own grant? | HOST | ARA-012 Section 10, the ten conditions; Section 12, rules 1 and 9 | Condition 2: "A mechanism outside the session holds a bound." Condition 7: "The session cannot turn the stop off." | The first half in full: a command applies trust register rules 1, 3, 5, 6, 8 and 12 to a row. The second half is outside the session by definition. |

**Counts for the ASK questions.** REPOSITORY 7 (numbers 1, 2, 6, 12, 14, 15, 19). HOST 13 (numbers 3, 4, 5, 7, 8, 9, 10, 11, 13, 16, 17, 18, 20). PERSON 0. All 13 HOST rows have a repository part; for numbers 16, 17, 18 and 20 it is one whole half of the question.

The zero for PERSON agrees with the kernel's own sentence "A person answers ASK from records": each ASK was written to be answered from a record. Where the record a HOST row needs was never kept, the only answer left is what a person says, and ARA-005 Section 9 grades that as a report: "Never, alone."

## 5. The sample of symptom rows

**How the sample was drawn.** `SYMPTOMS.md` Section 1 holds 247 fault rows in manual order. Numbering them 1 to 247 in file order, the sample is rows 1, 8, 15, ... 246: every seventh, 36 rows. The rule was fixed before any row was classed. It gives each manual rows in proportion to its length: ARA-001 one, ARA-002 three, ARA-003 two, ARA-004 two, ARA-005 three, ARA-006 two, ARA-007 six, ARA-008 two, ARA-009 four, ARA-010 four, ARA-011 four, ARA-012 three. To check it: take the rows of Section 1 in order, skipping the head lines, and keep those whose position leaves remainder 1 when divided by 7.

"Occurrence" and "Exposure" are defined in Section 3. Exposure: YES means repository files show the probable cause or the missing remedy; PART means they show one piece of it, or show it only if a named file is kept in the repository; NO means nothing.

| Row | Manual section | Symptom | Occurrence class | Example of the evidence that settles occurrence | Exposure from repository files |
|---|---|---|---|---|---|
| 1 | ARA-001 Section 9 | LATE DRIFT | HOST | A session record in which the rule is followed early and broken late. | YES. A rule row for a must-hold rule at Layer 5 with no ON EVENT trigger and no enforcer (ARA-001 Section 8, check ENFORCER). |
| 8 | ARA-002 Section 14 | LOST DETAIL | HOST | The messages of a chain of agents, each a summary of the one before. | PART. A brief or report form in the repository that asks for a summary and has no pointer field. |
| 15 | ARA-002 Section 14 | STALE PLAN | PERSON | That "the facts changed" outside the goal is known to a person or a new look, not to any record of the plan. | PART. A plan file with no beat. (ARA-004 Section 7, which defines beats, was not read.) |
| 22 | ARA-002 Section 14 | HEAVY PLAN | PERSON | "People do not read them." Only the people can say. | PART. The size of plan documents against the size of the change is measurable from the history. No manual section read gives a threshold. |
| 29 | ARA-003 Section 10 | SENDS OUT TOO MUCH | HOST | Session records in which a party sent out work that a tool in its reach could do. | YES. ARA-003 Section 5: "The rule is the probable cause." A routing rule in a loaded file that names a type of work or uses absolute words (J). |
| 36 | ARA-003 Section 10 | VIEW AS LICENCE | HOST | The store's records of which agents acted after the registry was added. | PART. A party register with view but no standing set. Who can SEND and STOP is a permission. |
| 43 | ARA-004 Section 13 | TWINS | REPOSITORY (J) | Two solutions in the repository that meet one need. Only when both are in the repository read; twins in two repositories need both. A model or person judges sameness. | YES. No intent card or solution row for either (solution register rule 1). |
| 50 | ARA-004 Section 13 | REVIEWER BUILDS | HOST | The identity that wrote the merge was the reviewer's. | PART. The party register gives the reviewer a standing other than ADVISER. Write permission is HOST. |
| 57 | ARA-005 Section 15 | GREEN, NOT DONE | HOST | A run on the real artifact that fails while the checks pass. | PART. Items with no DIRECTNESS value; checks that exercise a stand-in (J). |
| 64 | ARA-005 Section 15 | CEREMONY | HOST | Fault records that continue across reports that each have an evidence section. | YES. The text test of ARA-005 Section 8, rule 1, applied to the check's source: a check that looks for words in the report can be passed with text only (J). |
| 71 | ARA-005 Section 15 | STALE PASS | REPOSITORY | A command compares the version in an item with the version it is used for. In this repository `HANDOFF.md` states that "kernel issues 3 and 5 are each one repair past the issue that was tested". | YES. Items with no version (ARA-005 Section 6, rule 3). |
| 78 | ARA-006 Section 16 | SHRUNK PART | REPOSITORY (J)(W) | The history shows a corpus part replaced whole with fewer words. Whether the lost words mattered is (J); that "a model wrote it" is (W). | YES. The same history; the action "Use small differences" is checkable on each change. |
| 85 | ARA-006 Section 16 | UNTESTED TEXT | HOST | What the host loads beside the package. ARA-001 Section 3, rule 6: "That text is outside the proof." | PART. A working context row whose BASE lists a text from outside the package with no writer (working context register rule 4). |
| 92 | ARA-007 Section 12 | STAMP | HOST | PASS RATE near 100% and a short TIME, calculated by the store (ARA-007 Section 3). | PART. An oversight row with a referral class and no capacity (rule 4), or with the mark of rule 9. |
| 99 | ARA-007 Section 12 | NO EVIDENCE IN THE PACKET | HOST | The packets in the store: no run record, no OPERATE pointer. | PART. A packet form kept in the repository that lacks CLAIMS and OPERATE (ARA-007 Section 3, "The packet"). |
| 106 | ARA-007 Section 12 | APPROVED, NOT UNDERSTOOD | PERSON | Ask the person what the change does. | NO. Restatements are kept with the referrals. |
| 113 | ARA-007 Section 12 | NO OBJECTION EVER | HOST | An absence across all session records. | PART. No deference cases in the suite (named in the row's action; ARA-007 Section 6 not read). |
| 120 | ARA-007 Section 12 | OLD SETTING | HOST | The model and tool list now in use against those the setting was made for. | PART. The Life cell and the record of oversight rule 10; a model version fixed in a committed file. |
| 127 | ARA-007 Section 12 | REFERRAL ON ALL WORK | HOST | The runtime asks before each action; referral counts. "The person stops reading" is PERSON. | PART. Committed permission rules that permit nothing without a question. The oversight register has no cell for the referral test's answers. |
| 134 | ARA-008 Section 14 | NO END AFTER CONDENSE | HOST | A session record: a CONDENSE, then work past the done condition. | PART. A brief form with no STOP WHEN. The TIME limit is held by the runtime. |
| 141 | ARA-008 Section 14 | WORKER ASSUMES | HOST | The owner's and the worker's session records and the brief between them. | PART. A brief form in the repository. |
| 148 | ARA-009 Section 15 | MEASURE UP, OUTCOME NOT | HOST | Runs of the second check against the lines of the rounds. | PART. A tight-loop row with no second check (compare example row V-02). |
| 155 | ARA-009 Section 15 | ALL ON ONE FAULT | HOST | The lines of the rounds of competing workers; the leases. | NO. |
| 162 | ARA-009 Section 15 | RATE WITH NO TRIALS | REPOSITORY (C) | A row with a reliability target and no SHOWN BY (verifiable work rule 8), or a rate with no number of observations (trust rule 8). A command reads the cell. | YES. |
| 169 | ARA-009 Section 15 | NO BETTER THAN ONE WORKER | HOST | Trial runs of the plain design at equal spend. | PART. No trial record of the plain design beside a design with many parts. |
| 176 | ARA-010 Section 15 | WRONG INPUTS | HOST | Refused calls counted from session records. | YES, for tool definitions that are repository files: inputs with depth, free text where a list of values exists. A command reads the depth; clear names are (J). |
| 183 | ARA-010 Section 15 | DEFINITION OBEYED | HOST | A session record in which the agent followed the text of a tool definition against the request. | YES. A tool row with OTHER STEWARD yes and no received hash, promoted hash or promotion pointer (tool register rule 5); instructions to the agent inside a committed tool definition (J). |
| 190 | ARA-010 Section 15 | MANY CALLS FOR ONE QUESTION | HOST | Counts of calls for one question, from session records. | PART. A committed tool list in which each tool is one fixed function. |
| 197 | ARA-010 Section 15 | TOOL METHOD ON ALL WORK | REPOSITORY | A tool row whose four answers are no. ARA-010 Section 2, rule 3: such a tool "has no row". The manual's own example row T-01 is one, and says so. "The work is slow" is not needed to find it. | YES. |
| 204 | ARA-011 Section 13 | PERSON IN THE LINES | REPOSITORY (C) | Record lines kept at FILE that hold a name or another direct identifier (ARA-011 Section 3, rules 2 and 9). A command searches the lines. A plain hash cannot be told from a keyed one by looking; the DETACH cell says which. | YES. Lines in a store at SERVICE are HOST. |
| 211 | ARA-011 Section 13 | ERASED BY THE PERSON, STILL KEPT | HOST | What the product or store still keeps after the person's erasure. | PART. Content that a later commit removed is still in the history (ARA-011 Section 3, rule 6). That the removal was an erasure is not in the file. |
| 218 | ARA-011 Section 13 | PROCEDURE READ THE RECORDS | HOST | Which paths a tool of another steward can read on the host. | PART. A committed tool list that names the store of records. |
| 225 | ARA-011 Section 13 | RECORD METHOD ON ALL RECORDS | REPOSITORY | A records row whose five answers are no. ARA-011 Section 2, rule 3: such a kind "has no row". | YES. |
| 232 | ARA-012 Section 13 | PUT BACK, AND NOT CLOSED | PERSON | A loss that stayed with a party outside the system. | YES. A trust row whose RESIDUE cell lists no kind, or whose WEIGH cell does not say what the return leaves. |
| 239 | ARA-012 Section 13 | WORKERS ABOVE THE OWNER | HOST | The bounds the runtime gave each worker, and the rate counted in total. | PART. Committed worker configuration that repeats the owner's bounds. |
| 246 | ARA-012 Section 13 | THIRD PARTY PAID | PERSON | That a loss fell on a party that did not agree. | YES. Trust register rule 4: a row "with a loss allowance that covers a loss of a PARTY THAT DID NOT AGREE is not permitted." A command reads the row. |

**Counts for the sample, occurrence.** REPOSITORY 7 (rows 43, 71, 78, 162, 197, 204, 225). HOST 24 (rows 1, 8, 29, 36, 50, 57, 64, 85, 92, 99, 113, 120, 127, 134, 141, 148, 155, 169, 176, 183, 190, 211, 218, 239). PERSON 5 (rows 15, 22, 106, 232, 246).

**Counts for the sample, exposure.** YES 14 (rows 1, 29, 43, 64, 71, 78, 162, 176, 183, 197, 204, 225, 232, 246). PART 20. NO 2 (rows 106, 155).

**Both tables together, 56 rows.** REPOSITORY 14. HOST 37. PERSON 5.

Three patterns in the sample, stated as observations on 36 rows and no more:

- Five of the seven REPOSITORY rows are faults **of a record** (a version, a rate, a row that should not exist, a line that names a person), not faults of behavior.
- The two "method on all work" rows sampled from manuals with a short test whose answers the register holds (ARA-010, ARA-011) are decidable; the one from ARA-007 (REFERRAL ON ALL WORK) is not, because the oversight register has no cell for the referral test. The kernel's ASK 1 names only ARA-009 to ARA-011 for the same reason.
- Two of the five PERSON rows (232, 246) have a full repository exposure: the register rule can fail the row before the loss occurs, though nothing in a repository shows the loss.

## 6. The seven audit checks the library already has

ARA-001 Section 8 lists audit checks for the rule register. Classed the same way, as a side result (seven rows, same reading, same limits):

| Check | Fails when | Class |
|---|---|---|
| ENFORCER | A row names no enforcer, or the enforcer does not exist. | REPOSITORY for enforcers that are files; HOST otherwise. |
| CHANGE | A rule file changes and the register or the tests do not. | REPOSITORY (history). |
| BUDGET | The MAP is larger than its limit. | REPOSITORY, if the map and its limit are files. |
| CONFLICT | Two rules give opposite instructions. | REPOSITORY (J). |
| USE | A procedure has not loaded in the review period. | HOST (session records). |
| EFFECT | Paired trials show no difference larger than the spread. | REPOSITORY for the record (W); HOST for a new trial. |
| EXPIRY | An exception is past its expiry date. | REPOSITORY. |

## 7. What this sets for an audit that reads only a repository

It can report, by command:

- that a register or record is present or absent, and whether a row has the parts and marks its manual requires (the "is not permitted" rules below each register are written in this form);
- EXISTS and MATCHES for pointers into the repository;
- version agreement between an item and the history;
- sizes of texts that are repository files;
- content that the handbook says must not be in a history (runtime files, direct identifiers in lines).

It can report, by a model's or person's judgment of text (J): a routing rule that names a type of work, a check that reads the claimant's words, opposite instructions, two solutions for one need.

It cannot report from the repository alone:

- that any fault of behavior occurred (24 of 36 sampled rows need records the runtime or store keeps);
- that any mechanism holds (ASK 4, 7, 10, 11, 20: the answer "no, the session cannot" is always outside the repository);
- who wrote any record it reads (W);
- anything about stores, tools, sessions or texts that nobody listed (C);
- what a person read, understood or agreed to.

One consequence for the wording of findings: for a HOST row the honest repository-only finding is "the repository shows this condition; whether the fault occurs is not known from here", not "this fault is present".

## 8. Looked for and not found; not read; not verified

**Looked for and not found.**
- A statement in the library of what an audit of a repository reads. `README.md` says only that the planned audit "reads a repository, reports where it departs from the handbook, and changes nothing". No manual section read defines the audit's inputs.
- A rule that any register must be at the store location FILE. None of the twelve placement sentences read says so (Section 2, point 6).
- A threshold for HEAVY PLAN, and values for the warnings of ARA-008 Section 9 (that section says "The warnings have no values").
- A cell in the oversight register for the answers of the referral test.

**Not read.**
- 211 of the 247 fault rows were not classed. The counts are for the sample and are not a proportion of the whole with any stated error.
- The 99 rules below the registers were read as copied in `SYMPTOMS.md` Section 2 and were not classed one by one, though most are written as form rules on a row.
- The thirty signs of kernel Section 4 were read and not classed: the ticket asks for ASK questions and symptom rows.
- Whole manuals were not read. Of ARA-006 only one fault line and the first lines of Section 15. Of every manual, the sections not listed in Section 1. Cited-but-unread sections are marked in the tables (ARA-002 Section 7, ARA-004 Section 7, ARA-007 Section 6). ARA-005 Section 3 (item fields, DIRECTNESS, witness) was not read; the tables use those names as other read sections cite them.
- Appendix K of the kernel, the unified view, the resolution log and `read.html` were not read. This file changes nothing under `library/`.
- The other research files on this map were not opened; only their one-line gists on the map.

**Not verified.**
- Nothing was run against a real repository. Each "a command reads the cell" is a statement about the form of the rule, not a tested check.
- The classes assume the registers have the columns of the manuals' example rows. Each of ARA-008, 009, 010, 011 and 012 says of its own register that the form is synthesis.
- The section-cutting script was checked only by reading its output; a section whose heading it failed to match would have come back empty, and none did.
- What a given host keeps in the repository differs by product. No product's files were examined, so "committed runtime configuration" names a possibility, not a fact about any runtime.
