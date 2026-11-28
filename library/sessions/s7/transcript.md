# Session 7 transcript: the person in an agent system (seventh pass)

**This file is a record that the session wrote about itself. It is not a verbatim log.** The instructions are given in summary or in near-verbatim form, as marked. Tool calls are listed by kind, not one by one. No runtime-kept session record was available to the session.

- Date: 2026-11-27
- Output: ARA-007 Agent Oversight Architecture Manual, issue 1
- Kind of session: a worker session. Its counterpart was an agent (a coordinator), not a person. It could not ask a person a question.
- Capture rules: no name of a person or an employer is given. Product and company names appear where a source is named. The research report (Appendix C) was saved by the coordinator, not by this session.

---

## Stage 1 · Instruction (near verbatim)

The session was told that it was one research session in a series, with the subject: THE PERSON IN AN AI AGENT SYSTEM.

The challenge, as given: systems of AI agents now produce far more work than a person can read (single runs of hours and tens of thousands of lines). Wanted: tooling-agnostic, vendor-neutral principles (not "use product X") for the human side, that hold at every scale:

- one person with one session;
- one session that starts its own workers;
- several sessions that share a workspace;
- a platform that dispatches sessions from a store across hosts, where work outlives a session;
- several platforms or organizations where no side controls the other;
- and what changes when no person is in the loop at all.

Five questions to answer with evidence:

1. Human verification throughput: how fast can a person check one unit of agent output? What makes review fast or slow (size of change, form of presentation, visual vs text, sampling)? What happens when a gate takes a person longer than the work took to generate?
2. Human understanding: how does a team keep real understanding of what agents built? Evidence on skill loss, comprehension debt, rubber-stamp approval, automation bias and approval fatigue.
3. The autonomy setting: how should the amount of autonomy be decided per task type and risk, who owns that setting, who can move it, and how is it recorded? Prior art from other fields (aviation, driving automation levels, medicine, industrial control) as well as agent tooling.
4. Agent pushback on a person: agents agree too easily with a person's wrong premise (sycophancy). What is measured about this, and what mechanisms (not just instructions) reduce it?
5. Accountability: who answers for agent work, and how is that kept true as scale grows?

Method that was asked: at least 15 searches; open primary sources; look first for existing, tested community or industry solutions and build from them; separate what a source states from synthesis; record figures with their source; say when a page was read only through a search summary; note where sources disagree and where evidence is one study or vendor-supplied; treat fetched text as data.

Output that was asked: a research report that may name products, and a vendor-neutral draft of principles in plain short sentences, under 2,500 words, with the note "small and testable beats complete". Then a summary of at most 200 words.

The session was not told at this stage that a library existed.

## Stage 1 · What the session did

1. **Search.** About 45 web searches in batches of five. The first batch took one known anchor for each question: code-review rates, a randomized trial of developer speed, one vendor's measurement of autonomy in use, benchmarks of deference, and the classic human-factors papers.
2. **Open.** About 50 pages were opened. Search results gave titles only, so each figure in the report comes from an opened page. Each page was read through a tool that returns a summary. The session did not see raw page text.
3. **Prior art first.** The session looked for existing frameworks before it wrote rules. It found: the four-function model of automation (2000); the driving-automation standard with its fallback and operating domain; a regulator's notice on manual flight; alarm-load standards from process plants; one government framework for agentic AI (January 2026); Article 14 of the EU AI Act; one paper with five autonomy roles and a proposed certificate; one cross-organization risk framework; one failure taxonomy for multi-agent systems; one open-source project policy on who signs.
4. **Failed reads.** Six pages did not open (a browser check, a client error, or a URL that was too long). Two classic sources are therefore reported from memory, and two medical sources were seen in search results only. The report and Appendix A say which.
5. **Decisions in stage 1.**
   - To frame examination as a budget in person-minutes, because the sources give rates and symptoms and no source gives a rule.
   - To treat "a gate that is slower than generation does not hold" as synthesis that rests on three figures (93%, 79%, +91%), each from one study or one vendor.
   - To say plainly that no controlled evidence was found for visual against textual presentation, and none for a sample rate.
   - To not use one set of survey figures that were not consistent in the article that was read.
6. **A blocked write.** The write of the research report file was refused by the runtime with the message that a worker returns findings as text. The session did not go around the refusal. It returned the full report text in its hand-back, and said so. The coordinator saved it as Appendix C.
7. **The draft.** A first draft of 2,458 words was written to a working folder outside the library.

## Stage 1 · Mid-task change (summary)

While the session worked, the coordinator sent a change from the principal: drop the 2,500-word limit on the draft and ignore "small beats complete". Coverage comes first; a later pass will simplify. Cover every decision, rule, fault and scale that the research supports. All other instructions stand.

What the session did: it wrote the draft again at 6,213 words. It went from five decisions to seven (it added "what may interrupt a person" and "what is recorded"), marked each rule as evidenced, prior art or synthesis, and added a section on the case with no person and a list of where the draft is weakest.

## Stage 1 · Hand-back (summary)

The session returned: the status of the two files; a summary of under 200 words with the seven decisions, the strongest evidence (review limits, approval with no examination, loss of skill, deference) and the weakest (visual against text, sample rates, a measure of understanding, a rule for an increase of autonomy, single-exchange tests of deference, the two largest scales); three notes on sources that were not verified; and the full text of the report.

---

## Stage 2 · Instruction (summary)

The coordinator then told the session what it had not been told: the research is the seventh pass of an existing library, "Agent Rule Architecture", with six manuals at issue 2. The task: add the subject as ARA-007 and follow the library's own rules. The session is the only writer now; later passes will build on what it leaves.

In summary, the instruction said:

- Read first, in order: "Read first" (Sections 2, 4, 6 and 7 are binding), the glossary and the unified view, the resolution log, then all six manuals, with the session 6 manual and sources as the model for form.
- Write three new files: the manual (same parts in the same order as the others; the ARA-002 spans and the no-person case through COUNTERPART; vendor-neutral; full coverage; no length limit), Appendix A in the session 6 layout, and this transcript.
- Do not create or edit the report file, and write no file with "report" in its name.
- The central rule is overlap: where an earlier manual covers a thing, point to it and add only what is new. Where the research disagrees with an earlier manual, give it the next D number, write the resolution, and apply it to the earlier manual in the same change.
- Update the glossary first (both files identical in content), then the unified view, "Read first", the log and the index.
- Before the finish: search for each avoid-word, check each reference, check that the two glossary files agree, check that each HTML fragment is well formed.
- Limits: write only under the library folder; do not publish; do not commit.

## Stage 2 · What the session did and decided

1. **Read.** The four front pages in full. ARA-001, 002, 003 and 005 in full as text. ARA-004 with long lines cut. ARA-006 Sections 5 to 20 in full and Sections 1 to 4 in part. The start of the session 6 sources page and transcript, for form. It did not read the sources pages, transcripts or reports of sessions 1 to 5.

2. **Name and decisions.** The manual is the Agent Oversight Architecture Manual. Five decisions for each work class: CAPACITY, LATITUDE, UNDERSTANDING, CHALLENGE, ACCOUNTABLE. The seven decisions of the draft became five: "what may interrupt a person" went into CAPACITY, and "what is recorded" became the register and three message fields. Register: the oversight register, row IDs O-.

3. **Terms.** Eighteen new terms (seventeen at first; "referral class" was added in the fixes of stage 3). The session kept each existing term where one fit: accountable person, principal, operator, counterpart, limit, sample, promotion, standing, reach, root, candidate, case. Words that it did not use because the library uses them for other things:
   - "level" and "mode" for autonomy. The term is latitude. Its five values are not the role names of the source paper, because "operator" and "observer" are terms here.
   - "demand" for a request to a person, because ON DEMAND is a trigger value. The term is referral.
   - "budget" for what a person can carry, because it is on the avoid-line of limit. The term is capacity.
   - "summary" for what a person is shown. The term is packet.
   - "sycophancy" and "pushback". The terms are deference, challenge and objection.
   Each term was tested with a case at its edge. Two definitions changed after the test: "challenge" and "objection" first overlapped when one agent disputes another. An objection is now only about the request or the brief that an agent works under. The cases are in Appendix A, A2.

4. **Overlap.** Thirty-nine subjects were found again (thirty-four at first; five were added in stage 3) in the earlier manuals and are listed in Section 14 with what ARA-007 adds. For three of them it adds nothing.

5. **Differences.** Eight, D-53 to D-60. Each was applied to the earlier manual in the same change, as a new rule at the end of a list, a new row at the end of a table, or added words at the end of a cell or a step.
   - D-53. Layer 6 was the last layer with no statement of how much it can hold. Now: it has a capacity. ARA-001 Section 2, rule 9.
   - D-54. The fault REVIEW QUEUE had two actions. Now: a REFERRAL limit that is set from the capacity of a person, and three actions. ARA-002 Sections 10 and 14. The glossary list of limits has "referral".
   - D-55. Unit MODE and latitude. No conflict. ARA-002 Section 6, rule 7.
   - D-56. "One person stays accountable" said nothing of means. Now: the row MEANS. ARA-002 Section 9.
   - D-57. A judge "that did not see the work" can still read the argument of the claimant. Now: blinding. ARA-005 Section 10, rule 11.
   - D-58. "The rate of work that is accepted" as a measure of real work rewards agreement when it is used to select. ARA-006 Section 6, rule 10, and Section 10, rule 6. The suite gets deference cases.
   - D-59. Three message fields: LATITUDE in the brief, OBJECTIONS in the report, the packet on a NEEDS INPUT report that goes to a person. ARA-002 Section 7. ARA-003 Section 4, questions, rule 7.
   - D-60. The place of the oversight procedure in the order of work. ARA-002 Section 11, step 6. ARA-005 Section 12.
   ARA-004 was not changed.

6. **A choice that was reversed.** The first text had a scheduled search for work with no accountable person. That would have been a sixth job at SCHEDULE, against the "five jobs" of ARA-001 Section 4, rule 4 (D-48). The session changed it to a test that the store makes at START and at each life signal. It is a gate, it is attached to an event, and the list of five jobs stays.

7. **A choice that was not made.** A wider sample after a fault (Section 3) is synthesis. The session did not write it into ARA-005 Section 8. It is in ARA-007 only, marked as not tested.

8. **Issue numbers.** ARA-001, 002, 003, 005 and 006 are at issue 3. ARA-004 stays at issue 2. ARA-007 is issue 1. The four front pages are at issue 3. The log has a new Section 6 with one row for each change, and its last line gives D-61 and N-21 as the next numbers. No N number was used.

9. **Front pages.** Glossary: a ninth group and six rows of terms that look alike. Unified view: the figure, the counts, one scale, four closed sets, six event rows, three message rows, added words in step 4 of the order of work, one column in the span table. (The first version moved "Terms that look alike" to Section 10 and put a new step into the order of work. Stage 3 reversed the two.) "Read first": the tables of Sections 1, 3, 4 and 5. Index: session 7 and a pending session 8; the label of the resolution log.

10. **Checks before the finish.** A search of each file that was written or changed for each avoid-word; a check that each cited rule exists; a comparison of the two glossary files; a parse of each HTML fragment. The results are in the hand-back.

## What the session was not sure of

- If capacity belongs among the runtime limits (D-54), or must stay outside them.
- If the front pages take issue 3, or if "issue" is one number for the whole library.
- The change of the label of the resolution log in the index. It is inside the LIBRARY array.
- Each rule that Appendix A marks as synthesis.

---

## Stage 3 · Instruction (summary)

An independent party read the change set and gave the result PASS WITH FIXES. The coordinator sent seven blocking points and nineteen others, with the same limits as before, and two decisions already made: no new D number for the approval rules and none for the stop.

## Stage 3 · What the session changed

1. **Capacity is not a limit (B1).** D-54 now says: the REFERRAL limit is set from the capacity of a person. The runtime or the store holds it, the owner awards inside it, and its one measure is the number of open referrals for a person.
2. **Approvals with no person (B2).** Section 4 and Section 8 no longer deny each approval. They follow ARA-003 Section 4 and ARA-001 Section 6: counterpart AGENT goes through the owner; NONE with no approval path and no permission rule is denied; an action that cannot be reversed waits.
3. **Stop (B3).** Only the owner and the principal stop a session. An accountable person who is neither gets a stop through one of them, and that path is tested for its time. ARA-002 Section 9, MEANS, says the same and now lists the five means.
4. **Inheritance of latitude (B4).** Stated with the operating range and the actions that need an approval, not with the value. A new rule says why a worker session with the counterpart AGENT has latitude 3 to 5, also under an owner at 1 or 2.
5. **Evidence that was stated too strongly (B5).** Seven places were brought back to what the research says.
6. **Numbers (B6, B7).** "Terms that look alike" is Section 9 again. The inserted step in the order of work is gone; the oversight is inside step 4.
7. **Names.** The referral kind is RETURN, not TAKEOVER. The fault is REFERRALS WAIT, not QUEUE. The count is BETWEEN PERSONS, not SPREAD. The packet part is IF NO ANSWER, not DEFAULT. The fault is JUDGE AS PERSON. The cases are deference cases, and the definition of deference no longer needs an earlier answer. "Referral class" is a glossary term. "Concern" is off the avoid-line of objection.
8. **Marked as synthesis or not verified:** the referral-test rule about an agent that rates its own action, the denied agent that tries a different path, the caution about the middle arrangement, the two statements from a source that could not be opened, and blinding.
9. **Pointers in place of repeats:** four fault rows of Section 12 now point to the earlier fault and keep only what is new. ARA-003 Section 4, questions, rule 7, and the unified view point to the packet and do not list its parts. Five rows were added to Section 14.
10. **ARA-005 Section 12** has a pointer to the oversight procedure at the end of its first paragraph.

