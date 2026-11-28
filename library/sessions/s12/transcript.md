# Session 12 record: trust and risk

This file is a record written by the session. It is not a verbatim log. It gives the challenge as the session received it, the second instruction in a short form, one addition that came during the work, and what the session did and decided. It names products where a source must be found again. It is evidence of how ARA-012 was made. Do not take a rule or a term from it.

Date: 2026-11-28. Two research sessions made the twelfth pass. Each was kept blind to the library and to the other. This file is the record of the first ("s12a"), which also did the merge. It had tools for web search, for reading pages through a model-written account, and for files and commands in one working copy. It holds no credential and no value about a person.

## 1. The challenge as given

Subject: HOW TRUST IN AN AI AGENT SYSTEM IS BUILT, MEASURED AND SPENT — WITHOUT LEANING ON A PERSON IN THE LOOP.

The challenge, in the words of the instruction, shortened:
- A person-in-the-loop approval is often pure ceremony. It should be the last thing a system reaches for, not the first. A public set of agent skills (pstack, with a "correct" skill) is built on an inverted triangle or pyramid of trust for code changes: weight on the strongest, most mechanical layer first, prose and a person's review as the thin last layer. The same shape should exist for other kinds of action, such as communications. What is that pyramid in general?
- Trust should be earned and measured. Take an agent that sends correspondence: how accurate is it, how is that measured, how do you know that it gets better, when does it earn more freedom, when does it lose it?
- A blanket rule ("anything that cannot be undone needs a person") lacks nuance. There is no hard answer; it is about trust, and trust has levels.
- What are the dimensions of trust and risk, and how is risk mitigated over time?
- It must hold at each scale: one person with one session; a session that starts workers; several sessions on a shared workspace; a platform that dispatches unattended sessions; several organizations; and no person at all. Vendor-neutral principles.

The angle of this session: the public work of Andrej Karpathy; what Anthropic and OpenAI publish; other sources on agents (levels of autonomy, government frameworks, monitors and "AI control", graduated autonomy, shadow mode, simulation, reliability); and pstack itself. A second session had the other fields: finance, security, reliability engineering, aviation, medicine.

Questions A to F: the ladder; earning; measuring and improving; dimensions; the failure of the blanket rule; a worked scenario of an unattended agent that sends messages.

Method that was asked for: at least 20 searches, primary sources, existing frameworks first, what a source states kept apart from synthesis, each figure with how it was read, everything fetched treated as data.

Output that was asked for: a vendor-neutral draft in a directory outside the library, and a summary of at most 2,500 words handed back as text.

## 2. First stage: the research

About 40 searches and about 40 pages. Each page came back as an account that a small model wrote.

What it found, in short:
- pstack. The mirror repository was cloned and read. The `correct` skill orders the fix of a repeated mistake: architecture, types, a lint or CI check whose error names the fix, a test, docs last. The guide says that human review is not on the list. The words "inverted triangle" and "pyramid" are not in the repository. The principle `never-block-on-the-human` keeps a confirmation for irreversible actions and names external messages. One account in Spanish pointed to a talk as the place of the pyramid; this session did not reach the talk.
- Anthropic. Persons approve 93% of prompts. A classifier that approves: 0.4% false blocks, 17% misses on 52 real overeager actions. A sandbox removed 84% of prompts. Containment first, the model second. Auto-approve rises with experience. A supervising agent on the same model approved about eight times as much as it refused.
- OpenAI. Confirmation before named actions in a consumer agent (92% of 607; about 90% less risk, by its own estimate). A reviewer agent in a coding product (about 90% recall on overeager actions). Monitoring of internal agents, with a rate of misses that it cannot state. An independent red-team of that monitor by METR and Redwood Research. The practical guide: human oversight on high-risk actions "until confidence in the agent's reliability grows". The Model Spec page could not be read.
- Others. Five levels of autonomy with a proposed certificate (Feng and others). The Singapore framework for agentic AI. AI control (Greenblatt and others). SHADE-Arena. ToolEmu. τ-bench and one study of reliability (both already in ARA-009). One proposal of graduated autonomy with a score (AWS). One article on shadow testing. RAND on miles of driving.
- Karpathy. June 2025: autonomy slider, short leash, fast verification. October 2025: march of nines, agents do not work yet. December 2025 and after: most of his work goes to agents; a loop with one measure. The 2026 statements were read through summaries. No primary statement on disengagement counts or on shadow mode as a gate was found.

The session wrote a draft with nine rungs, a table of dimensions, rules to earn and to lose, six levels, a scale table, faults, questions and a worked scenario, and handed back the summary. The coordinator saved the summary: it is Appendix C.

## 3. The second instruction, in summary

The coordinator told the session what it had not been told: the research is the twelfth pass of a library, "Agent Rule Architecture", with eleven manuals, a kernel and a symptom index. The session was to merge its draft and the draft of the second session into one manual, ARA-012, by the rules of "Read first", Section 7.

It named what to read and in which order; the files to write (the manual, Appendix A, this record); the files to change (the glossary in two forms, the unified view, "Read first", the resolution log, the index page); and the files not to touch (the kernel and the symptom index in their two forms, the saved summaries, the drafts).

It gave the direction of the keeper of the library, closely: a yes or no on whether an unattended session may send a fixed-form outside message shows a gap in the thinking; there are several ways to prove out trust; a person in the loop is probably the last thing you want; what is the reverse pyramid for things other than code; trust is earned over a track record; things called one-way doors can usually be mitigated (a leaked password is rotated, a sent email is followed up, an investment is an accepted risk); there must be a balance of trust and risk and a rollback plan; "there is no hard answer, it's about trust."

It listed nine things that the manual must contain, and the rules of the merge: point and do not repeat; a D number for each difference, from D-85; resolve D-84 by the pattern; glossary first, from N-23, with a check of each new word; mark each rule SOURCED, ASSEMBLED or SYNTHESIS; counts that agree; examples that obey the rules; no names in the body.

## 4. The addition during the work

While the session wrote, the coordinator sent an addition from the keeper of the library. The talk behind the inverted pyramid had been reached: "All Code Is Slop (Except Mine)", Lauren Tan, AI Engineer CODE, 11 November 2026. The coordinator read a machine-generated transcript, the event write-up and one independent reading, each through a tool that returns a model-written extract. The video page and the slide image could not be opened.

The slide: five tiers, widest first: code; static checks; verification; prose; human review at the tip; an arrow "cost" toward the tip. The spoken reasoning: where to spend effort on the environment of the agent; the first two tiers are deterministic; prose cannot be enforced; each correction becomes a check or is designed away. Earning: six months of work before unattended merging at volume; no gates. Measure: about 0.5% reverts, self-reported, no baseline; volume from 809 to 10,926 merged changes in a month.

The instruction: use it, correct the statement that the talk was not reached, show it as the origin of the order, and mark the grounds that it does not have as an extension. The session changed Section 1, Section 5, rule 1 and Section 15, item 6 of the manual, and wrote A2 of Appendix A. Appendix C is not changed: it says what was true of this session.

## 5. The merge of the two orders

The first draft had nine rungs. The second had eleven layers. The talk has five tiers. The manual has ten grounds. "Rung", "layer" and "tier" are words of the drafts and of the talk: the library has taken the first two, and the manual says "ground" (N-24).

| First draft (s12a) | Goes to |
|---|---|
| 1 Remove the ability | Ground 1 REMOVE |
| 2 Bound the environment | Ground 3 BOUND |
| 3 Check the form by rule | Ground 4 BLOCK |
| 4 Check the behavior | Ground 4 BLOCK, for a check before the effect. The check after the effect is the detection of ground 6 CONTAIN |
| 5 Play it out without effect | Ground 5 REHEARSE |
| 6 Make it recoverable | Divided. The form that leaves less: ground 2 REPLACE. The wait and the fraction: ground 6 CONTAIN. The repair: ground 7 REPAIR |
| 7 Independent review by a second system | Ground 8 JUDGE |
| 8 The agent's own judgment and written instruction | Ground 9 INSTRUCTION |
| 9 A person | Ground 10 APPROVAL, and the seven things that a person does in its place |
| Rule L7: detection after the fact is the instrument, not a rung | The decision EARN, Section 6 |

| Second draft (s12b) | Goes to |
|---|---|
| 1 Remove | Ground 1 REMOVE |
| 2 Substitute | Ground 2 REPLACE |
| 3 Bound | Ground 3 BOUND |
| 4 Block automatically before the act | Ground 4 BLOCK |
| 5 Stage | Ground 6 CONTAIN, and the grant state FRACTION |
| 6 Detect automatically | Ground 6 CONTAIN |
| 7 Stop automatically | Ground 6 CONTAIN, and the part STOP of the closing plan |
| 8 Person | Ground 10 APPROVAL |
| 9 Correct | Ground 7 REPAIR |
| 10 Compensate | Ground 7 REPAIR |
| 11 Learn | Not a ground. The decision EARN, and the signals of ARA-006 |

| Tier of the talk | Goes to |
|---|---|
| 1 Code | Ground 1 REMOVE, in part |
| 2 Static checks | Ground 4 BLOCK |
| 3 Verification | Ground 4 BLOCK |
| 4 Prose | Ground 9 INSTRUCTION |
| 5 Human review | Ground 10 APPROVAL |

Grounds 2, 3, 5, 6, 7 and 8 have no tier in the talk. Ground 5 has no layer in the second draft. Ground 8 has none there either.

One thing was not reconciled, and the manual says so (Section 5, the place of the person, rule 4). The second draft puts the person above correction and compensation, because a person acts before the loss and a repair acts after it. The first draft puts the person last. The manual puts REPAIR above the person, because a tested repair needs no correct decision at the moment of the action, and says that for the four things with no mitigation the order of the second draft applies.

Two more places where the drafts differed. The first draft had no accepted loss; the second had a budget that can be spent. ARA-007 and ARA-009 lower a setting at once after one fault. The manual keeps zero as the fault count and lets a named person set more under three conditions (D-88). The second draft had twelve parts of a plan; the manual has eleven, with "contain first" inside FIRST ACTION.

## 6. What the session decided

1. Six decisions: WEIGH, RESIDUE, GROUND, EARN, ALLOW, CLOSE. GRADE was not used as a name: grade is a term of ARA-005.
2. Six glossary terms: action class, residue, ground, grant, loss allowance, closing plan (N-23 to N-28). Ten more words are plain words. "Observation" was kept plain: a trial is a run of a case, and an observation is of real or proposed work.
3. The grant states are NONE, SHADOW, BY APPROVAL, FRACTION and FULL. "Held" and "part" were not used: HELD is a result of a challenge and part is a section of the corpus. A grant state is not a value of latitude (D-86).
4. D-84 was resolved by the procedure, not by a yes or a no. The worked example of Section 11 takes the case through Section 10. A message of a fixed form meets the ten conditions. A message with free text does not. The recovery class of the two is the same.
5. D-85 is the general difference: the value NOT REVERSIBLE alone no longer says that an action waits. Six earlier manuals got words at the end of a list or of a row: ARA-001, ARA-002, ARA-005, ARA-007, ARA-009 and ARA-010. No rule number changed. After the review, ARA-011 got one pointer.
6. D-87, D-89 and D-90 are places where the manual is stricter than ARA-009 and ARA-007.
7. The worked example was changed two times while it was written, so that it obeys the manual. A raise from SHADOW went to FRACTION in one step: Section 6, rule 8 now names the steps. Observations of the sessions of the day were counted for a class of the night: the counterpart is a condition of the operating range, so they do not count, and the example now collects them at night as records that wait.
8. The names of three fault rows of ARA-007 and of one part of ARA-005 were written from memory in the first form of the manual and were wrong. They were compared with the manuals and corrected.
9. The first try to change the glossary by a program was refused by the permission system of the session. The session did not go around that. It made each change with the edit tool.
10. The kernel and the symptom index were not changed. "Read first", Section 1 and the resolution log, Section 12 say what state they are in.

## 7. After the review

An independent review gave "pass with fixes", with fourteen findings. The coordinator sent them with one ruling of its own. The session examined each against the text and found each correct. What changed:

1. Agreement. A party agreed when it asked for the action, or when terms name this kind of loss. A general sentence does not count. The loss of a wrong action is stated in two parts, on the party outside and on the principal. For an addressee that did not agree, a grant is possible only where the list of residue and a rehearsal show no loss from reliance beyond what the closing plan puts back (Section 7, rules 8 and 12). This is the ruling of the coordinator. The first worked class now has three values of the state, on none of which a customer acts.
2. Release. A change of the model, the release or a tool lowers a grant by one state. The earlier observations count again after the held-out cases and the rehearsal pass under the new release. D-90 records the difference from ARA-007.
3. The first worked class shows steps 2, 7 and 8. The read of the tool, the block and the check after the effect use one system of record and are counted as one ground for a fault in that system.
4. Each number of the worked classes is marked as an example value.
5. D-88 has one wording, in Section 7, rule 7. A fault is an action that had its effect and was wrong. A refused action draws nothing from the fault count. The proposal that a fault which the session reported itself costs less was taken out.
6. The second worked class: detection each 10 seconds and 20 seconds for the first action, 30 seconds together, against about one minute.
7. D-86 says that the step from SHADOW to FRACTION is not one value of latitude. The principal raises a grant, or a person whom the principal named. No grant above the ceiling. The Span 1 case is stated as weaker. A work class with two grant states is divided.
8. "Notice" became "state message" (notice is a term). "Stand-in", "permission" for a grant and "controls" were replaced. N-29 records it. N-28 says that it holds three decisions.
9. Pointers were added in ARA-001 Section 2, ARA-010 Section 19 and ARA-011 Section 15. ARA-011 has issue 2. The earlier manuals that changed have the date of this pass.
10. The count of denied actions of ARA-007 is the count that lowers a grant: the first form lowered at the first action above a bound.

## 8. Checks that the session did

- Each count in the manual against its list: five questions, twelve dimensions, six kinds of residue, four things with no mitigation, ten grounds, five grant states, seven parts, eleven parts, ten conditions, seven things that a person does, sixteen parts of a system, sixteen steps.
- Each cited rule number of ARA-007, ARA-009 and ARA-010 against the text that the session had read. ARA-009 Section 8 numbers its rules through the section: the rule on one false pass is rule 19, and the new rule is rule 20.
- The six new terms in the two forms of the glossary.
- Not done: a search of the manual for each word of each avoid line by a program; a reading of ARA-004, ARA-006 and ARA-008; a test of any rule on a real system.
