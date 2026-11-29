# What the twelve manuals say about revising and trimming a plan once delivery changes it

Research for issue 82 of `getfatday/agent-handbook`. Reading only. It decides nothing, proposes no rule and changes nothing under `library/`. No D or N number is taken.

## How this was read

- **Commit read:** `origin/main` at `f0fd4a02cd4252c83d8e6b4e884ad32f5e922224` (short form `f0fd4a0`), read on 2026-11-29.
- **Source files:** the twelve `library/sessions/s1` to `s12` `manual.html` files, from a worktree of that commit. No outside source was read.
- **Form read:** not the rendered pages. A script of this session removed the markup from each `manual.html` and left the text. Figures were read as their text labels only. One figure (ARA-002 FIG 2) was also read in its SVG markup, to see where its arrow ends.
- **ARA-002:** the text of all sixteen sections was read.
- **The other eleven manuals:** read in part. The sections read are the rows of the table below. Each manual was also searched whole for the words listed under "Words searched".
- **Used to find sections only:** `library/front/KERNEL.md` (read whole), three entries of `library/front/GLOSSARY.md` (Plan, Owner, Milestone), and the rows of `library/front/log.html` that name a plan. No quotation in the table comes from them.
- **Quotations:** each quotation in the table was checked by a script of this session against the text of the manual that its row names, at `f0fd4a0`. The check is of the words, as one string with spaces made uniform. It does not check that the quotation supports the reading beside it.
- **Rule numbers** are given only where a manual itself cites the rule by number. Elsewhere the row names the section only.
- **The classes** (which part of the question a section bears on; answered, in part, not answered) are the judgment of one session. No second party checked them.
- **Not tested:** nothing here was run on a real system. The manuals themselves say that nothing in them is tested on a real system.

### Words searched in each of the twelve manuals

`plan`, `plans`, `plan again`, `change the plan`, `cancel`, `CANCELLED`, `stand-down`, `withdraw`, `supersede`, `outline`, `new facts`, `replan`, `revis`, `trim`, `prun`, `obsolete`, `no longer needed`, `not needed`, `abandon`, `milestone`. In ARA-010, ARA-011 and ARA-012 also: `unit record`, `goal record`, `FAILED`, `retire`, `removed`, `again`.

`trim`, `prun`, `revis`, `replan`, `obsolete`, `abandon` and `no longer needed` were found in no manual in a sense that bears on a plan.

## The parts of the question

- **P1** When a plan is looked at again: which events a manual names.
- **P2** Who may change the plan, and what the others do.
- **P3** Removing parts of a plan, and what is kept of what was removed.
- **P4** When a unit fails: what is done, who adds the new work, when the work stops.
- **P5** What record keeps the path visible after several changes.
- **P6** A plan made in full before the work, against a plan made as the work goes.

## One word used two ways

The glossary sense of plan, which ARA-002 Section 1 also gives, is: the units of a goal, their order and their acceptance conditions. Two other things carry the word in the manuals and are not that:

- The **closing plan** of ARA-012 is the written and tested actions after a wrong action. It is not the plan of a goal.
- ARA-006 and ARA-001 Section 8 are about a change to the **corpus** (rules, procedures, controls, cases). Their candidate, their proof and their end RETIRE A PART are not about a unit of a plan. The corpus parts table of ARA-006 Section 4 lists six parts, and a plan is not one of them. So the kernel's pointer to ARA-006 for removing a part does not lead to a rule about removing a unit.

## The table

One row for each manual section read. A quotation is in double quotation marks and is from the manual that the row names.

| Manual | Section | Part | What it says |
|---|---|---|---|
| ARA-001 | 4 Triggers | P1 | PLAN is one of the events that enforcers attach to: "Judge the plan against host facts." The section does not say that a change of the plan is an occurrence of that event. For revising: does not answer. |
| ARA-001 | 7 Rule register | P1 | Row R-05 has the enforcer "A command that reads the plan" at the triggers PLAN and MERGE. Whether it runs again when the plan changes: does not answer. |
| ARA-001 | 8 Validate and retain | P3 | "Delete rules that cannot break." and "Count what was retired in each period." The subject is a rule of the corpus. For a unit of a plan: does not answer. |
| ARA-002 | 1 Purpose and application, Terms | P2 | Plan: "The units, their order and their acceptance conditions." Owner: "The party that holds the whole goal and changes the plan. The goal record names it." |
| ARA-002 | 2 Coordination spans | P5 | The table has a column "The plan must outlive". At Span 3 the parties do not share "Working memory. A single view of the plan." |
| ARA-002 | 3 The loop and the roles | P1, P2 | FIG 2 has the label "New facts: plan again". In the markup its arrow leaves step 6 CHECK and ends at step 2 PLAN, whose text is "Owner drafts. Principal approves." Owner: "The whole goal and the plan. Changes the plan when facts change." Worker, under "Does not": "Know the full plan. Change the plan." Principal: "Authority. Sets the goal, approves the plan, accepts the result." Nesting: "The loop nests. A worker can be the owner of a smaller loop. Its workers report to it. Only it writes to the record of its parent." |
| ARA-002 | 4 Goal and queue | P2, P4 | Goal: "One party changes the plan." Queue only: "No party changes the plan." And: "An empty queue is a stop condition. It is not an outcome." |
| ARA-002 | 5 Records | P3, P5 | Parts of a record. CONTENTS: "A small page. Each session reads it first. It points to the detail." DECISIONS: "What is decided, with the reason." OPEN: "What is not decided." UNITS: "Each unit with its state, blockers, lease and acceptance condition." LOG: "What each session did. Add lines. Do not rewrite lines." Rules: "Give each record one writer. Other parties send reports to the writer." and "Use the record for intent. Use the artifact history for what was done." No part or line is named for a change of the plan. |
| ARA-002 | 6 Units | P1, P4, P6 | "Plan near work in detail. Plan far work as an outline. Change the plan locally when a report or a beat shows new facts" (ARA-004 cites this as Section 6, rule 4). "Close each LOOK unit before the DECISION unit that it informs. Close DECISION units before you cut BUILD units." "Examine the unit size again when the model changes." "A unit that reaches the FILL limit was cut too large. Reduction and restart inside a unit are the recovery. Examine the cut" "If the work fits one context, do not cut it." |
| ARA-002 | 7 Messages | P2, P3, P4 | What a worker sends up, in the REPORT: "Proposed state. What was done. Deviations from the brief. Concerns. Findings." States. CANCELLED: "The owner withdrew the unit." FAILED: "The worker stopped. The condition is not met." REJECTED: "The worker did not start. It gives the reason" NEEDS INPUT: "The worker cannot continue without an answer." EXPIRED: "The time limit passed." No field of the report is named for a proposed change of the plan. No state is given for a goal. |
| ARA-002 | 8 Channels | none | Does not answer. |
| ARA-002 | 9 Authority and trust | P2 | WRITERS: "Limit who can write to a store or a channel that an agent reads. A plan in a store can be changed by each party with write access." |
| ARA-002 | 10 Limits and recovery | P1, P4 | STALL: "A count of turns with no progress. Then plan again or stop." SPEND: "A budget for each goal." DEPTH: "The maximum number of nested loops." Rules: "Put each limit in the runtime. A limit in the brief only is an instruction." and "When a limit stops a worker, set the state to FAILED or NEEDS INPUT. Do not set DONE." No limit counts changes of the plan or awards of one unit. |
| ARA-002 | 11 Procedure: coordinate a goal | P1, P6 | "Close the open decisions" comes before the cut. Near the end: "Run the loop. Change the plan when a report shows new facts." Then: "Check the goal after the last unit." |
| ARA-002 | 12 Worked example | P2 | "For NEEDS INPUT, the owner asks the principal. The answer goes into the record with the PRINCIPAL label." Caution: "Each party with write access to the store can change the plan. Limit the writers." |
| ARA-002 | 13 Coordination register | P1, P6 | "Examine each row again when the model changes." Two example rows are two goals, one after the other: "Decide the design of a new subsystem." and "Build the subsystem from the specification." Two example rows name an owner that is not an agent session: "A script" (G-02) and "The principal" (G-03). |
| ARA-002 | 14 Fault isolation | P1, P6 | STALE PLAN: "The plan was fixed at the start. The facts changed." Action: "Plan far work as an outline. Change the plan locally. Add beats for facts from outside the goal" HEAVY PLAN: "Small work has large plan documents. People do not read them." Action: "Do not cut work that fits one context." |
| ARA-002 | 15 Apply to another system | P5 | STORE: "Where can a plan stay longer than a session? Who can write to it?" |
| ARA-002 | 16 Relation to ARA-001 | none | Does not answer. No row of its table places the rule that the owner changes the plan at a layer. |
| ARA-003 | 2 Standing | P2 | The table has a column "Can change the plan". The cell is yes for OWNER and no for WORKER, ADVISER and OBSERVER. An observer can send "A comment that is marked as advice. Nothing else." The owner sends "Briefs, awards, stand-down notices." Rules: "When the owner or the principal sends a stand-down notice, the party stops immediately. It starts again only after a new award." and "To move a unit, the owner writes a transfer: the old worker, the new worker and the state." |
| ARA-003 | 3 Award and enforcement | P2 | "Workers do not send messages to other workers. A worker sends its report up. The owner sends the facts down in the next brief." |
| ARA-003 | 4 Counterpart | P2, P4 | "A question from a worker is a report with the state NEEDS INPUT." "For a doubt that is outside the unit or that cannot be reversed, the worker sets NEEDS INPUT and stops." FIG 3: "The owner answers, or asks the principal." |
| ARA-003 | 6 View | P4 | "Let only the owner of a unit use SEND and STOP on the session that holds it." |
| ARA-003 | 10 Fault isolation | P4 | BOUNCE: "A worker returns REJECTED to the owner. Only the owner sends the unit again." TRIES TOO LONG: "One probe. Then GAP." |
| ARA-004 | 2 The solution test | P1 | "If the answer is not clear, apply the test again at the next MILESTONE beat" |
| ARA-004 | 4 Cards and the catalog | P3 | About a card, not a unit: "Do not delete a card that is replaced. Set SUPERSEDED and point to the new card. An agent that finds the old card must find the new one." For a unit or a decision of a plan: does not answer. |
| ARA-004 | 7 Beats | P1, P2, P5 | Principle: "A plan looks forward to its own goal. It does not look to the side. Attach each look to the side to an event. Do not rely on the memory of the owner." Six beats, each at an event: START, DECISION, CARD, MILESTONE, SCHEDULE, OUTSIDE. "A beat is a source of new facts. When a beat gives a finding, the owner plans again" Cost: "Do not put a beat in the path of each unit. A beat costs context and spend." Record: "A beat with no finding writes one line in the log." The CARD beat ends with "No action, or a proposal to the principal." |
| ARA-004 | 8 Convergence | P1, P2, P4 | The reviewer: "It can read the catalog and the coordination register. It cannot change a plan or an artifact." A verdict changes plans: "The second goal becomes a consumer. Add an edge between the goals." While the shared work runs: "While the shared solution is in work, each consumer goal does the units that do not depend on it. Do not stop the consumer goals." Timing: "Decide early. Each unit that is built on a twin increases the cost of each verdict other than SEPARATE." Record: "Record each verdict, SEPARATE included." |
| ARA-004 | 11 Worked example | P1 | "Goal A and goal B each get an edge to the shared goal. Each one keeps a unit for the rules that are special to it." and "Each owner continues the units that do not depend on the notation." |
| ARA-004 | 13 Fault isolation | P1, P6 | FROZEN PLAN: "A long plan continues to its goal while the facts outside it change." Action: "Make each beat a source of new facts. Plan again at a finding." BUILT FIRST, action: "Add the LOOK unit and its edge." |
| ARA-004 | 15 Already in ARA-001 to ARA-003 | P1 | The row "Plan again" says what ARA-004 adds: "Facts that come from outside the goal." |
| ARA-004 | 16 Resolved differences | P1 | D-16: "A beat is an event that can change a plan, as a report is." |
| ARA-005 | 7 Stores and life | P3, P5 | Store class TASK STATE holds "Goals, units, states, leases on units." Its update rule: "Changes. One writer for each record" It is read as "What is intended and who has it." The rule to keep an old item with a pointer to the new one is given for KNOWLEDGE, not for TASK STATE. For a replaced unit or decision: does not answer. |
| ARA-005 | 8 Handoff checks | P3, P4 | "Give the worker a permitted exit: NEEDS INPUT, FAILED, REJECTED, or the support NOT JUDGED. A worker with no exit gives a false item." About a check, not a unit: "Remove a check when its fault can no longer occur. Use the ARA-001 EFFECT test before you remove it." |
| ARA-006 | 2 The change test | P1 | The test is applied to a signal, for a change to the corpus: "If each answer is no, correct the work in the session. Write nothing." For a change of a plan: does not answer. |
| ARA-006 | 3 Two loops | P2 | "A session does not change the rules that it runs under." The subject is the corpus. For a plan: does not answer. |
| ARA-006 | 4 Parts of the corpus (table only) | none | The six parts are CONTROLS, MAP, PROCEDURES, TOOL TEXT, JUDGE TEXT and SUITE. A plan is not one. Does not answer. |
| ARA-006 | 5 Signals and candidates | P4 | A failed unit is a signal of the kind STATE: "A unit ends FAILED, REJECTED or NEEDS INPUT, or a limit stops it." Reverted work is a signal of the kind REWORK: "The artifact history shows that work was reverted or made again." What is kept of a refused candidate: "A REJECTED candidate stays. The same candidate is not made again." These lead to a candidate for the corpus. What the owner does with the plan: does not answer. |
| ARA-006 | 10 Release and life | P3 | RETIRE A PART: "The suite passes at the same rate with the part and without it, on the current model." Action: "Remove the part. Keep its cases as REGRESSION." And: "Count what was retired in each period. A corpus that only grows has no loop. It has a list." The subject is a part of the corpus. For a unit of a plan: does not answer. |
| ARA-006 | 11 Consolidation | none | Does not answer. |
| ARA-006 | 12 The same pattern at each span | none | Does not answer. |
| ARA-007 | 3 Capacity and referrals | P2, P6 | The referral kind ACCEPTANCE: "Accepts a plan, or the result of a goal." And: "For work that is large or new, get the acceptance of the plan before the work is made" It does not say whether a changed plan is accepted again. |
| ARA-007 | 4 Latitude | P2, P4 | At latitude 3 the agent "Makes the plan and does most of the work." and the person "Gives direction by messages. Examines at milestones." An agent can "Lower its own latitude. Stop. Set NEEDS INPUT." After a fault: "After a fault in a work class, lower the setting immediately. Record the reason." A stop by count: "Count the actions that were denied in a session. After a fixed count, the runtime stops the session and sets FAILED or NEEDS INPUT" Fallback, the part STATE: "The state in which the agent leaves the work: what is done, what is open, what must not be done twice." |
| ARA-007 | 6 Challenge (Objections) | P2 | An objection names "The premise or the instruction, in the request or the brief, that the agent holds to be wrong." Rule: "An owner sends each objection of a worker to the party that made the premise. The owner does not remove it and does not make it weaker." |
| ARA-007 | 7 The accountable person (The means) | P4 | "A stop goes down the full tree. When a session stops, the sessions that it started stop also." |
| ARA-007 | 9 Procedure | P1 | "At each milestone: read the counts. Read the sample. Lower or keep each setting." The step is about settings of latitude. It does not say that the plan is examined. |
| ARA-007 | 10 Worked example | P1, P2 | A plan changes on the refusal of the principal: "The owner sends the objection to the principal and does not change it. The principal reads the packet for twelve minutes, writes a restatement and refuses. The plan changes." Capacity limits the plan: "The owner plans no more than six class C units for one day." |
| ARA-008 | 2 The admission test (one line, found by search) | P5 | The content class GOAL TEXT holds "The request of the principal or the brief. The contents page. The current plan." |
| ARA-008 | 5 LAYOUT | P5 | "Keep the goal and the current plan in the record" and "State the current plan again at the tail of the working context at intervals. This comes from one practitioner report. It is not measured." |
| ARA-008 | 6 REDUCE (the carry-over only) | P3, P5 | Parts. TRIED: "What was tried and failed, with the reason for each." CHOSEN: "Each decision that the session made, with its reason." Rules: "A decision in CHOSEN that is a decision of the goal goes to the DECISIONS part of the goal record also. The owner writes it there" and "A matter in UNSURE that the goal must decide goes to the OPEN part, through the owner." And: "The carry-over says where the unit is now. Each write replaces the one before it." |
| ARA-008 | 7 RESTART | P1, P4, P6 | "A restart is not a failure." Restart at STALL: "ARA-002 says: plan again or stop. A restart is one way to plan again." Restart at WRONG START: "An early assumption was wrong, a wrong text is in the working context, or the request changed much." with the rule "At WRONG START, correct the record first. Then do the restart." Restart at CHANGE OF WORK, when the work changes kind, for example "from the making of a plan to the work of the plan" |
| ARA-008 | 12 Worked example | none | Does not answer. Its cut into four units is made one time, before the work. |
| ARA-008 | 13 Working context register (one row, found by search) | P5 | Row W-02, an owner at Span 2: "The plan is in the record. It is stated again after each report." |
| ARA-009 | 2 QUALIFY: the round test | P1 | "Apply the test when you set the work class, at the event PLAN, not at each unit." The three answers: "Examine them again when the model, a tool or the check changes." |
| ARA-009 | 3 QUALIFY: work that does not pass | P4 | Five actions in order: SUPPLY, DIVIDE, PROXY AND SAMPLE, LOWER, NO AGENT. DIVIDE: "Cut the work into a unit that passes the test and a unit that does not." Record: "Try the actions in the order of the table. Record the action and its reason in the register" And: "LOWER and NO AGENT are not faults of a plan." |
| ARA-009 | 4 ITERATE: the tight loop | P3, P4, P5 | When rounds stop, END: "It has four parts: the acceptance condition is met; the SPEND limit or the TIME limit of the unit is reached; a fixed number of rounds in sequence gave no RETAIN; a fixed largest number of rounds is reached. Set the four before the first round." After a stop by a limit: "The kept state stays in the record, and the owner decides what to do with it." What is kept of a discarded round: "It adds a line for a discarded round also. A list of kept rounds only cannot be examined, and a later round then does the same change again." A worker with no way on: "A worker that sees no way to a better value says so and proposes the end of the unit. It does not change the measure." Also: "If the loop measure gets better and the second check does not, stop the loop." |
| ARA-009 | 5 ITERATE: workers that compete on one area | P2, P3, P4 | "Each approach to the area is a unit of the goal." "When an approach gives no RETAIN in a fixed number of rounds, the owner cancels the unit and awards a different approach" "The plan belongs to the owner." What is kept: "An approach that gave nothing stays in the index, with its reason. A worker that takes such an approach again says what is different." End states: "A unit whose change was measured and not retained ends DONE: its acceptance condition is a measured change, retained or not. A unit that the owner stops ends CANCELLED." |
| ARA-009 | 6 RECOVER: recovery classes | P4 | "A result that left the unit through a handoff is corrected by a new unit." "When a compensation fails, the unit goes to NEEDS INPUT and the fallback acts" For NOT REVERSIBLE, when the result is wrong: "A person decides what to do. The fault is recorded." The compensation is written before: "Write it before the work starts. The agent does not invent it when the fault occurs." |
| ARA-009 | 8 TARGET: set and measure (lines found by search only) | P1, P4 | "IF BELOW names one or more of these actions: award no new unit of the work class; make the units shorter (Section 9); repair the check; lower the latitude." |
| ARA-009 | 9 TARGET: divide across a sequence of units | P4, P6 | "Some units are much harder than the others. The count ROUNDS FOR A UNIT shows them. Cut such a unit again, or give it to a stronger worker or to a person." "Get more reliability in this order. First, make the unit shorter" And: "Only work whose plan is known divides in this way. The making of the plan does not. A DECISION unit stays one unit" |
| ARA-009 | 10 PRICE (one line, found by search) | P6 | "Do not save on the party that plans and that checks. The evidence is second-hand." |
| ARA-009 | 11 The same pattern at each span | P4 | With no person: "Only a work class that passed the round test runs in rounds. Work that did not pass waits for a person, with the state NEEDS INPUT." "An action at UNRESOLVED that the question to the outside system does not resolve stops the unit. The session does not send it again." "A count below its reliability target starts the action IF BELOW in the store or the runtime: no new unit of the work class is awarded." |
| ARA-009 | 12 Procedure | P1 | "At each milestone and in each period: read the counts of Section 8. Do the action IF BELOW where a count is below its reliability target." and "At MODEL CHANGE: do step 13 again. Examine each model choice and each tight loop again." |
| ARA-009 | 13 Worked example | P4 | A loop that is stopped and put back: "The runtime stops the loop. The state of the unit is NEEDS INPUT." then "In the morning the fallback reads lines 11 to 20 and puts the area back to the kept state of round 10" After a restart the new session "does not take the seven discarded approaches again." |
| ARA-009 | 15 Fault isolation | P4 | ROUNDS WITH NO END: "Let the runtime hold END, with a number of rounds with no RETAIN." SAME ROUND AGAIN: "Add a line for each discarded round. Read the lines in the start routine." |
| ARA-009 | 18 Resolved differences | P3 | D-71 repeats the end states of Section 5: "A unit that the owner stops ends CANCELLED." |
| ARA-010 | 6 RESPOND (lines found by search only) | P4 | About one call of a tool, not a unit: "The text of an error says three things: what was wrong, if a second attempt can help, and what to change." For a unit that fails: does not answer. |
| ARA-010 | 15 Fault isolation (one row, found by search) | none | Names the fault of ARA-002 only: "This is near HEAVY PLAN (ARA-002 Section 14)." Does not answer. |
| ARA-011 | 3 DETACH (lines found by search only) | P5 | Of the parts of a goal record: "The LOG part is made of record lines." and "The other parts are of the store class TASK STATE: their fields change, and they are not record lines." So an earlier form of the UNITS, DECISIONS and OPEN parts is not kept by this rule. |
| ARA-011 | 5 PERIOD (table rows found by search only) | P3, P5 | The row for the goal record, the unit record and the carry-over is kept while "The goal is open. Then the time in which its result can be disputed." The carry-over: "The carry-over is written again at each write and has no period of its own." The lines of the rounds: "As long as the tight loop runs, so that a later round does not do the same change again. Then as the goal record." |
| ARA-012 | 6 EARN (lines found by search only) | P4 | "A mechanism lowers a grant at once, to BY APPROVAL or to NONE, at each of these events" |
| ARA-012 | 7 ALLOW (lines found by search only) | P4 | "A bound that was reached is not made wider at that time by the party that reached it." |
| ARA-012 | 8 CLOSE (lines found by search only) | P4, P6 | About the closing plan, not the plan of a goal: "Write the plan before the work. The agent does not invent it when the fault occurs." |
| ARA-012 | 9 The same pattern at each span (When no person is in the loop) | P4 | "When it is used, the store lowers the grant and awards no new unit that needs the action class." |
| ARA-012 | 12 Trust register | P1 | About a row of the register, not a plan: "Examine each row again at the events that its last column names, and at each change of the model, the release, a tool, the form or the operating range" |

Each of the twelve manuals has at least one row. ARA-010 has two rows and neither answers a part: the words searched for in it are listed above, and nothing on changing a plan, removing a unit or a failed unit was found in it.

## Part by part

### P1. When a plan is looked at again: answered

The manuals name events. Each is a fact that arrives, not a time set for the plan.

- A report that shows new facts (ARA-002 Section 3, FIG 2; Section 6; Section 11).
- A beat that gives a finding: START, DECISION, CARD, MILESTONE, SCHEDULE, OUTSIDE (ARA-004 Sections 7, 13 and 16).
- The STALL limit: turns, or rounds, with no progress (ARA-002 Section 10; ARA-008 Section 7; ARA-009 Section 4).
- A unit that reaches the FILL limit: examine the cut (ARA-002 Section 6).
- A change of the model: examine the unit size and the register row (ARA-002 Sections 6 and 13; ARA-009 Sections 2 and 12).
- A fixed number of rounds with no RETAIN (ARA-009 Section 5).
- A count below its reliability target at a milestone or in a period (ARA-009 Sections 8 and 12).
- A unit that needs many rounds: cut it again (ARA-009 Section 9).
- A verdict on an overlap between goals (ARA-004 Sections 8 and 11).
- A refusal by the principal (ARA-007 Section 10, an example and not a rule).
- A request that changed much: correct the record, then restart (ARA-008 Section 7).

Not found: an event at which the owner examines the plan as a whole when no report and no beat brought a fact. The MILESTONE beat reads reports for solutions. The milestone steps of ARA-007 and ARA-009 read counts.

### P2. Who may change the plan, and what the others do: answered in part

Answered, by ARA-002 Sections 1, 3, 4, 7, 9 and 12, ARA-003 Sections 2, 3 and 4, ARA-004 Sections 7 and 8, ARA-007 Sections 6 and 10 and ARA-009 Section 5:

- The owner changes the plan, and no other standing does. A worker that is the owner of a smaller loop changes only that loop.
- A worker reports: deviations, concerns, findings, objections, or NEEDS INPUT. It does not send to other workers.
- An adviser gives one result. An observer sends a comment marked as advice. A reviewer proposes to the principal.
- The principal approves the plan and accepts the result.
- Any party with write access to the store can in fact change the plan, so the writers are limited.

Not answered: whether the principal approves a plan again after the owner changes it. The roles table says that the principal approves the plan, and the arrow of FIG 2 returns to the step whose text is "Owner drafts. Principal approves." The rule of Section 6 says "Change the plan locally". No rule joins the two.

### P3. Removing parts of a plan, and what is kept: answered in part

Answered:

- A unit that the owner withdraws has the state CANCELLED (ARA-002 Section 7; ARA-009 Section 5 and D-71).
- Lines of the LOG are added and are not rewritten (ARA-002 Section 5).
- In a tight loop and among workers that compete, each discarded round has a line, and an approach that gave nothing stays in the index with its reason (ARA-009 Sections 4 and 5).
- The goal record and the unit records are kept while the goal is open and then for the time in which the result can be disputed (ARA-011 Section 5).

Not answered: what shows that a unit is no longer needed; any test before a unit is removed; that the reason for a cancellation is recorded; what a cancelled unit points to; what becomes of a unit that a cancelled unit blocked; how a decision in DECISIONS is replaced or withdrawn. A rule to replace and not delete, and a rule to retire a part only when the suite passes without it, exist for a card, a knowledge item and a corpus part (ARA-004 Section 4; ARA-005 Section 7; ARA-006 Section 10), and no manual read applies them to a unit or a decision of a plan.

### P4. When a unit fails: answered in part

Answered:

- The end states of a unit that did not reach DONE, and the rule that a limit gives FAILED or NEEDS INPUT and never DONE (ARA-002 Sections 7 and 10).
- A worker has a permitted exit, and can propose the end of its unit (ARA-005 Section 8; ARA-009 Section 4).
- The owner adds the new work: it cancels and awards a different approach, sends a rejected unit again, cuts a hard unit again, decides what to do with a kept state (ARA-009 Sections 4, 5 and 9; ARA-003 Section 10). A result that already left the unit is corrected by a new unit (ARA-009 Section 6).
- For work in rounds, the stop is set before the first round and the runtime holds it (ARA-009 Section 4).
- When the work stops and does not go on: the SPEND, TIME, STALL, DEPTH and STOP limits; END; the action IF BELOW, which awards no new unit; a grant that a mechanism lowers; a stop that goes down the tree (ARA-002 Section 10; ARA-009 Sections 8 and 11; ARA-012 Sections 6 and 9; ARA-007 Section 7).
- A failed unit is also a signal, which can become a candidate for the corpus (ARA-006 Section 5).

Not answered: outside a tight loop, what the owner does with a unit that ended FAILED or EXPIRED (no procedure step or table gives the choices, as ARA-009 Section 3 gives five actions for a work class that does not pass the round test); how many times one unit is awarded again; who decides that the goal cannot be met; what state a goal then has.

### P5. What record keeps the path visible: answered in part

Answered:

- The parts of the goal record: a small contents page read first, DECISIONS with reasons, OPEN, UNITS with state and blockers, LOG (ARA-002 Section 5).
- The current plan is kept in the record and stated again at intervals (ARA-008 Sections 5 and 13).
- A beat with no finding writes one line, and each verdict on an overlap is recorded (ARA-004 Sections 7 and 8).
- The carry-over holds what was tried and failed, and what was chosen, for one unit (ARA-008 Section 6).

Not answered: what a change of the plan writes (what changed, which report or beat caused it, who made it); whether an earlier form of the plan is kept (ARA-011 Section 3 says the parts other than LOG have fields that change and are not record lines); who is told that the plan changed.

### P6. A plan made in full before the work, against a plan made as the work goes: answered

- A plan fixed at the start is named as a fault twice: STALE PLAN (ARA-002 Section 14) and FROZEN PLAN (ARA-004 Section 13).
- The rule is detail for near work and an outline for far work (ARA-002 Section 6).
- Order still holds inside the plan: LOOK before DECISION, and DECISION closed before BUILD units are cut (ARA-002 Sections 6 and 11).
- For work that is large or new, the plan is accepted before the work is made (ARA-007 Section 3).
- The making of a plan is not divided as other work is, and it is one of the places not to save on the model (ARA-009 Sections 9 and 10).
- A plan that is too large for the work is also a fault: HEAVY PLAN (ARA-002 Section 14).

## Places where two manuals do not agree on the pattern

No place was found where two manuals give opposite rules. Two places were found where the wording may not agree. Neither has a D number in the rows of `library/front/log.html` that name a plan.

1. **Whether the plan that the principal accepts is the whole plan.**
   - ARA-007 Section 3: "For work that is large or new, get the acceptance of the plan before the work is made"
   - ARA-002 Section 6: "Plan near work in detail. Plan far work as an outline. Change the plan locally when a report or a beat shows new facts"
   - The first reads as one acceptance before the work. The second makes the far part an outline that the owner fills in later. Neither says what the principal accepted of the part that was an outline, or whether the later detail is accepted.

2. **What "plan again" at STALL means.**
   - ARA-002 Section 10: "A count of turns with no progress. Then plan again or stop." And ARA-002 Section 3 says the worker does not "Know the full plan. Change the plan."
   - ARA-008 Section 7: "ARA-002 says: plan again or stop. A restart is one way to plan again."
   - A restart is done inside one unit by the worker of that unit. If "plan" has its glossary sense, the worker cannot plan again. ARA-008 also uses "The current plan" for a text of any session. So "plan" in ARA-008 may name the approach of one session to its unit, which is not the glossary term.

## What no manual answers

Each is a question. The search and the sections read did not find an answer.

1. Does the principal approve a plan again after the owner changes it, or only the first plan? Is there a size of change below which the owner changes it alone?
2. Is a change of the plan an occurrence of the event PLAN, so that the judge of ARA-001 Section 4 and the command of row R-05 run again?
3. Is there an event at which the owner examines the whole plan when no report and no beat brought a new fact?
4. What shows that a unit is no longer needed, and is there a test before the owner removes it?
5. When a unit is CANCELLED, what is kept: the unit record, the reason, a pointer to the unit that takes its place?
6. Is a unit that was blocked by a CANCELLED unit ready? The READY rule says "its blockers are closed" and does not say that CANCELLED is closed.
7. How is a decision in the DECISIONS part replaced or withdrawn, and does the old decision stay with a pointer to the new one? Can a closed DECISION unit be opened again?
8. What does a change of the plan write into the record: what changed, the report or the beat that caused it, and the party that made it?
9. Is an earlier form of the plan kept, so that a later reader can see the path of the changes?
10. In which field does a worker propose a change of the plan? The report has deviations, concerns, findings and objections, and none is named for it.
11. Outside a tight loop, what are the owner's choices when a unit ends FAILED or EXPIRED, and in what order?
12. How many times is one unit awarded again, or the plan changed, before the work stops? Only SPEND and TIME bound it.
13. Who decides that a goal cannot be met, and what state does the goal then have? The manuals give states for a unit and none for a goal.
14. Who is told when the plan changes: the principal, the workers that hold units, the accountable person?
15. Where the owner is a script (ARA-002 Section 13, row G-02) and the store is code that holds the loop for one run, how does the plan change when a report shows new facts?

## The pattern as a whole

**In part.** The corpus has the trigger events, the one party that changes the plan, the states of a unit that stops and the mechanisms that stop the work. It does not have the trimming: no rule on when a unit or a decision is removed, what is kept of it, what a change of the plan writes, or whether a changed plan is approved again.

## Limits of this file

- Eleven of the twelve manuals were read in part. A rule on this pattern can be in a section that was not read and that holds none of the words searched.
- Sections found by search only were read at the lines found, not whole. The table marks them.
- Each Appendix A, the transcripts, the research reports, the sources pages, the symptom index and the unified view were not read.
- Figures other than ARA-002 FIG 2 were read as text labels, not as drawings.
- The classes and the two readings of wording that may not agree are one session's. Nothing was tested.
