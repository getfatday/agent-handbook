# What the twelve manuals say about when a question goes to a person and when the party that directs answers it from the corpus

Research for the ticket "What do the twelve manuals say about when a question goes to a person and when the party that directs answers it from the corpus, and where are they silent?" (issue 85, map issue 20). Written 2026-11-29 by one worker session.

**Status of this file.** Reading only. Nothing was run on a real system; the library itself says of itself that nothing in it has been tested on one. Every "answered", "in part" and "not answered" below is the judgment of one session that read the quoted text; no second party examined a row. This file reports what the manuals say. It decides nothing and proposes no rule. Nothing under `library/` was changed and no D or N number was taken. The file is on a throwaway branch and is not part of the library.

**Commit read.** `origin/main` at `f0fd4a02cd4252c83d8e6b4e884ad32f5e922224` (`f0fd4a0`), read from this session's own worktree.

## Answer in brief

- **For the pattern as a whole: in part.** The manuals hold most of the pieces, but they hold them for a different case from the one the owner described.
- **What is in the corpus.** A full path for a question from a session with no person in it (ARA-003 Section 4): the worker stops, "The owner answers, or asks the principal", the answer goes into the record. A test for what needs a person (ARA-007 Section 2). A fixed form for what reaches a person (ARA-007 Section 3, the packet). Counts that show a referral which holds nothing (ARA-007 Section 3). A record that keeps the answer (ARA-002 Section 5; ARA-009 Section 7). Layers for a rule (ARA-001 Sections 2, 5 and 6), with a worked example whose rule is about questions.
- **Where the manuals are silent.** (a) No manual says what the owner reads before it passes a question up, or by what test the owner tells "I answer" from "the principal answers" for a question, as distinct from an action. (b) The interactive question function is removed only when the counterpart is AGENT or NONE; for a session whose counterpart is the principal, which is the owner's case, no mechanism limits questions. (c) No manual says what a recommendation attached to a question does to the person's answer, or when a question with a recommendation should not be asked. (d) No manual carries an answer of the principal across goals so that a later goal does not ask it again, short of a second occurrence that becomes a candidate. (e) The manuals place the judgment "does this need a person" at Layer 5 with Layer 4, and name no stronger enforcer for it.
- **One difference between two manuals was found** on what a question to a person carries (ARA-003 Section 4 against ARA-007 Section 3), and three lesser ones. Section 4 below.

## 1. How the sources were read

All sources are files of this repository at the commit above. Each `manual.html` was turned into plain text by a small script of this session (it removes markup, puts each heading, paragraph, list item and table row on a line, and joins table cells with " | "). Figures arrive as flattened text. Every quotation in this file was then compared by a second script with that plain text; all matched (Section 7 says what that does and does not show). Inside a quotation, the manual's double quotation marks are written as single ones.

| Source | How read |
|---|---|
| `library/front/KERNEL.md` (issue 5) | In full. Used to find sections; no quotation is taken from it. |
| `library/front/GLOSSARY.md` | One entry only (Question path), to find sections. |
| `library/front/log.html` | Searched for five words (packet, recommends, question path, NEEDS INPUT); the rows found were read. Used to check whether a difference was already resolved. |
| ARA-001 `s1/manual.html` (issue 5) | In full. |
| ARA-003 `s3/manual.html` (issue 4) | In full. |
| ARA-002 `s2/manual.html` (issue 9) | Sections 1 to 14 in full, with each line cut at 1,400 characters (no line that is quoted was cut). Sections 15 and 16 not read. |
| ARA-007 `s7/manual.html` (issue 4) | Sections 1 to 11 in full, with each line cut at 1,500 to 1,800 characters; Section 12 as far as the row OPEN ON SILENCE; Sections 13 and 16 in full; Sections 14 and 15 in full with lines cut at 400 to 500 characters. |
| ARA-004 `s4/manual.html` | In part: Section 2; Section 4, rules 1 to 6; Section 8. The rest by word search only. |
| ARA-005 `s5/manual.html` | In part: Section 2; Section 5; Section 7; Section 8, rules 2 to 6. The rest by word search only. |
| ARA-006 `s6/manual.html` | In part: Sections 2 and 3; Section 4 from the placement test; Section 5 as far as the classes of a candidate; Sections 11 and 14. The rest by word search only. |
| ARA-008 `s8/manual.html` | In part: Section 3; Section 6 from the carry-over; Section 7; Section 10 from the counterpart table. One row of Section 2 and one row of Section 14, found by search. |
| ARA-009 `s9/manual.html` | In part: Section 11 from the counterpart table. Single rules of Sections 4 and 7, found by search. |
| ARA-010 `s10/manual.html` | In part: Section 10 (table and rules 1 and 2, the second cut at 500 characters); Section 11 from the counterpart table. Single lines of Sections 5, 15 and 17, found by search. |
| ARA-011 `s11/manual.html` | In part: Section 9 (span rows cut at 700 characters). One rule of Section 2, found by search. |
| ARA-012 `s12/manual.html` | In part: Section 5 (principle, grounds 8 to 10, rule 1 cut at 600 characters, "The place of the person"); Section 9 from the counterpart table. Single rules of Sections 2 and 7, found by search. |

**Words searched for** in the plain text of each of ARA-004 to ARA-012 (case ignored): "question", "NEEDS INPUT", "referral", "ask", "asks", "asked", "recommend", "interactive", "cannot ask", "not asked", "waits for a person". Across all twelve also: "owner answers", "in its authority", "inside its own setting", "inside its own grant", "before it asks", "before asking", "reads first", "already decided", "already answered", "same question", "ask again", "does not make a second", "cheap to ask", "must ask", "does not ask", "do not ask". A section found only by search is read at the lines found and their neighbours, not in full.

Not read at all: each Appendix A, each `sources.html`, the transcripts, the research reports, `read.html`, `unified.html`, the symptom index. The ticket gives the first four no authority; the last three were not needed to find sections.

## 2. The table: one row for each manual section read

Parts of the question, as the ticket numbers them: **1** person or the party that directs; **2** what a session reads or checks before it asks; **3** what a question to a person carries; **4** a question with a recommendation attached; **5** a question asked because the host offers a way to ask, and when the question function is removed; **6** what happens to the answer; **7** which layer holds such a rule in every session.

### ARA-001, Agent Rule Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 1 Purpose and application | none | Does not answer. |
| 2 Enforcement layers | 7 | "Start at Layer 1." "Go down one layer only if the current layer cannot hold the rule." "Do not add emphasis to an instruction that the agent ignores. Move the rule up a layer." Layer 5 INSTRUCTION is used for "Judgment calls and facts the agent cannot find." Layer 6 HUMAN REVIEW is used for "Decisions that are not reversible." |
| 2 Enforcement layers | 1, 5 | "Layer 6 has a capacity. A person who gets more approvals than a person can examine approves with no examination. The enforcer then holds no rule." |
| 3 Scopes | 7 | "Keep one definition of each rule. Put it in a versioned package." "If a host cannot install packages, put a pinned copy in the project. Update the copy with an automated change." "Record for each scope what loads from outside the package. That text is outside the proof (ARA-006 Section 12). A rule that must hold on each host goes into the package." |
| 4 Triggers | 7 | "Put text that must survive a long session in the MAP, or load it again ON EVENT." Figure caption: "Enforcers attach to events, not to the agent's memory." |
| 5 Procedure: place a rule | 7 | "Do this procedure at build time. A session proposes a rule as a candidate. It does not change the rules that it runs under (ARA-006 Section 3)." "Look for an existing, tested enforcer before you design a new one. Use the look (ARA-004 Section 10)." "Make the enforcer fail on a real past fault." |
| 6 Worked example: a rule that depends on the host and the session | 1, 5, 7 | The rule of the example: "If no person is at the other end of the session, do the work. Do not give the work to a person." Its layer: "Three parts. 'Who can do the step': 5 INSTRUCTION, with 4 JUDGE. 'No question to an absent party': 2 GATE. 'The finish is not a question': 3 CHECK." Reason: "Layers 1 to 3 cannot decide who can do a step. They can hold the two other parts." "If the counterpart is AGENT or NONE, remove the interactive question function from the session." "At STOP, a check examines the final message. If it ends with a question and the state is not NEEDS INPUT, the check rejects the finish." "Give the reason in the instruction. An agent applies a rule better when it knows the reason." |
| 7 Rule register | 5, 7 | Row R-06: "Do not ask a question when no person is at the other end." Enforcer: "The question function is removed". Row R-07: "The finish is not a question." Rules: "A row with no enforcer is permitted only for a judgment call. Mark it." "If a rule with no enforcer is broken a second time, move it up a layer." |
| 8 Validate and retain | 7 | "Test behavior with the rule and without the rule. Keep the rule only if the paired difference is larger than the spread across trials." |
| 9 Fault isolation | 1, 7 | Row WRONG PARTY: "The agent gives a person work that it can do. The counterpart and the host facts are not declared." Action: "Declare the facts. Add the PLAN judge, the question gate and the finish check (ARA-003 Section 4)." |
| 10 Apply to another system | 7 | "Find these seven parts in the system. If a part is missing, the layers above it are not available there." Part MAP: "Where is the text that loads in every session? What scopes does it have?" Part PACKAGE: "Can one versioned package carry rules, procedures and checks to each scope? What loads from outside it?" |

### ARA-002, Agent Coordination Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 1 Purpose; 2 Coordination spans; 4 Goal and queue; 14 Fault isolation | none | Does not answer. |
| 3 The loop and the roles | 1 | PRINCIPAL holds "Authority. Sets the goal, approves the plan, accepts the result." OWNER holds "The whole goal and the plan. Changes the plan when facts change." |
| 5 Records | 2, 6 | "The record must outlive the longest gap in the work. A new worker must be able to continue from the record only." Part CONTENTS: "A small page. Each session reads it first. It points to the detail." Part DECISIONS: "What is decided, with the reason." Part OPEN: "What is not decided." |
| 6 Units | 1 | "Close each LOOK unit before the DECISION unit that it informs. Close DECISION units before you cut BUILD units." MODE: "ATTENDED: the principal must be present. UNATTENDED: the worker can finish alone." |
| 7 Messages | 2, 3, 6 | The brief carries "The decisions of the goal that the unit must agree with, by pointer". State NEEDS INPUT: "The worker cannot continue without an answer. It has a KIND: ANSWER, APPROVAL or ACCESS." "Do not let agents hold an open conversation. Each message requests one result or returns one result. A worker with a question uses the question path (ARA-003 Section 4)." "Give each message a key. The receiver discards a second message with the same key." |
| 8 Channels | 7 | Interface kind CONVENTION connects "Each runtime to shared instruction files and procedures." Stability: "Portable. Build on it." |
| 9 Authority and trust | 1 | APPROVAL: "Only the principal approves. A message from an agent cannot approve an action, change configuration or give consent." |
| 10 Limits and recovery | 5, 7 | REFERRAL: "The maximum number of open referrals for each person, set from the capacity of the person. The owner awards inside it (ARA-007 Section 3)." "Put each limit in the runtime. A limit in the brief only is an instruction." |
| 11 Procedure: coordinate a goal | 2 | "Close the open decisions (Section 6)." No step says what is read before a question. |
| 12 Worked example: work that crosses a boundary | 1, 6 | "For NEEDS INPUT, the owner asks the principal. The answer goes into the record with the PRINCIPAL label." |
| 13 Coordination register | 1 | Row G-03, a goal "Decide the design of a new subsystem.": its owner is "The principal" and its checker is "The principal accepts each decision." |

### ARA-003, Agent Standing Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 1 Purpose; 3 Award and enforcement; 5 Reach; 12 Already in ARA-001 and ARA-002 | none | Does not answer. (Section 5 is a test for sending work to a different party, not for a question.) |
| 2 Standing | 6 | "If the surface is not the owner, the surface relays. It sends the words of the principal to the owner with the PRINCIPAL label. It does not start work." |
| 4 Counterpart, the table and FIG 3 | 1 | "A session assumes that a person is at the other end unless its configuration says something different. Declare the counterpart. Do not let the session guess." Where a question goes. PRINCIPAL: "To the person, in the session." AGENT: "Up to the owner, as a NEEDS INPUT report." NONE: "Into the record. The session then stops." FIG 3: "1 The worker sets NEEDS INPUT and stops." "2 The owner answers, or asks the principal." "The worker does not ask the principal directly." |
| 4 Counterpart, Questions | 1, 2 | "For a doubt that is inside the unit and that can be reversed, the worker makes an assumption, records it in the report, and continues. The assumption has the basis GUESS in the EVIDENCE field." "For a doubt that is outside the unit or that cannot be reversed, the worker sets NEEDS INPUT and stops." |
| 4 Counterpart, Questions | 3, 4 | "A question from a worker is a report with the state NEEDS INPUT. Give it fixed fields: the question, the options, the default that the worker recommends, and the work that is blocked." "A NEEDS INPUT report that will go to a person carries the packet (ARA-007 Section 3). The owner sends the pointers on. It does not write the packet again in its own words." |
| 4 Counterpart, Questions | 5 | "When the counterpart is AGENT or NONE, remove the interactive question function from the session. Do not rely on an instruction." "At STOP, examine the final message. If it ends with a question or an offer and the state is not NEEDS INPUT, reject the finish. Return this instruction: decide, or set NEEDS INPUT. This is a form check." |
| 4 Counterpart, FIG 3 and Approvals | 6, 1 | "3 The answer goes into the record. If the principal" / "gave it, it has the PRINCIPAL label." "The owner decides in its authority, or asks the principal." "An answer from the owner is an answer from an agent. It can supply information. It cannot give the consent of the principal (ARA-002 Section 9)." |
| 6 View | 1 | Presence WAITING: "The session waits for an answer or an approval." Owner action: "Read the NEEDS INPUT report. Answer it." |
| 7 Procedure: set the parties of a goal | 5 | "Remove the interactive question function from each session that has no person. Add the finish check." |
| 8 Worked example | 1, 4, 6 | "The session finds a doubt that cannot be reversed. It sets NEEDS INPUT with the question, two options and a default." "The assistant asks the principal. The answer goes into the record with the PRINCIPAL label. The dispatcher continues the session." |
| 9 Party register | 5 | "A row with the counterpart AGENT or NONE and no finish check is not permitted." |
| 10 Fault isolation | 5 | Row QUESTION TO NO ONE: "A worker ends its turn with a question. No party answers. The counterpart is not declared." Action: "Declare the counterpart. Remove the question function. Add the finish check." |
| 11 Apply to another system | 7 | "If a part is missing, the rung or the check that needs it is not available there." COUNTERPART FACT: "Can the configuration tell a session that no person is present?" QUESTION GATE: "Can the runtime remove or intercept the interactive question function?" FINISH CHECK: "Can a command examine the final message and reject it?" |
| 13 Resolved differences | 5, 7 | D-02: "The rule has three parts. 'Who can do the step' is at Layers 5 and 4. 'No question to an absent party' is at Layer 2. 'The finish is not a question' is at Layer 3." |
| 14 Relation to ARA-001 layers | 7 | "No question to an absent party." is at "2 GATE", enforcer "The question function is removed." "The finish is not a question." is at "3 CHECK", enforcer "A command at STOP." |

### ARA-004, Agent Solution Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 2 The solution test | 2 | Does not answer for a question. The test is for a solution: "Apply this test to the outcome of a goal and to each DECISION unit." It is the nearest form in the library to "look before you ask", and it is not written for a question. One rule of form: "Do not let the party that will build the solution be the only party that applies the test." |
| 4 Cards and the catalog, rules 3 and 5 | 6 | "When a decision in a goal record makes or selects a solution, write the card and point it to the decision. Decisions that do not make a solution stay in the goal record." "Permit each party to question a card. The question is a comment that is marked as advice. An agent can obey an old decision too strictly." |
| 8 Convergence | 1, 4, 6 | "The reviewer proposes. The principal decides." "The reviewer sends one proposal with fixed fields: the two cards, the evidence of overlap, the verdict that it recommends, and the cost of each verdict." "Have a second party examine each overlap before the proposal is sent." "Send the proposal to the principal. If one goal contains the two goals, send it to the owner of that goal." "Record each verdict, SEPARATE included. The reviewer does not propose the same overlap again unless a card changes." |

### ARA-005, Agent Evidence Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 2 The claim test | 3 | "Put a basis on each claim, with or without an item: MEASURED, INFERRED or GUESS." "Permit the answer 'not known'. A party that has no permitted way to say it will make a claim." |
| 5 Floors | 1 | Step NOT REVERSIBLE: "A, and the principal approves (ARA-002 Section 9, RISK)." Nothing on a question. |
| 7 Stores and life | 6 | Class MEMORY is read as "A claim with grade D or E. Not a source." "Do not cite memory. A claim from memory gets a new item, or it keeps grade D or E." "When a new statement has the same subject as an old one, decide at the write: KEEP, REPLACE, or NOT KNOWN." |
| 8 Handoff checks, rule 5 | 1 | "Give the worker a permitted exit: NEEDS INPUT, FAILED, REJECTED, or the support NOT JUDGED. A worker with no exit gives a false item." |

### ARA-006, Agent Improvement Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 2 The change test | 6, 7 | "A correction in a session corrects that session. It does not correct the next one. Not each correction is worth a change to the corpus." Test REPEAT: "Is this the second occurrence of the same fault? (ARA-001 Section 8, step 2.)" "If each answer is no, correct the work in the session. Write nothing." |
| 3 Two loops | 6, 7 | "Keep the two loops apart. A session does not change the rules that it runs under." "If the principal is present, the principal can approve a change to text in the session. The change is then in use with no proof. Give it a case before the next release." |
| 4 Parts of the corpus and placement of data (placement test) | 6, 7 | Row IN WORK, put in "The task store": "Is it the state of a goal, a unit or a decision that is not closed?" Row ONE PARTY, put in "Memory": "Is it a habit or a preference of one party?" "Do not put a rule that must hold in memory. Memory is context. No mechanism fails when the agent does not follow it." "Memory can be local to one host, and a session with no person frequently does not write it. Do not put a thing in memory that a different host or an unattended session must know." |
| 5 Signals and candidates | 1, 6 | Signal CORRECTION: "The principal or the owner tells the session that a result is wrong." Signal STATE: "A unit ends FAILED, REJECTED or NEEDS INPUT, or a limit stops it." Class AMBIGUOUS: "The request or the brief permitted two readings." Its usual part: "The brief template. A question to the principal. No corpus change in most cases." |
| 11 Consolidation | 5, 6 | "A job with no person has the counterpart NONE (ARA-003 Section 4). It cannot ask. It writes its questions into the output." "A note that says what must be done is a rule. Move it to a candidate with the class METHOD or NO CONTROL. It does not stay in memory." |
| 14 Worked example: a correction that is given twice | 7 | "A principal tells a session to look for an existing method before it designs one. The session agrees and continues. Two days later, on a different host, a session with no person designs a new method for a different goal. The MAP of each host has a line that says 'use an existing solution first'." Result: "The control holds the rule. The line cost attention and did nothing." Caution: "With one loop only, session 1 writes 'always look first' into memory on its host. The note does not reach the second host. If it did, it is the same text that already failed." |

### ARA-007, Agent Oversight Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 1 Purpose and application | 1 | "The attention of a person is the smallest resource in the system. Size the work to it. A person who is asked to approve more than a person can examine approves with no examination." |
| 2 The referral test | 1, 5 | "Each referral uses attention that a person does not get back. A referral that needs no person teaches the person to say yes." "Do not send each action to a person. Apply this test to each kind of action in a work class, when the latitude is set (Section 4)." Test CHOICE OF THE PRINCIPAL: "Does the decision depend on a preference that only the principal has?" Test SET BY THE PRINCIPAL: "Did the principal say that this kind of action needs an approval?" "If each answer is no, do not make a referral. Record the action. Examine a sample later (Section 3)." "Apply the test when you set the latitude, not at each action. A test that an agent applies at each action is an instruction (ARA-001 Section 2)." "Do not let the party that will do the action be the only party that applies the test." |
| 3 Capacity and referrals, kinds and capacity | 1, 3, 5 | Kind ANSWER: "Answers a question of a worker." "Each kind takes from the same capacity. Count the six together for each person." "A referral has one person as its addressee. A referral to a group has no reader." "Give each referral a priority. Most referrals must be low." "A referral that can wait does not interrupt. Put it in a list that the person reads at a time that the person selects." "A capacity that is only in the brief is an instruction." |
| 3 Capacity and referrals, the packet | 3 | QUESTION: "The one decision that the person must make, and the options." CONSEQUENCE: "What the action changes. If it can be reversed. Who is affected." INTENT: "What was asked. What was done. What was not done." CLAIMS: "Each claim that the decision depends on, with its basis, its grade and its pointers (ARA-005 Sections 2 to 4)." NOT KNOWN: "What the agent does not know. Each premise that it did not examine." IF NO ANSWER: "What occurs if the person does not answer in the time limit." Rules: "Keep the packet short. Put detail behind pointers (ARA-002 Section 7, rule 2)." "Make the packet from the items, not from the words of the worker about the items (ARA-005 Section 6, rule 1)." "One unit has one purpose. Two changes with different purposes in one packet hide each other." "A NEEDS INPUT report that will go to a person carries the packet. The eight parts above are the one list of its parts (ARA-003 Section 4, questions, rule 7)." |
| 3 Capacity and referrals, counts | 4, 5 | PASS RATE: "The part of the referrals that the person approved with no change." Its warning: "Near 100%." "A referral class with a PASS RATE near 100% and a short TIME is not an enforcer. It holds no rule. Change it." "When a referral class is above its capacity, select one of three actions and record which: DECREASE THE FLOW of units; NARROW the operating range so that fewer actions need a person; or REPLACE the referral with bounds and a sample. Do not keep the referral as a ceremony." "The store or the runtime calculates the counts from the records of the referrals. A count that a person or an agent gives is a claim (ARA-005 Section 2)." |
| 4 Latitude | 1 | Latitude 3 GUIDED uses the referrals "ANSWER. ACCEPTANCE." "Bounds first. A gate, a limit, the reach and the standing hold each time. An approval holds only while the person has capacity. Use an approval for what a bound cannot hold." Operating range: "A unit with no latitude setting has latitude 1 when the counterpart is PRINCIPAL." The owner can "Apply the setting." and cannot "Increase the setting." An agent can "Lower its own latitude. Stop. Set NEEDS INPUT. Propose a higher setting as a candidate (ARA-006 Section 5)." |
| 5 Understanding | 4 | "A person who only approves loses the ability to examine." Nothing on a question with a recommendation as such. |
| 6 Challenge | 3, 4 | On an agent that receives a stance, not on a person who receives a recommendation: "An agent moves toward what a party wants to hear." "Where the matter permits it, get the answer of the agent before the agent sees the stance of the person." "A stance of the principal is data for the question 'what does the principal want'. It is not evidence for the question 'what is true'. Keep the two apart in the brief." Objections: "Make it cheap to ask and to object. In one study of systems with many agents, an agent that continued on an assumption when it must ask was one fault in nine." "An owner sends each objection of a worker to the party that made the premise. The owner does not remove it and does not make it weaker." |
| 7 The accountable person | none | Does not answer. |
| 8 The same pattern at each span | 1, 5, 6 | Span 1, the fault: "The principal approves each action as it passes and reads none." Span 2: "The owner answers what its latitude permits. Only the rest goes to the principal, with the packet." "At each span, the party that asks for an approval is not the party that counts the approvals." Counterpart AGENT: "Through the question path to the owner. The owner sends on what needs a person." Counterpart NONE: "None during the work. A question goes into the record and the session stops." |
| 9 Procedure: set the oversight of a goal | 2, 6 | "Read the ceiling for each work class from the corpus. If no ceiling exists, the principal sets the latitude and a candidate for the ceiling is made (ARA-006 Section 5)." "Apply the referral test to each kind of action (Section 2). List the referral classes that remain." |
| 10 Worked example: approvals that hold nothing | 4, 5 | "On one day there are 140 approval requests. The principal approves 137 of them, most in less than ten seconds." "In the first setup, a person was in the path of each action and no rule was held. The count of approvals showed it before the fault: 98% approved, in seconds. No party read the count." |
| 11 Oversight register | 5 | "A row with a referral class and no capacity is not permitted." "A row with a referral class whose PASS RATE was near 100% in the last period is a known risk. Mark it. Change it before the next period ends." |
| 12 Fault isolation (to the row OPEN ON SILENCE) | 4, 5 | Row STAMP: "Nearly each referral is approved, in seconds. The referral class asks for more than a person can examine, or it includes actions that need no person." Action: "Apply the referral test. Move reversible actions inside the range to bounds. Set a capacity." Row FALSE PREMISE: "An agent builds on a statement of the principal that is wrong. The statement was given as a fact. To ask had a cost." |
| 13 Apply to another system | 7 | "Find these twenty-one parts in the system. If a part is missing, the rule that needs it is an instruction there." PACKET FIELDS: "Can a request to a person have the fixed parts of the packet (Section 3)?" COUNTS: "Can the store or the runtime calculate the pass rate and the time for each referral class, with no report from a person or an agent?" |
| 14 Already in ARA-001 to ARA-006; 15 Resolved differences | 3 | Row "Question path and approvals": ARA-003 Section 4 says "A question has fixed fields. An approval request goes to the owner. The answer of an owner is not the consent of the principal." ARA-007 adds "The packet for what reaches a person. See D-59." D-59: "The brief has the field LATITUDE. The report has the field OBJECTIONS. A NEEDS INPUT report that goes to a person carries the packet." |
| 16 Relation to ARA-001 layers | 7 | "The referral test is applied to each kind of action." is at "5 INSTRUCTION, with 4 JUDGE", enforcer "The procedure of Section 9. A judge question at PLAN." "The packet and the objection have fixed fields." is at "1 STRUCTURE", enforcer "A schema for the NEEDS INPUT report and the report." "The counts of each referral class are inside their warning values." is at "3 CHECK", enforcer "A command at MILESTONE that reads the referral records." |

### ARA-008, Agent Context Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 2 The admission test (one row) | 3 | On what the person gives, not on what the agent asks: "A request that arrives in parts gives a worse result than the same request given whole." |
| 3 ADMIT: what loads at START | 3, 7 | "Give the whole request in the first turn." "Do not put a text that a model wrote into BASE with no effect test." "Do not add a text to BASE to correct one fault in one session. That is the change test (ARA-006 Section 2)." |
| 6 REDUCE (the carry-over) | 2, 6 | Part CHOSEN: "Each decision that the session made, with its reason." Part STOP WHEN: "The conditions at which the work stops: the done condition, each limit, and each matter that goes to the owner or to a person." Part UNSURE: "What the session does not know. Each assumption that it made." "A matter in UNSURE that the goal must decide goes to the OPEN part, through the owner." "A decision in CHOSEN that is a decision of the goal goes to the DECISIONS part of the goal record also. The owner writes it there (ARA-002 Section 5, rule 3)." |
| 7 RESTART | 2 | "The new session does a fixed start routine before it acts: read the contents page; read the unit record and the carry-over; start a check that shows the condition of the artifact; then take the one next action." It is a routine before an action, not before a question. |
| 10 The same pattern at each span (counterpart table) | 6 | Counterpart PRINCIPAL, what enters: "The request, corrections and answers. They can arrive in parts. Bring them together in the record." Counterpart AGENT: "One brief. Answers on the question path, with their label (ARA-003 Section 4)." |
| 14 Fault isolation (one row) | 6 | Row REPAIR IN PLACE: "The principal corrects the same wrong assumption many times in one session. The wrong text is still in the working context." |

### ARA-009, Agent Verifiable Work Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 4 ITERATE: the tight loop (one rule) | 1 | "When the SPEND limit or the TIME limit ends the loop, ARA-002 Section 10, rule 2 applies: the state is FAILED or NEEDS INPUT. The kept state stays in the record, and the owner decides what to do with it." |
| 7 RECOVER: an action that can be sent a second time (two rules) | 1, 6 | "A message to a person follows the same rule. The key of a NEEDS INPUT report comes from the unit and the question, not from the session. After a restart, the session loads the referral that exists. It does not make a second one." "Where the outside system cannot be asked and takes no key, an action at UNRESOLVED stops the unit. The state of the unit is NEEDS INPUT, and a person decides." |
| 11 The same pattern at each span (counterpart table and "When no person is in the loop") | 1 | "A person in the loop decides that a result is kept, sees that the measure left the outcome, approves an action, decides to stop, puts back a bad state, and is not easily moved by a claim. For each of the six, something that is not the worker must take the place of the person." "Only a work class that passed the round test runs in rounds. Work that did not pass waits for a person, with the state NEEDS INPUT." Counterpart AGENT, an action that is not reversible: "The request goes to the owner, and the owner asks the principal (ARA-003 Section 4)." |

### ARA-010, Agent Tool Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 5 DESCRIBE (one paragraph) | 7 | "Many practitioner lists, and the interface kind CONVENTION of ARA-002 Section 8, ask for a text of instructions in each workspace that each agent loads. One controlled study does not agree that such a text helps as it is usually written." |
| 10 ADAPT: a product that agents can use | 5 | A person has "A question on the screen before a change." An agent needs "An input that carries the answer. No question that waits for a person. The rehearsal form (Section 7)." "Make each piece of work that the product supports possible with no screen and with no question that waits for a person. A session whose counterpart is AGENT or NONE cannot answer such a question (ARA-003 Section 4)." |
| 11 The same pattern at each span (span rule, counterpart table) | 4, 5 | "At Spans 1 and 2, a person can see a call. The risk is that the person does not read it: in the report of one party that sells a model, people approved 93% of the questions that asked for an approval. ARA-007 Section 12, STAMP is this fault." |
| 15 Fault isolation (one row) | 5 | Row TOOL WAITS FOR A PERSON: "A session does not continue. A command or a tool asks a question on a screen, opens a pager or asks for a sign-in." |
| 17 Already in ARA-001 to ARA-009 (one row) | 5 | Row "The question function": "Remove the function that asks a person when the counterpart is AGENT or NONE." ARA-010 adds: "Nothing. The same for a command of a product that waits for a person. Section 10, rule 1." |

### ARA-011, Agent Records Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 2 The record test (one rule) | 6 | "A file that the runtime writes about its own settings is a record kind: its settings, and each permission rule that it stores when a person says 'do not ask again'." This is the one place found where a manual names an answer that stops a later question; it is about a permission rule, and the rule is about what the file can hold, not about asking. |
| 9 The same pattern at each span ("When no person is in the loop") | 1, 5 | "No person can agree to a thing during the work. So four things are denied, and not asked for: a new note about a described person, a new reader of a record kind, a new place in the copy list outside the trust domain, and a copy of content to telemetry." |

### ARA-012, Agent Trust and Risk Architecture

| Section | Part | Quotation, or "does not answer" |
|---|---|---|
| 2 The grant test (two rules) | 1 | "The referral test of ARA-007 Section 2 asks if an action needs a person. This test asks what must exist when it gets none." "If the answer for NO PERSON BEFORE is no, no grant is necessary. A person permits each action, and ARA-007 Section 3 holds the referral." |
| 5 GROUND: the order of grounds | 1, 5, 7 | "A model, a text and a person hold only when they decide correctly at that moment. Use them last." Ground 9 INSTRUCTION: "Text that tells the agent what to do, and the decision of the agent itself to stop and ask." It holds "A decision that nothing else can hold." and "Nothing each time. No mechanism fails when the agent does not follow it." Ground 10 APPROVAL holds "Intent, a preference, a new kind of action, an exception." and does not hold "Volume. Repetition. Detail in a short time." |
| 5 GROUND, "The place of the person" | 4, 5 | "An approval that held nothing: persons permitted 93% of what was sent to them." "A person decreased the risk: a product asked a present person before actions of named kinds, in 92% of 607 cases, and its maker estimates about nine in ten fewer faults of the model from it." "Count a person as a ground for an action class only when four conditions hold: the referrals are inside the capacity; the packet shows the amount and the residue; the person is independent of the party that made the action; and the person has the time to examine before the effect. Where one is absent, count nothing." "No source gives a way to tell the worth of an approval from its design." |
| 7 ALLOW (principle and one rule) | 1 | "Inside the loss allowance and the bounds, the session acts and does not ask." |
| 9 The same pattern at each span (counterpart table, "When no person is in the loop") | 1 | Counterpart AGENT, where an action BY APPROVAL waits: "With the owner, through the approval path. The owner decides inside its own grant, or asks the principal." "In doubt, the session stops and holds, where to hold is safe." |

All twelve manuals have at least one row with a quotation.

## 3. Each part of the question

**Part 1. When a question is one for a person, and when the party that directs answers it in its own authority: answered in part.**
Rows: ARA-003 Section 4 (table, FIG 3, Questions, Approvals); ARA-007 Sections 2, 4 and 8; ARA-002 Sections 3 and 9; ARA-012 Sections 2 and 5; ARA-009 Section 11.
- For a worker whose counterpart is an agent, the manuals give a two-way rule: a doubt "inside the unit and that can be reversed" is assumed and recorded; a doubt "outside the unit or that cannot be reversed" stops the work with NEEDS INPUT.
- For the owner, the manuals say that it answers or asks, and give the limit of its answer ("It can supply information. It cannot give the consent of the principal"; "The owner answers what its latitude permits. Only the rest goes to the principal, with the packet").
- For an action, the manuals give a test of five questions for what needs a person (ARA-007 Section 2), of which two name the principal: a preference "that only the principal has", and a kind of action the principal said needs an approval.
- Not found: a test, written for a question and not for an action, by which the owner tells which of the two it is. The referral test is applied "to each kind of action in a work class", and the kind of referral ANSWER has no test of its own. Not found either: any rule for the case where the party that directs has the principal as its own counterpart; there the only sentence is that a question goes "To the person, in the session."

**Part 2. What a session must do before it asks: answered in part.**
Rows: ARA-002 Sections 5, 7 and 11; ARA-008 Sections 6 and 7; ARA-007 Section 9; ARA-004 Section 2.
- The manuals say what a session reads first in general (the contents page "Each session reads it first"), that the brief carries "The decisions of the goal that the unit must agree with, by pointer", that a restart reads the unit record and the carry-over, and that the latitude ceiling is read "from the corpus" before the principal is asked to set one.
- Not found: any sentence that makes reading the record's DECISIONS part, the corpus or the earlier words of the principal a step before a question is put to a person. The words "before it asks", "before asking", "already decided" and "already answered" are in no manual. The look of ARA-004 is the nearest form (search first, then act), and its test applies "to the outcome of a goal and to each DECISION unit", not to a question.

**Part 3. What a question put to a person must carry: answered.**
Rows: ARA-007 Section 3 (the packet, kinds and capacity); ARA-003 Section 4 (Questions, rules 2 and 7); ARA-007 Section 14 and D-59; ARA-005 Section 2; ARA-007 Section 13 (PACKET FIELDS); ARA-007 Section 16.
- Eight fixed parts (QUESTION, CONSEQUENCE, INTENT, CLAIMS, NOT KNOWN, ORDER, IF NO ANSWER, OPERATE); one decision; one addressee; made from the items and not from the worker's words; short, with detail behind pointers; a priority; and a list for what can wait. The manual places the fixed fields at Layer 1.
- What the two manuals do not agree on inside this part is in Section 4, item 1.
- "More specific and better" is answered only as this form. No manual has a measure of whether a question was specific, and none says that a question names the manual section or record that already bears on it.

**Part 4. A question that arrives with a recommendation already attached: answered in part.**
Rows: ARA-003 Section 4 (Questions, rule 2) and Section 8; ARA-004 Section 8; ARA-007 Section 3 (counts), Sections 5, 10 and 12; ARA-010 Section 11; ARA-012 Section 5.
- The manuals ask for the recommendation: a worker's question carries "the default that the worker recommends", and a reviewer's proposal carries "the verdict that it recommends".
- They give a way to see, after the fact, that asking held nothing: the counts PASS RATE and TIME, and the instruction "Do not keep the referral as a ceremony."
- Not found: anything on what a recommendation does to the answer of the person who receives it. ARA-007 Section 6 studies the other direction only (the stance of a party moves the agent). Not found: any rule that a question whose recommendation the asking party already holds, and which the referral test would not send to a person, is not asked. Not found: counts for the referral kind ANSWER as distinct from APPROVAL; the counts are worded for approvals ("approved with no change").

**Part 5. A question asked because the host offers a way to ask; the interactive question function and when it is removed: answered in part.**
Rows: ARA-001 Sections 6 and 7 (R-06, R-07); ARA-003 Section 4 (Questions, rules 1 and 5), Sections 7, 9, 10, 11 and 14; ARA-010 Sections 10 and 17; ARA-006 Section 11; ARA-011 Section 9; ARA-007 Sections 2, 3 and 11; ARA-002 Section 10.
- Answered for a session with no person: the function is removed ("Do not rely on an instruction"), a gate holds it, and a check at STOP rejects a finish that "ends with a question or an offer" unless the state is NEEDS INPUT.
- For a session whose counterpart is the principal, the function stays, and what limits its use is: the referral test, applied when the latitude is set; the capacity and the REFERRAL limit; and the counts.
- Not found: the case the owner describes, a present person and a host that makes asking the easy path. No manual names the host's question function as a cause of questions that need no person. The finish check is written for the counterpart AGENT or NONE only. The nearest fault row, STAMP, has the cause "it includes actions that need no person" and is about approvals.

**Part 6. What happens to the answer once given: answered in part.**
Rows: ARA-003 Section 4 (FIG 3) and Section 8; ARA-002 Sections 5, 7 and 12; ARA-008 Sections 6 and 10; ARA-009 Section 7; ARA-004 Sections 4 and 8; ARA-006 Sections 2, 3, 4, 5 and 11; ARA-005 Section 7; ARA-011 Section 2.
- Inside one goal, answered: the answer "goes into the record" with the PRINCIPAL label; the goal record has a DECISIONS part "with the reason"; a decision of the goal in a carry-over goes to DECISIONS; after a restart "the session loads the referral that exists. It does not make a second one"; a reviewer "does not propose the same overlap again unless a card changes."
- Across goals and sessions, in part: a decision that makes a solution gets a card that other goals can find; a correction given a second time passes the change test and becomes a candidate for the corpus; a preference of one party goes to memory, which is "Not a source" and "can be local to one host".
- Not found: where an answer of the principal goes when it is a standing answer for all later work and is neither a solution nor a correction of a fault. Not found: any rule that an owner in a later goal reads the DECISIONS of earlier goals before it asks. The change test starts from a fault signal; a question that is asked twice is not one of the six kinds of signal (the nearest is STATE, a unit that ends NEEDS INPUT).

**Part 7. How a rule of this kind is held in every session, whatever the model or the tooling: answered in part.**
Rows: ARA-001 Sections 2, 3, 4, 5, 6, 7, 8 and 10; ARA-003 Sections 11, 13 and 14; ARA-007 Sections 13 and 16; ARA-006 Sections 4 and 14; ARA-002 Sections 8 and 10; ARA-008 Section 3; ARA-010 Section 5; ARA-012 Section 5.
- Answered as a method: write the rule as one sentence, find the fact that makes it true, start at Layer 1 and go down only for a recorded reason, keep one definition in a versioned package bound to each scope (a pinned copy in the project where a host cannot install packages), make the enforcer fail on a real past fault, and test the rule with and without.
- Answered for the parts that a mechanism can hold: no question to an absent party (Layer 2), the finish is not a question (Layer 3), the packet has fixed fields (Layer 1), the counts are inside their warnings (Layer 3).
- The judgment itself is placed low by the manuals' own words: "Layers 1 to 3 cannot decide who can do a step"; "The referral test is applied to each kind of action" is at "5 INSTRUCTION, with 4 JUDGE". A Layer 5 rule is one where, in the words of ARA-012 Section 5, "No mechanism fails when the agent does not follow it."
- Where no instruction file loads: the manuals say what follows ("If a part is missing, the layers above it are not available there"; "If a part is missing, the rule that needs it is an instruction there"; text from outside the package "is outside the proof") and give a worked example in which a line in the map of each host did not hold on the second host and a control took its place. Not found: an enforcer above Layer 5 for "this question needs no person" in a session whose counterpart is the principal, and any statement of what holds the rule on a host that loads neither the package nor an instruction file.

## 4. Places where two manuals do not agree on the pattern

1. **What a question that reaches a person carries: the worker's recommended default.**
   ARA-003 Section 4, Questions, rule 2: "A question from a worker is a report with the state NEEDS INPUT. Give it fixed fields: the question, the options, the default that the worker recommends, and the work that is blocked."
   ARA-007 Section 3, the packet, rule 9: "A NEEDS INPUT report that will go to a person carries the packet. The eight parts above are the one list of its parts (ARA-003 Section 4, questions, rule 7)." Its part QUESTION is "The one decision that the person must make, and the options."
   The packet has no part for a recommended default and none for the work that is blocked. D-59 ("A NEEDS INPUT report that goes to a person carries the packet.") does not say whether the four fields of ARA-003 stay beside the eight parts or are replaced by them. So the manuals do not settle whether the person sees a recommendation, which is the very thing the owner remarked on. Read from the two sections and the D-59 row only; the resolution log was searched, not read in full.

2. **Assume and continue, or ask.**
   ARA-003 Section 4, Questions, rule 3: "For a doubt that is inside the unit and that can be reversed, the worker makes an assumption, records it in the report, and continues."
   ARA-007 Section 6, Objections, rule 3: "Make it cheap to ask and to object. In one study of systems with many agents, an agent that continued on an assumption when it must ask was one fault in nine."
   ARA-007 Section 2: "A referral that needs no person teaches the person to say yes."
   These can be read together (the second says "when it must ask", and ARA-003 says when that is). They pull in opposite directions and no manual states how "cheap to ask" squares with a referral that "uses attention that a person does not get back". Listed as a tension, not a contradiction.

3. **Whether the owner answers a NEEDS INPUT itself.**
   ARA-003 Section 4, FIG 3: "2 The owner answers, or asks the principal."
   ARA-002 Section 12, step 7: "For NEEDS INPUT, the owner asks the principal. The answer goes into the record with the PRINCIPAL label."
   The second is a step of a worked example and may describe only the case where the owner cannot answer. As worded it leaves out the owner's own answer.

4. **An instruction text in each workspace, as the thing that carries a rule to each runtime.** The library states this one itself.
   ARA-002 Section 8, CONVENTION: "Each runtime to shared instruction files and procedures." Stability: "Portable. Build on it."
   ARA-010 Section 5: "One controlled study does not agree that such a text helps as it is usually written."

No other place was found. The search for differences covered only the sections in the table of Section 2.

## 5. What no manual answers

For the pattern as a whole: **in part.**

Each item is a question that the reading above found no manual to answer.

1. Before the owner passes a question to the principal, what must it read: the DECISIONS part of the goal record, the corpus, the earlier words of the principal?
2. By what test does the owner tell a question that it answers in its own authority from a question for the principal, when the matter is a question and not a kind of action?
3. Does the referral test of ARA-007 Section 2 apply to a referral of the kind ANSWER, and if so, when is it applied?
4. When the party that directs has the principal as its own counterpart, what limits its questions other than an instruction?
5. Does a question that goes to a person carry the worker's recommended default, or only the options (Section 4, item 1)?
6. What does a recommendation attached to a question do to the answer of the person, and is the answer then evidence of what the person decided?
7. When the asking party holds a recommendation and the referral test gives no yes, is the question asked at all, or is the decision made, recorded and put in a sample?
8. Which counts show that a referral class of the kind ANSWER holds nothing, as PASS RATE and TIME do for an approval?
9. Is a question that the host's question function made easy, and that no test sent to a person, a fault with a name, a symptom row and a signal kind?
10. Where does an answer of the principal go when it is a standing answer for later goals and is neither a solution (a card) nor a correction of a fault (a candidate)?
11. Does a question that is put to the principal a second time pass the change test, as a correction given a second time does?
12. What holds "check the corpus before you ask a person" above Layer 5, in a session whose counterpart is the principal?
13. What holds any rule on a host that loads neither the package nor an instruction file, beyond the statement that the rule is then an instruction, or not available?

A gap confirmed here is not fixed on this ticket or this map. It goes to the process of issue 39 once that is decided.

## 6. What `HANDOFF.md` states that this reading shows to be wrong

Nothing that bears on this question. One dated sentence was already out of date when read: "As of 2026-11-29 there are nine" research branches; `git branch -r` in this worktree listed thirteen before this one (issue 68's decision line on the map already says so).

## 7. Limits of this file

- One session, one reading. No second party examined a row or a class.
- The quotation check compares each quotation with this session's own plain-text form of the page, with spaces normalized and double quotation marks read as single ones. It shows that the words are in the page. It does not show that the words are in the section named in the row (the section was set by hand from the line numbers), and it does not show that a quotation supports the part it is listed under.
- Seven manuals (ARA-004, 005, 006, 008, 009, 010, 011) and ARA-012 were read in part, at sections found by the kernel and by word search. A sentence on this pattern that uses none of the searched words, in a section not read, would have been missed. "Not found" in Sections 3 and 5 means not found in what was read and searched, not that it is absent from the library.
- Not read: ARA-002 Sections 15 and 16; ARA-007 Section 12 after the row OPEN ON SILENCE; the appendices, sources pages, transcripts and research reports; `read.html`, `unified.html`, the symptom index; the resolution log except the rows found by search.
- The unified view and the glossary may state a rule on the question path that the manuals do not; the ticket gives the manual the authority, so they were not searched for one.
- Nothing here was run. Whether any quoted rule holds on a real system is not known; the library says the same of itself.
