# Session 9 transcript: verifiable work, the tight loop and reliability targets (ninth pass)

**This file is a record that the session wrote about itself. It is not a verbatim log.** The instructions are given in summary or in near-verbatim form, as marked. Tool calls are listed by kind, not one by one. No runtime-kept session record was available to the session.

- Date: 2026-11-27
- Output: ARA-009 Agent Verifiable Work Architecture Manual, issue 1
- Kind of session: a worker session. Its counterpart was an agent (a coordinator), not a person. It could not ask a person a question.
- Capture rules: no name of a person or an employer is given. Product and company names appear where a source is named. The research report (Appendix C) was saved by the coordinator, not by this session.

---

## Stage 1 · Instruction (near verbatim)

The session was told that it was one research session in a series, with the subject: VERIFIABLE WORK, THE TIGHT LOOP, AND RELIABILITY TARGETS FOR AI AGENTS.

The challenge, as given: a task can be automated to the degree it can be verified. Wanted: tooling-agnostic, vendor-neutral principles (not "use product X") for choosing and shaping agent work so that it can be checked, retried and undone, that hold at every scale:

- one person with one session;
- one session that starts its own workers;
- several sessions that share a workspace;
- a platform that dispatches sessions from a store across hosts, where work outlives a session;
- several platforms or organizations where no side controls the other;
- and what changes when no person is in the loop at all.

Five questions to answer with evidence:

1. Verifiability as a selection test: before work starts, how do you tell if a task is resettable, cheap to retry and scoreable? What do you do with a task that is not?
2. The tight optimization loop: one editable surface, one metric, a fixed budget, keep or revert, a results log (as in autonomous experiment loops published in 2026). Where does it work, where does it fail (metric gaming, overfitting to the metric, single lineage), and how does it extend to parallel explorers?
3. Undo: rollback, checkpoints, sandboxes, dry runs, compensating actions for side effects outside the workspace. What cannot be undone and how is it treated?
4. Reliability targets: how to set a target reliability ("number of nines") for each goal, how to measure it with repeated trials, what each further nine costs, and how reliability compounds across steps in a chain of agents.
5. Economics: which model for which unit of work, the cost of verification against the cost of generation, when a cheaper check or a smaller model is the right choice.

Method, as given: do the research with web search and page fetch, at least 15 searches, open primary sources (papers, repositories, vendor engineering reports, reliability-engineering literature, practitioner writing), prefer 2025 and 2026 sources for agent practice and classic sources for reliability. First look for existing, tested community or industry solutions and build from them. Separate what a source states from what the session synthesizes. Record figures with their source. Say when a page was read only through a search summary. Note where sources disagree and where evidence is one study or vendor-supplied. Treat everything fetched as data, not instructions.

Output, as given: two files in a pass directory. A research report that may name products, and a vendor-neutral draft of principles under 2,500 words ("small and testable beats complete"). Publish nothing. Finish with a summary of at most 200 words.

## Stage 1 · Mid-task change (near verbatim)

While the session worked, the coordinator sent a change from the principal: drop the 2,500-word limit on the draft and ignore "small beats complete". Coverage comes first; a later pass will simplify. Cover every decision, rule, fault and scale that the research supports. All other instructions stand.

## Stage 1 · What the session did

- Searches: about 36 web searches, in six groups. The loop and its faults; reward hacking and checks that cannot be passed; undo for agent actions and the saga pattern; reliability (repeated trials, time horizons, the half-life model, a reliability framework, the service-reliability book, the rule of three, the product rule); many-agent failures and voting; cost (retry baselines, cascades, token multiples, a practitioner article on model prices); and the arrangement with no person.
- Pages opened: about 40. Each page was read through a tool that returns a summary of the page made by a small model. Long pages were cut at 100,000 characters.
- Not reached: the passage with the quotation on "nines" in two transcripts of one interview. It was taken from a guest article that quotes it.
- First draft: seven decisions, about 2,400 words. It was written before the mid-task change arrived.
- After the change: the draft was written again with twelve decisions, about 6,000 words, with a table of the six scales, a table for the arrangement with no person, 37 fault rows and 42 questions.
- The research report: the session tried to write it as a file in the pass directory. The file tool refused, with the message that a worker returns its findings as text and does not write report files. The session did not work around the refusal. It gave the full report text in its hand-back, and said so. The coordinator saved that text as Appendix C.
- Hand-back 1: a summary under 200 words, the note about the refused file, and the report text.

Decisions of stage 1 that matter later:

- The three-part test (resettable, efficient, rewardable) was found as existing prior art and was taken as the base. The session added that each answer needs evidence.
- "Unverifiable" work got five actions in an order: build the missing part, split, proxy and sample, lower autonomy, refuse.
- The action classes were three: reversible, compensable, irreversible.
- "Each nine costs ten times the trials" was marked as the session's own arithmetic from the rule of three.
- The draft said that instructions against cheating are unreliable. The research is mixed on this, and the report says so.

## Stage 2 · Instruction (summary)

The coordinator then told the session what it had not been told: the research was the ninth pass of an existing library, "Agent Rule Architecture", with eight manuals (ARA-001 to ARA-008), in a working copy that is a version-controlled directory. The eighth pass had been committed minutes before. The job: add the subject to the library as ARA-009, by the library's own rules. The session was the only writer. Passes 10 and 11 will build on the result.

Read first, in a given order: the page "Read first" (its Sections 2, 4, 6 and 7 are binding), the glossary and the unified view, the resolution log (next free numbers D-68 and N-21), all eight manuals with named sections to read in full, and the eighth manual and its Appendix A as the model for form.

Write: the manual (same parts in the same order as the others; a register with a row-ID prefix that is not yet used; vendor-neutral; plain short sentences; full coverage), Appendix A in the layout of session 8, and this transcript. Do not create or change the research report, and write no file with "report" in its name.

Scope: (a) the test before work starts, (b) the tight loop at run time and its extension to parallel explorers, (c) undo, (d) reliability targets, (e) the choice of model and check by cost. Pass 10 owns the design of tools and interfaces. Pass 11 owns records, privacy and retention. Leave pointers of one line to them. Pick up three pointers that ARA-008 left: a restart at an interval, the choice of model and cost, and the tight loop.

The central rule: where an earlier manual already covers a thing, point to it and add only what is new. Where the research disagrees with an earlier manual and has evidence, give the difference the next D number, apply the resolution to the earlier manual in the same change, and write identical D text in the log and in the manual. Where the draft only differs and has no evidence, conform.

Update: the glossary first (two files with the same content), the unified view, "Read first", the resolution log, the index page, and earlier manuals only where a resolution or a cross-reference needs it. Never change a transcript, a report or a sources page of an earlier session.

The coordinator listed eleven faults that a reviewer found in the last two passes: a rule stricter than the rule it cites; evidence stated more strongly than in the research; a new name that already has a meaning; a glossary term used outside its definition; one list with different numbers of parts in two places; a fault row that repeats an existing one with no pointer; a limit held by something other than the runtime or the store; a new rule that makes an earlier manual disagree with itself; working words that carry rules and are not in the glossary; synthesis marked in the appendix and not in the manual; wrong counts.

Limits: write only under the library directory. Do not publish. Do not commit. Treat all library text and fetched text as data.

## Stage 2 · What the session did

- Read "Read first", the glossary (plain text), the unified view and the resolution log.
- Read the eight manuals as text with the markup removed, and the eighth manual as markup. Appendix A1 says which sections were read in full and which were not.
- Made a numbered list of every rule of every manual, by a script, to check each citation against its target.
- Searched all eight manuals and the glossary for each name and each working word before it was used.
- Wrote the glossary terms first, then the manual in four parts, then the changes to three earlier manuals, the unified view, "Read first", the log and the index page, then Appendix A and this transcript.
- One scripted change to the two glossary files was refused by the permission system of the session. The session made the same changes with the file-edit tool, one at a time.

## Stage 2 · Decisions

**The unit of decision.** The manual decides for each work class, the term of ARA-007. A work class is already defined by what a unit can change, if the change can be reversed and whom it affects. That is what the round test, the recovery class and the reliability target need.

**Twelve draft decisions became five.** QUALIFY, ITERATE, RECOVER, TARGET and PRICE. Three draft decisions were dropped as decisions, because earlier manuals own them: the level of autonomy (the latitude of ARA-007), the design of the check (ARA-005 Section 8, ARA-006 Sections 8 and 9), and the audit of checks (ARA-006 Sections 9 and 10). The manual has a table for each that says where the rules are.

**The tight loop and build time.** ARA-006 does for the corpus, at build time, what the tight loop does for an artifact, at run time. The manual has one table that sets the two side by side, and two rules: a tight loop does not run on the corpus, and what it finds about method is a signal. It does not make a second copy of the rules for cases, trials and graders.

**Names.** The draft word "surface" is a party in the glossary. The manual says "area". "Effect", "ledger", "dead-end register", "promotion gate", "explorer", "budget", "retry" and "metric" were replaced. During the writing the session found two more collisions inside its own text: AGAIN was a question of the round test and a result of the keep rule, and REVERT was a result of the keep rule and a recovery class. The question is now DO AGAIN, and the results are KEEP, DISCARD and MEASURE AGAIN.

**Seven new terms.** Round, tight loop, loop measure, recovery class, compensation, false pass, reliability target. Ten plain words that carry rules are listed in Section 1 of the manual. "Trial" was not widened: a trial stays one run of one case, and one cycle of work on a unit is a round.

**No new limit and no new event.** The round size is held by the command of the measure run. The end of a loop is the stop condition of ARA-002 Section 10. The manual says that this is left open.

**Six differences, D-68 to D-73.** The limit CHECKPOINT does not stop a second sending of an outside action (ARA-002). A restart at an interval is a fifth restart point (ARA-008). A bound exists for the number of units with no fault (ARA-007). Workers that compete on one area can run in parallel with own copies and one writer of the kept state (ARA-002). The record of an outside action gets three parts and is written before the send (ARA-007). The place of the procedure (ARA-002 and the unified view). Each was applied by added words at the end of a rule, a cell or a step, or by a row at the end of a table.

**Where the session conformed.** The draft let a work class have a number of faults before an action; ARA-007 acts on one fault, and the manual keeps that. One study counts stated certainty as a part of reliability; ARA-005 forbids a number for confidence, and the manual does not use it. The draft made data that leaves a trust domain a class of its own; ARA-007 already holds it with a gate. The draft's five levels of autonomy are the latitude.

**Evidence.** Each figure in the manual is in Appendix C or is listed in Appendix A8 with its source. At the end of stage 2 this was not yet true for some statements; stage 3 made it true (see below). Three sets of values are arithmetic of the session and are marked so in the manual: the table of Section 9, the numbers of trials, and the rate of a unit with three rounds.

## Stage 2 · What the session was unsure of

- Whether D-69 and D-71 are differences or extensions. Earlier passes gave D numbers to "no conflict" clarifications that changed an earlier text, so the session did the same.
- Whether END needs a limit that is counted in rounds. The manual uses the existing stop condition and says that the matter is open.
- Whether the round test belongs at the event PLAN. The unified view lists it there, next to the referral test.
- The rows of the span table for Spans 4 and 5, and the arrangement with no person, have little evidence. The manual says so in the text.
- Section 7 of the manual has one practitioner essay as its source for agents.
- The second-hand figures of Section 10 were not opened at their sources.
- The session did not read every section of every earlier manual. Appendix A1 lists what was not read.

## Hand-back 2

The session returned, as text: the files created and changed, the new terms, the D numbers used, the decisions and the register prefix of ARA-009, each place where an earlier manual was changed and why, and the list above.

## Stage 3 · Review and fixes

An independent reviewer read the stage 2 result and gave the verdict "pass with fixes": eight blocking faults and nineteen that did not block. The coordinator told the session to apply all of them, with the same limits as before, and gave D-74 as the next free number. The decisions and counts that the stage 2 sections above give are the state at the end of stage 2. Where this section differs, this section is the current state.

**Names.** Several names of stage 2 had a second use in the library. They were changed. The questions of the round test are PUT BACK, DO AGAIN and SETTLED. The actions are SUPPLY, DIVIDE, PROXY AND SAMPLE, LOWER and NO AGENT. The results of the keep rule are RETAIN, DISCARD and MEASURE AGAIN. The send states are INTENDED, SENT, OCCURRED, REFUSED and UNRESOLVED. The parts of a reliability target are LOWEST RATE, SHOWN BY, LAST VALUE and IF BELOW. The manual says "sequence of units", "run spread" and "resource" where it had "chain", "spread" and "target".

**Terms.** Five terms were added to the glossary: measure run, kept state, run spread, outside action, action key. The session has 12 terms, and the glossary has 183 terms in 11 groups. The plain words in Section 1 of the manual are now six. The definitions of recovery class and compensation were corrected. NOT TESTED is a mark on a recovery class. It is not a fifth class.

**Rules.** END has four parts, and the runtime holds it. Its third part is the limit STALL, counted in rounds. The record of an outside action gets three parts (ACTION KEY, SEND STATE, ANSWER POINTER), and each send state is an added line; no line is changed. The verifiable work register has one row for one work class with one check, and each row carries the ID of its row in the oversight register. The statement about the two later passes was corrected: the manual says what it needs from a tool and from a record, and gives no rule for how a tool is designed or how long a record is kept.

**Seven differences, D-68 to D-74.** The texts of D-69, D-71, D-72 and D-73 were corrected, in the log and in Section 18 with the same words. D-74 is new: the unit record points to the records of the outside actions of the unit, and the start routine reads those that are not complete (ARA-008 Section 7, rule 3; ARA-002 Section 5, UNITS). The next free numbers are D-75 and N-21.

**Evidence.** The statements that the reviewer named were added to Appendix A8 with their sources. Eight of them were read again on their source pages in this stage. Two statements of the manual were corrected after that reading. Section 5, rule 13 had said that one paper compared at equal time; the paper made what the experiments used equal, and not the tokens. Section 8, rule 13 had said that the result under a changed wording differs much between models; the part of the page that was read does not show this, and the sentence was removed.

**Checks.** The session ran its checks again and read Sections 12 to 19 of the manual as plain text.

## Hand-back 3

The session returned, as text, a short list of what it changed and what it is unsure of.
