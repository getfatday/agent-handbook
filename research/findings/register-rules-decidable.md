# Which rules below the registers can a command decide from a register kept as a file?

Research for [issue 62](https://github.com/getfatday/agent-handbook/issues/62) of the map in issue 20. Reading only. No check was written and nothing was run on a real system. The classes are the reading of one session; no second party examined them.

## 1. Answer in brief

- **The figure 99 is the count of all rules below the twelve registers, not of the rules that say "is not permitted".** 99 rules stand below the registers. 68 of them contain the words "not permitted" (72 times, because four rules say it twice). The other 31 say "mark", "record", "examine again", or state an exception or an example.
- **Of the 68 rules that say "not permitted":** 35 can be decided from the row alone, 19 from the row plus other files, 14 not without a host record or a person.
- **Of the other 31:** 6 from the row alone, 7 from the row plus other files, 15 not without a host record or a person, 3 state no test of a row.
- **All 99:** 41 row alone, 26 row plus other files, 29 host record or person, 3 no test.
- **"Row alone" has a condition that the library does not meet today.** The registers are printed as tables whose cells hold prose, with no schema, and several cells hold two or three things together. Of the 68 rules, the printed register has a cell of its own for what the rule reads in 37 cases, a cell that holds it together with other things or in prose in 23, and no cell in 8. A command decides a "row alone" rule only after the register has a fixed form. 33 of the 35 "row alone" rules read a cell the register prints for them.
- **"Row alone" decides the form, not the fact.** A command can say that a cell is empty or holds a stated value. It cannot say that the keeper exists, that the limit holds, or that the test was run.
- **The library does not say that a register is kept as a file.** It says where each register is kept: four "with the corpus package" and eight "in the store that holds the goal records". A store has one of four store locations (CONTEXT, SCRIPT, FILE, SERVICE), so only some adopters would have a register in a file. Section 5 has the passages.

## 2. How the text was read

| Source (in the worktree, at commit `a7d73a1` of `main`) | How read |
|---|---|
| `library/front/SYMPTOMS.md`, Section 2 "Rules below the registers" | In full, as text. |
| The twelve register sections: ARA-001 Section 7, ARA-002 Section 13, ARA-003 Section 9, ARA-004 Section 12, ARA-005 Section 14, ARA-006 Section 15, ARA-007 Section 11, ARA-008 Section 13, ARA-009 Section 14, ARA-010 Section 14, ARA-011 Section 12, ARA-012 Section 12 (`library/sessions/sN/manual.html`) | In full, through a markup-stripping script of this session (table cells joined by a bar, one list item to a line). The script was checked only by reading its output. |
| The same sections, compared with `SYMPTOMS.md` | A script of this session compared each rule, word for word, after the same stripping: 99 of 99 identical, in the same order. The repository's own `tools/vfy.py` was not run. |
| `library/front/KERNEL.md` | Sections 0 to 5 in full; Section 6 in part; Section 7 and Appendix K not read (the output was cut). |
| `library/front/GLOSSARY.md` | Thirteen entries only (Register, Record, Goal record, Store, Store location, Workspace, Runtime, Checker, Scope, Item, Corpus, Package, Exception). |
| `library/front/unified.html` | Section 2 (the registers) and the table of spans, as stripped text. The rest by word search only. |
| `library/front/read.html`, `library/front/log.html` | Word search for "register" only. |
| Other sections of the manuals | Not read as sections. Single lines found by word search: the definition of a thing a rule reads (look record, calibration record, finish check, ceiling, run spread, SHOWN BY, WHEN USED, copy list, finder cases and others) and the rows of the "rule placement" tables of ARA-007 to ARA-012 that name a register. |
| `HANDOFF.md`, `CLAUDE.md` | In full. |

A rule that cites a section ("Section 5, rule 4") was classed from the rule's own words and the register's printed cells. The cited section was opened only where the table in Section 4 says so. A reading of each cited section could move a rule from one class to another.

## 3. The classes

The class is the least input that decides the whole rule as it is written.

- **ROW.** The cells of the row decide it, or (one rule) the rows of one register. Condition: the register is a file, each thing the rule reads has its own cell, and a value of a closed set is written in the words of the manual.
- **ROW + FILES.** The row and one or more other files: a second register, a record that the row points to (look record, calibration record, item, exception, promotion), or a part of the corpus package (a case, a tool definition, a tool list, a check). Condition: those are files in reach of the command. The library does not require that. A rule that asks for a pointer or an ID is in this class, because a pointer that opens nothing is no pointer (kernel, principle 12).
- **HOST OR PERSON.** Not decided without a record that the runtime or the store wrote (who did an act, what the runtime holds, what a party can reach, that an event occurred), or without the judgment of a person. For most of these a command can still flag the row; the last column says what it can read.
- **NO TEST.** The rule states no test of a row.

"Cell printed" says if the register, as the manual prints it, has a place for what the rule reads: YES (a cell of its own, or a cell that names it), PART (inside a cell that holds other things too, or as prose), NO (no cell).

## 4. One row for each rule

### 4.1 The 68 rules that say "not permitted"

| Manual section | Register | Rule | Class | Cell printed | What the rule reads | What a command can and cannot read |
|---|---|---|---|---|---|---|
| ARA-002 Section 13 | Coordination | 1 | ROW | YES | No CHECKER | Checker cell empty. |
| ARA-003 Section 9 | Party | 3 | ROW | YES | WORKER or ADVISER with no declared counterpart | Standing and Counterpart cells. That the configuration of the session declares the same value (ARA-003 Section 4) is a host fact. |
| ARA-003 Section 9 | Party | 4 | ROW + FILES | NO | Counterpart AGENT or NONE and no finish check | The register prints no cell for the finish check. It is a check at STOP: a control of the corpus package or a setting of the runtime. |
| ARA-004 Section 12 | Solution | 1 | ROW + FILES | NO | State INTENT or IN WORK and no look record | State cell, then the look record. The register prints no cell that points to it. ARA-004 Section 5 says a check can confirm that the look record exists and has each part. |
| ARA-004 Section 12 | Solution | 2 | ROW | YES | State AVAILABLE, two or more consumers, no steward | State, Consumers and Steward cells. Consumers must be a list a command can count. |
| ARA-005 Section 14 | Evidence | 1 | ROW | YES | Witness CLAIMANT and a floor above D | Witness and Floor cells. The Floor cell must start with the letter. |
| ARA-005 Section 14 | Evidence | 2 | ROW + FILES | PART | Type JUDGMENT, effect 'blocks', no calibration record | Type cell is printed. The effect and the calibration record are prose inside the Handoff check cell. The calibration record itself is a record outside the row. |
| ARA-005 Section 14 | Evidence | 3 | ROW | YES | No life | Life cell empty. |
| ARA-006 Section 15 | Improvement | 1 | ROW + FILES | PART | Corpus part and no case, after the next release | Part and Case cells, then the release the row entered (rule 5; no cell printed) against the releases of the package. |
| ARA-006 Section 15 | Improvement | 2 | HOST OR PERSON | PART | The party that promoted is the party that wrote the change | 'Promoted by' is printed; the writer of the change is not. Who did an act is not shown by a cell: it needs a record the runtime or the store wrote. |
| ARA-006 Section 15 | Improvement | 3 | ROW | YES | Part CONTROLS and no RED proof | Part and Proof cells: the word RED. That the RED run occurred is a run record outside the row. |
| ARA-006 Section 15 | Improvement | 4 | ROW | YES | No life | Life cell empty. |
| ARA-007 Section 11 | Oversight | 1 | ROW | PART | No accountable person | One cell holds the accountable person and the fallback together. |
| ARA-007 Section 11 | Oversight | 2 | ROW | YES | Latitude 4 or 5 for ACT and no operating range | Fourth value of the Latitude cell, and the Operating range cell. Two example rows hold prose in the Latitude cell (O-02, O-06). |
| ARA-007 Section 11 | Oversight | 3 | HOST OR PERSON | PART | Latitude 3, 4 or 5 and no fallback, unless each action is reversible inside the workspace | Row alone: flags the row. The 'unless' part has no cell and is a judgment on each action of the work class. |
| ARA-007 Section 11 | Oversight | 4 | ROW | YES | A referral class and no capacity | One cell holds the referral classes and the capacity together. |
| ARA-007 Section 11 | Oversight | 5 | ROW + FILES | NO | NOT REVERSIBLE in the referral test and latitude 5 for ACT | The register has no place for the answers of the referral test (found by issue 29 also). Rule 12 adds a look in the trust register. Nearest value in a file: RECOVER of the verifiable work rows that carry this row's ID; not established here that it is the same answer. |
| ARA-007 Section 11 | Oversight | 6 | HOST OR PERSON | NO | The party that set the latitude is an agent | No cell. Who did an act. ARA-007 places it at Layer 1: 'a record that the session cannot write'. |
| ARA-007 Section 11 | Oversight | 7 | ROW + FILES | NO | Above the ceiling without an exception (reason, expiry date, approver) | The ceiling is a rule of the rule register (ARA-007 Section 4); the exception is a record. Neither has a cell here. |
| ARA-007 Section 11 | Oversight | 8 | ROW | YES | No life | Life cell empty. |
| ARA-008 Section 13 | Working context | 1 | HOST OR PERSON | PART | FILL or RESULT SIZE value only in text is not a limit; mark it INSTRUCTION ONLY | Row alone: the mark, or the words 'Limit in the runtime'. That the runtime holds the limit is a fact of the runtime. |
| ARA-008 Section 13 | Working context | 2 | ROW | YES | Permits CONDENSE or names a restart point, and no place for the carry-over | REDUCE and RESTART cells. |
| ARA-008 Section 13 | Working context | 3 | ROW + FILES | PART | Restart point whose carry-over is at the store location CONTEXT or SCRIPT | The cell names a record ('the unit record'), not a store location. The Store cell of the coordination register has the location; no cell links a session class to a goal. |
| ARA-008 Section 13 | Working context | 4 | ROW + FILES | PART | BASE has a text from outside the package with no recorded writer | Needs the contents of the package to know what is outside it, and the record of the writer (ARA-008 Section 3), which has no cell. What loads in fact is a host fact. |
| ARA-008 Section 13 | Working context | 5 | ROW | YES | No life | Life cell empty. |
| ARA-009 Section 14 | Verifiable work | 1 | ROW | YES | Tight loop and a round test that did not pass | ITERATE and QUALIFY cells, if the three answers are written in a fixed form. |
| ARA-009 Section 14 | Verifiable work | 2 | HOST OR PERSON | NO | Tight loop in which the worker can write the measure command, the round size or the lines | Write permissions of the session. ARA-009 places it at Layer 2. |
| ARA-009 Section 14 | Verifiable work | 3 | ROW | YES | Tight loop and no recorded run spread | ITERATE cell. |
| ARA-009 Section 14 | Verifiable work | 4 | HOST OR PERSON | PART | Tight loop and no END that the runtime holds; mark INSTRUCTION ONLY | Row alone: an END is written, and the mark. That the runtime holds it is a fact of the runtime. |
| ARA-009 Section 14 | Verifiable work | 5 | ROW + FILES | PART | SETTLED yes and no item of a run in which the check failed | The QUALIFY cell says 'was seen to fail' in prose. An item is a stored record; the row would need a pointer to it. |
| ARA-009 Section 14 | Verifiable work | 6 | ROW + FILES | PART | REVERT or COMPENSATE with no tested return is NOT TESTED; that mark with a tight loop, or with no person present, is not permitted | Row alone: the mark with a tight loop. 'No person present' is the counterpart, in the party register or the configuration. That the return was tested needs the record of the test. |
| ARA-009 Section 14 | Verifiable work | 7 | ROW | YES | COMPENSATE and no action key | RECOVER cell. |
| ARA-009 Section 14 | Verifiable work | 8 | ROW | YES | A reliability target and no SHOWN BY | TARGET cell. The second sentence (NOT MEASURED) needs the trial records. |
| ARA-009 Section 14 | Verifiable work | 9 | ROW | YES | A lowest rate of 100% | TARGET cell. |
| ARA-009 Section 14 | Verifiable work | 10 | ROW | YES | No life | Life cell empty. |
| ARA-009 Section 14 | Verifiable work | 11 | ROW + FILES | YES | No ID of a row of the oversight register | Row alone: an ID of the form O-nn is present. That it names a row needs the oversight register. |
| ARA-010 Section 14 | Tool | 1 | ROW + FILES | PART | ACTS yes and no stated class for each resource | Row alone: a stated class is present. 'Each resource' needs the list of resources, which is in the tool definition. |
| ARA-010 Section 14 | Tool | 2 | ROW | YES | ONE PURPOSE with two recovery classes on one resource | SHAPE and DECLARE cells. |
| ARA-010 Section 14 | Tool | 3 | ROW + FILES | YES | ACTS yes, no pointer to a verifiable work row, in a tool list | Row alone: a pointer V-nn is present. Needs that register and the tool lists, which the runtime makes with the register (ARA-010 Section 7). |
| ARA-010 Section 14 | Tool | 4 | ROW | YES | Stated class COMPENSATE and no input for the action key | DECLARE cell. The tool definition can confirm it: a file of the package. |
| ARA-010 Section 14 | Tool | 5 | ROW + FILES | YES | OTHER STEWARD yes and no received hash, promoted hash or pointer to its promotion | Row alone: the three are present. The pointer opens in the improvement register. |
| ARA-010 Section 14 | Tool | 6 | ROW + FILES | PART | Trigger ON DEMAND in a session class that has no finder cases | Finder cases belong to the session class, not to the tool row. Needs the cases of the package. |
| ARA-010 Section 14 | Tool | 7 | ROW | YES | SHARED yes and no selection cases | EXERCISE cell. That the cases exist needs the package. |
| ARA-010 Section 14 | Tool | 8 | HOST OR PERSON | PART | PROGRAM with no confined place or one bound only; QUERY or PROGRAM that can do an outside action | Row alone: the first sentence, from what DECLARE says. What a tool can reach is a fact of the runtime. |
| ARA-010 Section 14 | Tool | 9 | ROW + FILES | PART | NOT REVERSIBLE in the tool list of a class with counterpart NONE; NOT REVERSIBLE with no rehearsal form or no size bound | Row alone: the second sentence. The first needs the tool lists, the counterpart of the session class and, by rule 12, the trust register. |
| ARA-010 Section 14 | Tool | 10 | ROW | YES | No life | Life cell empty. |
| ARA-011 Section 12 | Records | 1 | HOST OR PERSON | YES | No keeper; a keeper that is not a person | Row alone: Keeper cell empty. The example cells hold roles; that a keeper is a person is not shown by the cell. |
| ARA-011 Section 12 | Records | 2 | ROW | YES | No period for the content; no period for the lines, or lines shorter than content | PERIOD cell, if both periods are durations. Some example rows count the content period from an event (K-04, K-06). |
| ARA-011 Section 12 | Records | 3 | ROW | YES | A keeping period with no end (KNOWLEDGE lines excepted) | PERIOD cell and the store class in the second cell. |
| ARA-011 Section 12 | Records | 4 | HOST OR PERSON | PART | Content about a described person or a credential, in a history or store that cannot erase one content | Row alone: the answer ABOUT A PERSON, and DETACH naming the history of the workspace. That a store can erase one content is a fact of the store. |
| ARA-011 Section 12 | Records | 5 | ROW | YES | AS RECEIVED yes and no exclusion at capture | Record test and EXCLUDE cells. That the runtime excludes is a host fact. |
| ARA-011 Section 12 | Records | 6 | ROW | YES | LOADED LATER yes and readers 'each party' or not listed | Record test and READERS cells. |
| ARA-011 Section 12 | Records | 7 | ROW | YES | COPIED OUT yes and no copy list | Record test and DETACH cells. |
| ARA-011 Section 12 | Records | 8 | HOST OR PERSON | PART | Session record kept for less than the interval of a job that reads it, or two intervals of the sample | Row alone: only where the row states the lowest time, as K-01 does. The intervals are schedule facts ('The timer is a host fact', D-48). ARA-011 places it as 'a command that reads the register'. |
| ARA-011 Section 12 | Records | 9 | ROW | YES | MEMORY with notes about a described person, and no view or no path for an erasure | REMEMBER and ERASE cells. |
| ARA-011 Section 12 | Records | 10 | ROW | YES | A session, a worker, an owner or an improver can erase | ERASE cell: what the row says. What the store permits is a fact of the store (Layer 2 in ARA-011). |
| ARA-012 Section 12 | Trust | 1 | ROW + FILES | NO | FRACTION or FULL and one of the ten conditions has no item | EARN cell for the state. The register prints no cell for the ten items; an item is a stored record. ARA-012 places it as 'a command that reads the register'. |
| ARA-012 Section 12 | Trust | 2 | HOST OR PERSON | PART | FRACTION or FULL and the class can leave one of the four things with no mitigation | Row alone: the words 'no mitigation' in RESIDUE. What a class can leave is a judgment. |
| ARA-012 Section 12 | Trust | 3 | ROW | YES | FRACTION or FULL and NO for BOUNDED | EARN and WEIGH cells. That a mechanism holds the bound is a host fact. |
| ARA-012 Section 12 | Trust | 4 | ROW | YES | A loss allowance that covers a loss of a PARTY THAT DID NOT AGREE | Bearer in ALLOW. The case 'shown to leave none' (Section 7, rule 12) needs two records and a person. |
| ARA-012 Section 12 | Trust | 5 | ROW | PART | A loss allowance and no named person, no period or no WHEN USED | ALLOW cell. No example row holds an entry named WHEN USED. |
| ARA-012 Section 12 | Trust | 6 | ROW | YES | Closing plan NOT TESTED and a grant above BY APPROVAL | CLOSE and EARN cells. |
| ARA-012 Section 12 | Trust | 7 | HOST OR PERSON | PART | Detect plus first action longer than the time to harm, and the allowance does not accept that harm | Row alone: the comparison of times, if written as durations. That the allowance accepts the harm is a reading of prose. |
| ARA-012 Section 12 | Trust | 8 | ROW | YES | A rate and no number of observations | EARN cell. |
| ARA-012 Section 12 | Trust | 9 | HOST OR PERSON | NO | The party that raised the grant is an agent, or the worker | No cell. Who did an act. ARA-012 places it at Layer 2: the permissions of the store. |
| ARA-012 Section 12 | Trust | 10 | HOST OR PERSON | PART | Fault count above zero and one of the three things is not true | Row alone: flags a count above zero. The three things are facts of each fault, in the records of the actions. |
| ARA-012 Section 12 | Trust | 11 | ROW + FILES | PART | A judge as a ground, with no calibration record or a made-case rate written as the rate on real work | Row alone: GROUND names ground 8. Needs the calibration record; the second half is a reading of it. |
| ARA-012 Section 12 | Trust | 12 | ROW + FILES | PART | No ID of a row of the oversight register | Needs the oversight register. No example row of the trust register holds an O- ID: A-01 and A-02 say 'its own row', A-03 to A-05 name none. |

Count by register:

| Register | Manual section | Rules | ROW | ROW + FILES | HOST OR PERSON | NO TEST |
|---|---|---|---|---|---|---|
| Rule | ARA-001 Section 7 | 0 | 0 | 0 | 0 | 0 |
| Coordination | ARA-002 Section 13 | 1 | 1 | 0 | 0 | 0 |
| Party | ARA-003 Section 9 | 2 | 1 | 1 | 0 | 0 |
| Solution | ARA-004 Section 12 | 2 | 1 | 1 | 0 | 0 |
| Evidence | ARA-005 Section 14 | 3 | 2 | 1 | 0 | 0 |
| Improvement | ARA-006 Section 15 | 4 | 2 | 1 | 1 | 0 |
| Oversight | ARA-007 Section 11 | 8 | 4 | 2 | 2 | 0 |
| Working context | ARA-008 Section 13 | 5 | 2 | 2 | 1 | 0 |
| Verifiable work | ARA-009 Section 14 | 11 | 6 | 3 | 2 | 0 |
| Tool | ARA-010 Section 14 | 10 | 4 | 5 | 1 | 0 |
| Records | ARA-011 Section 12 | 10 | 7 | 0 | 3 | 0 |
| Trust | ARA-012 Section 12 | 12 | 5 | 3 | 4 | 0 |
| **All** | | **68** | **35** | **19** | **14** | **0** |

### 4.2 The other 31 rules

| Manual section | Register | Rule | Class | Cell printed | What the rule reads | What a command can and cannot read |
|---|---|---|---|---|---|---|
| ARA-001 Section 7 | Rule | 1 | HOST OR PERSON | YES | No enforcer: permitted only for a judgment call; mark it | Row alone: Enforcer cell empty. That the rule is a judgment call is a person's reading. The register prints no cell for the mark. |
| ARA-001 Section 7 | Rule | 2 | HOST OR PERSON | NO | Rule with no enforcer broken a second time moves up a layer, at build time | Needs session records of the two breaks and of where the edit was made. |
| ARA-001 Section 7 | Rule | 3 | ROW + FILES | NO | Each exception has a reason, an expiry date and an approver; expired fails | Needs the exception record; the register prints no cell for it. With it, a command compares the date (the EXPIRY audit check of ARA-001 Section 8). |
| ARA-001 Section 7 | Rule | 4 | NO TEST | - | Bad pattern already common: fail only when a change adds instances | Says how an enforcer counts. It is no test of a register row. |
| ARA-001 Section 7 | Rule | 5 | ROW + FILES | YES | Proof names an item and its witness; the witness is not the controlled party | Row alone: Proof cell filled. The item and its witness field are a record outside the row. |
| ARA-001 Section 7 | Rule | 6 | ROW + FILES | PART | Judge as enforcer has a calibration record, or is marked as advice | Row alone: Enforcer cell names a judge, and the words 'calibration record' or 'advice' appear. That the calibration record exists needs the record. |
| ARA-002 Section 13 | Coordination | 2 | ROW | PART | No OWNER is a queue; mark it | Owner cell empty and no mark. The register prints no cell for the mark. |
| ARA-002 Section 13 | Coordination | 3 | ROW | NO | Record the reason for each span larger than 1 | Span cell above 1 and no reason. The register prints no cell for the reason, and the rule does not say where it is recorded. |
| ARA-002 Section 13 | Coordination | 4 | HOST OR PERSON | NO | Examine again at a model change; keep enforcers until EFFECT shows no difference | An event of the host, an act of examination and trial records. |
| ARA-003 Section 9 | Party | 1 | ROW | YES | A goal has one OWNER row | Decided across the rows of one register, not from one row. |
| ARA-003 Section 9 | Party | 2 | HOST OR PERSON | PART | OBSERVER with rung 6 only: mark it; move up on a second act without an award | Row alone: Standing and Highest rung cells, and a mark. The second act is in session records. |
| ARA-003 Section 9 | Party | 5 | HOST OR PERSON | NO | Examine again when a tool is added to a party | An event and an act of examination. |
| ARA-004 Section 12 | Solution | 3 | ROW | YES | Verdict SEPARATE has a review beat | Verdict and Next beat cells. |
| ARA-004 Section 12 | Solution | 4 | HOST OR PERSON | PART | Examine again when a consumer is added; a third consumer is a reason to propose EXTRACT | Row alone: three or more consumers can be flagged. The examination is an act. |
| ARA-004 Section 12 | Solution | 5 | NO TEST | - | Twins already common: fail only when a change adds one more | Says how an enforcer counts. It is no test of a register row. |
| ARA-005 Section 14 | Evidence | 4 | HOST OR PERSON | PART | Handoff check that passes the text test is guidance; mark it | The text test (can the claimant pass with text only?) is a reading of the check, not of the row. |
| ARA-005 Section 14 | Evidence | 5 | ROW | NO | Record the highest grade the system can give; a floor above it needs a person | Compare two letters. The register prints no cell for the highest grade. |
| ARA-005 Section 14 | Evidence | 6 | HOST OR PERSON | NO | Examine again when a tool is added | An event and an act of examination. |
| ARA-006 Section 15 | Improvement | 5 | ROW | NO | Record the release that the row entered and the release that removed it | The register prints no cell for either release. |
| ARA-007 Section 11 | Oversight | 9 | HOST OR PERSON | NO | PASS RATE near 100% in the last period: mark it, change it | The count comes from referral records, which the runtime or the store calculates. 'Near 100%' has no number in the rule. |
| ARA-007 Section 11 | Oversight | 10 | ROW + FILES | NO | Record the accountable person at each change of the setting, and the evidence for each increase | No cell. Needs a history of the row and the items of evidence. |
| ARA-007 Section 11 | Oversight | 11 | HOST OR PERSON | NO | Examine again at a model change, a new tool, each fault | Events and an act of examination. |
| ARA-007 Section 11 | Oversight | 12 | ROW + FILES | NO | Rule 5 does not apply where the trust register has a grant FRACTION or FULL; the row carries that ID | Needs the trust register. No example row carries an A- ID. |
| ARA-008 Section 13 | Working context | 6 | ROW + FILES | PART | A FILL value that no test gave is marked NOT MEASURED | Row alone: the mark. That a test gave the value needs the record of the test. |
| ARA-008 Section 13 | Working context | 7 | HOST OR PERSON | NO | Examine again at a model change, a new tool, a larger BASE SIZE | Events, a count of the runtime and an act of examination. |
| ARA-009 Section 14 | Verifiable work | 12 | HOST OR PERSON | NO | Examine again at a model change, a new tool, a changed check | Events and an act of examination. |
| ARA-009 Section 14 | Verifiable work | 13 | NO TEST | - | V-05 is an example; a fixed-form message can have its own row with a pointer to the trust register | Permits a row. It forbids none. |
| ARA-010 Section 14 | Tool | 11 | HOST OR PERSON | NO | Examine again at a change of the model, the definition, the steward, a resource | Events and an act of examination. |
| ARA-010 Section 14 | Tool | 12 | ROW + FILES | NO | First sentence of rule 9 does not apply with a grant FRACTION or FULL; the row carries that ID | Needs the trust register. |
| ARA-011 Section 12 | Records | 11 | HOST OR PERSON | YES | Examine again at the events the last column names | Events and an act of examination. |
| ARA-012 Section 12 | Trust | 13 | HOST OR PERSON | YES | Examine again at the events of the last column and at each change | Events and an act of examination. |

Count by register:

| Register | Manual section | Rules | ROW | ROW + FILES | HOST OR PERSON | NO TEST |
|---|---|---|---|---|---|---|
| Rule | ARA-001 Section 7 | 6 | 0 | 3 | 2 | 1 |
| Coordination | ARA-002 Section 13 | 3 | 2 | 0 | 1 | 0 |
| Party | ARA-003 Section 9 | 3 | 1 | 0 | 2 | 0 |
| Solution | ARA-004 Section 12 | 3 | 1 | 0 | 1 | 1 |
| Evidence | ARA-005 Section 14 | 3 | 1 | 0 | 2 | 0 |
| Improvement | ARA-006 Section 15 | 1 | 1 | 0 | 0 | 0 |
| Oversight | ARA-007 Section 11 | 4 | 0 | 2 | 2 | 0 |
| Working context | ARA-008 Section 13 | 2 | 0 | 1 | 1 | 0 |
| Verifiable work | ARA-009 Section 14 | 2 | 0 | 0 | 1 | 1 |
| Tool | ARA-010 Section 14 | 2 | 0 | 1 | 1 | 0 |
| Records | ARA-011 Section 12 | 1 | 0 | 0 | 1 | 0 |
| Trust | ARA-012 Section 12 | 1 | 0 | 0 | 1 | 0 |
| **All** | | **31** | **6** | **7** | **15** | **3** |

### 4.3 The count of rules

| Manual section | Register | Rules | Say "not permitted" | Times the words occur |
|---|---|---|---|---|
| ARA-001 Section 7 | Rule | 6 | 0 | 0 |
| ARA-002 Section 13 | Coordination | 4 | 1 | 1 |
| ARA-003 Section 9 | Party | 5 | 2 | 2 |
| ARA-004 Section 12 | Solution | 5 | 2 | 2 |
| ARA-005 Section 14 | Evidence | 6 | 3 | 3 |
| ARA-006 Section 15 | Improvement | 5 | 4 | 4 |
| ARA-007 Section 11 | Oversight | 12 | 8 | 8 |
| ARA-008 Section 13 | Working context | 7 | 5 | 5 |
| ARA-009 Section 14 | Verifiable work | 13 | 11 | 11 |
| ARA-010 Section 14 | Tool | 12 | 10 | 12 |
| ARA-011 Section 12 | Records | 11 | 10 | 12 |
| ARA-012 Section 12 | Trust | 13 | 12 | 12 |
| **All** | | **99** | **68** | **72** |

The counts are from a script of this session on the manuals and agree with the headings of `SYMPTOMS.md` ("6 rules", "4 rules" and so on). Three of the 68 are not a bare "is not permitted": ARA-006 rule 1 ("after the next release"), ARA-007 rule 7 ("without an exception"), ARA-012 rule 7 ("above BY APPROVAL"). ARA-008 rule 1 says "not permitted as a limit".

The words "not permitted" also occur in the manuals outside the rules below the registers: once more in each of ARA-008, ARA-009, ARA-010, ARA-011 and ARA-012 (a count of lines; the first line of each of those register sections says "the rows that are not permitted are synthesis"). Those lines were not classed.

## 5. Does the library say that a register is kept as a file?

No such rule was found. What was found:

- Each register section starts with where to keep it. ARA-001 Section 7: "Keep one register for each scope. Keep it with the rules it lists." ARA-002 Section 13: "Keep it in the store that holds their records." ARA-003, 004, 005, 007 and 009: "Keep it with the ARA-002 coordination register" (009 adds the oversight register). ARA-006 and 008: "Keep it with the ARA-001 rule register" (008 adds the improvement register). ARA-010: "Keep one register for each corpus package", with the rule, improvement and working context registers. ARA-011 and ARA-012: "in the store that holds the goal records".
- The unified view, Section 2, says the same in two sentences: the rule, improvement, working context and tool registers "with the corpus package"; the other eight "in the store that holds the goal records".
- The glossary: a register is "A table that records the decisions of one manual, one row for each thing decided." A store has a store location: "CONTEXT, SCRIPT, FILE or SERVICE". Only FILE is "The workspace, under version control" (ARA-002, the table of store locations). The example row G-01 has the store CONTEXT. So for eight registers the library permits a place that is not a file, and at Span 1 it is the working context.
- The four registers kept with the corpus package are the nearest to a file: the glossary calls the corpus "versioned" and the package "the versioned unit". One audit check of ARA-001 Section 8 reads as if rule and register are files in one change: "CHANGE: A rule file changes and the register or the tests do not." No sentence says that a package is files in a workspace.
- The library itself says a command reads the registers. ARA-001 Section 4: "SCHEDULE: Audit the rule register. Report rules that have no enforcer." The "rule placement" tables of ARA-007, 008, 009, 010, 011 and 012 each have a row at Layer 3 CHECK with the enforcer "A command on the register" or "A command that reads the register". Those rows name which parts of a row the command reads (table below). They state a form for no register, and none of those commands exists in this repository.
- The kernel leaves open "which of the other registers one person with one session keeps (Appendix K, A6)".

What the manuals say their own command on the register covers:

| Manual | The rule that the manual places at Layer 3 CHECK, with a command on the register |
|---|---|
| ARA-007 | "Each row of the oversight register has an accountable person, a range, a capacity and a life." |
| ARA-008 | "Each row of the working context register has its limits, a place for the carry-over where CONDENSE or a restart is permitted, and a life." |
| ARA-009 | "Each row of the verifiable work register has its answers, its run spread and END for a tight loop, its SHOWN BY for a reliability target, and a life." Also "A recovery class REVERT or COMPENSATE has a tested return": "A command on a test copy. A command on the register." |
| ARA-010 | "Each row of the tool register has its answers, its stated class, its two hashes, its cases and a life." |
| ARA-011 | "The lines are not shorter than the content, and a session record covers two intervals of the sample." |
| ARA-012 | "A row with FRACTION or FULL has an item for each of the ten conditions." |

These agree with the ROW class above for the oversight, working context, verifiable work and tool registers. Two differ from this file's classes: ARA-011 rule 8 (here HOST OR PERSON, because the intervals are schedule facts) and ARA-012 rule 1 (here ROW + FILES, because the register prints no cell for the items). The difference is in what the row is taken to hold, and the library does not settle it.

## 6. Seen on the way (not a full pass)

These were seen while the example rows were read against the rules. No pass over each example row against each rule was done.

- No example row of the trust register (A-01 to A-05) holds an O- ID, and rule 12 does not permit a row with no ID of a row of the oversight register. A-01 and A-02 say "Its own row of the oversight register"; A-03, A-04 and A-05 name no oversight row.
- No example row of the trust register holds an entry named WHEN USED, and rule 5 does not permit a row with a loss allowance and no WHEN USED. A-01, A-03 and A-05 have a loss allowance.
- The example row S-04 of the solution register has "No steward" in its Verdict cell, a filled Steward cell ("Owners of G-03 and G-04"), the state AVAILABLE and two consumers. Rule 2 does not permit AVAILABLE with two or more consumers and no steward. A command that reads the Steward cell passes the row; a reader of the Verdict cell does not.
- Each of the three is a candidate for the recurring fault "a worked example that breaks the manual's own rule" in `HANDOFF.md`. Each was read from one section only. The manual may explain it in a section not read here.

## 7. Looked for and not found

- A rule that a register is a file, or is in the workspace, or is under version control.
- A schema, a list of fields or a fixed form for any register. (`HANDOFF.md` lists "Trust-register schema and validator" as open.)
- A cell in a printed register for: the finish check (party); the look record (solution); the effect and the calibration record apart from the handoff check (evidence); the highest grade (evidence); the writer of a change and the two releases (improvement); the answers of the referral test, the party that set the latitude, the ceiling and the exception (oversight); the reason for a span and the mark of a queue (coordination); the party that raised a grant and the ten items (trust).
- A number for "near 100%" in ARA-007 rule 9.
- Any command in the repository that reads a register. `tools/` was not opened beyond `tools/mkidx.py` (first 80 lines).

## 8. Not read, not verified

- The sections that the rules cite were not read as sections (Section 2 above). ARA-012 Section 10 (the ten conditions) was read only as the kernel repeats it.
- Appendix K of the kernel, the transcripts, the sources pages, the drafts under `research/drafts/` and the other findings files of this map were not opened.
- The markup-stripping script was checked by reading its output, not by a second tool.
- Each class is one session's judgment on the words of a rule. Where a rule has two sentences of different classes, the row has the class of the harder one and the last column names the easier part. A different reader could split those rules and get different counts.
- No register was written as a file and no command was tried on one, so "a command decides" is a statement about the form of the rule, not a result.

## 9. New questions

- Should the first audit read "row alone" rules against the printed prose form of a register, or wait for a fixed form (a schema for each register)? A fixed form is a change to the library and would need a D number (`HANDOFF.md` gives D-91 as the next free).
- For the rules whose register prints no cell (Section 7), does the cell get added to the register, or is the fact read from a different record? Each is a library change.
- Is a rule that asks for a pointer decided when the pointer is present, or only when it opens? This file took the second.
- Are the three example rows of Section 6 faults of the manuals, or is each explained in a section not read here?
- Do the two places where a manual's own "command that reads the register" covers more than the row holds (ARA-011 rule 8, ARA-012 rule 1) need a cell, or a different enforcer?

## 10. `HANDOFF.md`

Nothing it states was shown wrong by these findings. One figure needs care by readers of the map, not of `HANDOFF.md`: the "99 'is not permitted' rules" of the earlier research are 99 rules of which 68 say "not permitted".
