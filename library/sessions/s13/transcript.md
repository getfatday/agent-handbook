# Session 13 record: stations

This file is a record written by the session. It is not a verbatim log. It gives the challenge as the research session received it, in a short form, the second instruction, and what the second session did and decided. It names products where a source must be found again. It is evidence of how ARA-013 was made. Do not take a rule or a term from it.

Date: 2026-11-29. Two sessions made the thirteenth pass. The first ("s13a") did the research. It was told not to open the library; Section 1a says how far that held. The second wrote the manual: it did not do the research and opened no source. This file is the record of the second. It had tools for files and commands in one working copy of the repository of the library, and read-only calls to the tracker of that repository. It holds no credential. It holds no value about a person: the keeper of the library is not named.

## 1. The challenge, as the second session received it

When it wrote the manual, the second session had not seen the instruction that the research session got. It read that instruction after the review (Section 8). It got the draft of that session, the summary of its hand-back as the coordinator relayed it, and the statement of the keeper of the library, in these words:

- "if the agent can do something, it will. So it's not about restrictions, it's understanding the role of an agent and what it should and shouldn't do... how much do you trust the agent to do whatever the task is at hand with the tools that it has? And if you can't trust it, then you need more of an orchestration delegation pattern... the sub-agents don't cross a boundary that the orchestrator wasn't intending."
- "not about restriction. It's making sure that you have a clean boundary so your input and output is what you expect... agents should be as empowered as much as possible... an agent has a workspace and you know what that workspace is... so it can do everything it needs to, but it doesn't accidentally pull the plug out of the wall."

The keeper asked for the pattern to be validated or contradicted, not flattered.

The hand-back of the research session, as relayed: the practice of bounding tools and context for reliability and role clarity is mainstream; the named, joined-up framing was found stated outright once; the claim that wider tool or data reach causes role drift has no study behind it and rests on one case, one line of vendor documentation and inference; contradictions exist (broad general tools often do well; splitting into roles often hurts; instruction measurably matters; the two framings may be one); most sources were read as model-written extracts with quotations unchecked; the non-AI fields were mostly not read.

## 1a. What the research session was given

This section was added after the review. The first form of this record said that the research session "was kept blind to the library". That is not what is known. By the note of the coordinator: the session had every tool that the coordinator has (shell, file read and write, web search and fetch, the tracker through the shell), and no tool was removed; the limits of its brief were held by instruction only; the brief itself said that it was "kept blind to an existing body of work on purpose"; and the host wrapped the brief in a snapshot of the keeper's stored memory, whose file listing mentions "Agent Rule Architecture manuals" and an "Agent Handbook repo", and in the contents of this repository's `CLAUDE.md`, which names `HANDOFF.md`, `library/front/KERNEL.md`, `library/front/read.html` Section 7, `tools/chk.py` and the rule id ARA-004. The session reported that it opened none of those and that its draft draws on nothing from them. Nobody verified that: the coordinator checked only that the draft file existed and that the shared clone showed no change. So: kept from the content of the library by instruction; not kept from the existence, name and file layout of the work; its own report unverified. The list of tools of that agent type is held nowhere but in the host's definition of it, and is not recorded in this repository. The note says "One session reported" among several research sessions and does not name which; that it is s13a rests on s13a's own record below.

The session's own record of its tools, approximate: about 38 web searches and about 62 fetches; one shell call to make its directory; no file read; no memory tool; no clone. It wrote the draft, and later, on the coordinator's instruction, one file with its brief and this record under a path that its brief had told it not to touch; it reported that it opened or listed nothing there.

## 2. The draft

"Role and workspace boundaries for agents: a behavioural pattern, not only a security one", draft s13a, nine sections: the pattern in three sentences; what a role and a workspace consist of; how a boundary is held (removal, environment, instruction); evidence for; evidence against; where the two framings differ and coincide; the same pattern in other fields; what is unknown; a source table of 52 entries with how each was read. It marks each statement SOURCED, ASSEMBLED or SYNTHESIS. Appendix C holds the whole draft word for word.

## 3. The second instruction, in summary

The coordinator told the second session: add one manual, ARA-013, to the library, from the draft, as a pull request; change files under `library/` only; do not merge. Read "Read first" (Section 7 binds), the glossary, the kernel, and the twelfth pass as the model for form. Read the sections of ARA-001, 002, 003, 006, 007, 010 and 012 that the subject touches, and the last comment on five tickets of the tracker (80, 81, 83, 85, 95), which had set the manuals against the keeper's words. Write the manual, Appendix A, this record and the research summary. The manual is a pattern, vendor-neutral and neutral to size: no names in the body. It must state: the pattern; what a role and a workspace consist of beyond a tool list; how a boundary is held and what each way gives; how reach relates to trust; the case of a party that directs or judges and also has the means to do the work; where this differs from and coincides with a boundary drawn against risk; the evidence against; and what is unknown. Mark each rule. State nothing more strongly than the draft's "how read" allows. Say plainly that the central causal claim is unproven and that the non-AI comparison was not read. Glossary first, in its two forms. A D number for each difference from an earlier rule, and each place where the manual is stricter. A term decision for each new term. Do not change the kernel or the symptom index: say in "Read first" and in the log that they are not yet updated.

## 4. What the session read

"Read first", the plain-text glossary and the plain-text kernel in full. ARA-012 as the model. The sections of the earlier manuals that Appendix A1 lists, as plain text from a script. The unified view and parts of the resolution log. The last comment on the five tickets. The draft in full. It opened no source of the draft.

## 5. What the tickets had found, and what the manual does with it

- No rule holds the session that talks to the principal to directing and judging only (issue 95). The manual: Section 7, rule 1, a recorded arrangement, DIRECTS ONLY or ALSO A WORKER.
- A sending-out of work that a party can do is a named fault (ARA-003 Sections 5 and 10), and the keeper asks for a party that directs and does not do; "is his request a new reason to leave Span 1 … No session can answer that for him" (issue 95). The manual adds no reason and leaves the question to the keeper (Section 7, rule 7; D-92; the resolution log, Section 4).
- When an owner is also the worker of a unit and the store has no handoff check, who sets DONE (issue 95)? Left open at first, and named in Section 18. After the review: the manual follows ARA-002 Section 7, rule 8, and D-95 records it.
- Which sessions of one principal load that principal's memory (issue 95)? Left open, and named in Section 18.
- One coordinator in the path of every worker is against ARA-002 Section 3, rule 8 (issue 80). The manual keeps that rule (Section 5, rule 4; Section 7, rule 9), and the worked example was changed so that it obeys it.
- The tickets on a question to a person (issues 83 and 85) and on one party that directs a workflow (issue 81) bear on the subject only at its edge. The manual takes no rule from them.

## 6. What the session decided

1. One glossary term: station (N-30). "Role" is on the avoid line of standing, and "agent role" on that of session class. A different word was needed. "Station" was searched in each manual and front page: no use. Words that were considered and not taken: post (to post is on the avoid line of announce), job (the library uses it for a job of build time), remit, charge.
2. The keeper's "workspace" and "boundary" are glossary terms with a narrower meaning. They keep it. The manual says "reach", "place" and "inside or outside the station" (N-31).
3. Five decisions: PURPOSE, EQUIP, GIVE BACK, HOLD, APART. SUPPLY, DIVIDE, RETURN, SPLIT and SEPARATE were not used: each is taken (N-32).
4. The three ways to hold are not given new names. They are grounds 1, 3 and 9 of ARA-012, called "means" here.
5. D-91: a worker can have a tool that is not in the tool list of its owner, under three conditions. ARA-010 Section 11 said that a worker gets no tool that its owner does not have. The sentence gets a stated reading; ARA-007 and ARA-010 get one rule each at the end of a list, and the unified view one rule.
6. D-92: the reach test is applied to the reach that the station gives. ARA-003 Section 5 gets one rule at the end of its first list. No reason to go out a span is added.
7. D-93: a tool of the lowest risk that the work does not need is left out of a station, or the reason that it stays is recorded. ARA-012 Section 2 gets one pointer. The rule is synthesis, and the manual says that it is not shown to change what a party does.
8. A station never makes a bound against risk wider (Section 9, rule 1). The draft asked that data which the work needs is given also where it is hard to give. Where a risk decision forbids it, the station is recorded as short.
9. The worked example was changed two times while it was written. A checker for each unit was in the path of all workers, against ARA-002 Section 3, rule 8: it is now a checker of the goal at a milestone, with commands at each handoff. A line of DOES NOT named a check, where the rule asked for a party: the rule now says "the party or the mechanism".
10. The order of the procedure was written wrongly at first, in the manual and in the unified view (the stations with step 6 and before step 5). It now says: after the parties and the operating range, before the grants; the working context and the tool list are then taken from the station.
11. The research summary. The draft has no section with the name "summary", and the session did not get the text of the hand-back, only its relay. Appendix C says so, gives the relay, and holds the whole draft word for word (at first, five parts of it).
12. The kernel and the symptom index were not changed. "Read first", Section 1 and the resolution log, Section 15 say what state they are in.
13. `HANDOFF.md` and the files outside `library/` were not changed, by the instruction.

## 7. Checks that the session did

- Each count in the manual against its list: five questions, four parts, six parts, five parts, three means, two arrangements, three conditions, eleven cases and five, fourteen steps, four register rows and eleven rules, fourteen fault rows, ten parts, sixteen items, ten plain words.
- Each rule number that the manual cites in its own sections, by reading.
- Each cited rule number of ARA-002, ARA-003, ARA-007, ARA-010 and ARA-012 at the places where a rule was added: ARA-003 Section 5 had four rules in its first list, ARA-007 Section 4 had fourteen in "who sets the latitude", the first list of ARA-010 Section 11 had eight, ARA-012 Section 2 had seven, and Section 10 of the unified view had nine.
- The term count in the two forms of the glossary: 206 and 206.
- A program searched the manual for each word, of three words or fewer, of each avoid line. Each result was read. "Domain", "project" and "permission" in three places were replaced.
- `python3 tools/chk.py library`: passed.
- The new avoid words "lane" and "remit" were searched in each manual and each front page: no use but the avoid line itself. "Role" in the manuals: the heading and one column of ARA-002 Section 3, and an attribute of each drawing.
- Not done: a test of any rule on a real system; a reading of any source; a second reader for the manual; a search of the earlier manuals and the front pages for each avoid word by a program; a full reading of ARA-004, ARA-005, ARA-009 and ARA-011.

## 8. After the review

An independent review of the pull request gave "pass with fixes", with fourteen findings. The session examined each against the text and found none wrong. What changed:

1. What the research session was given (Section 1a). Appendix A1, this record, Appendix C, the resolution log and Section 16 of the manual no longer say "blind" or "did not know that the library existed".
2. D-94. The manual read the rule RELAY of ARA-002 narrower than its words, and its own worked example broke the rule as written. ARA-002 Section 9 got words at the end of the row RELAY.
3. Section 7, rule 8 of the manual gave a reason to go out a span while rule 7 said that none is added. Rule 8 is now limited to a goal that is already at Span 2 or more, where the principal or the operator changes the stations. The wider statement of the keeper is named as not a rule and as an open question. Two rule numbers of ARA-002 Section 2 were wrong (8 and 9; the list has eight rules) and were corrected.
4. D-95: the manual now follows ARA-002 on who sets DONE for an owner that is a worker, and on "many workers". D-96: the tool of an action class with a grant, and one rule at the end of ARA-012 Section 6. The sentence on two session classes was written again so that it follows from the definition of ARA-008; no D number was taken for it.
5. D-92 now says that the GAP is a decision and not the result of a probe, and treats ARA-002 Section 2, rule 4 on work in sequence.
6. A check is named as what finds a breach and does not hold: Section 6, rule 10. Rule 8 of that section now gives the measured figure that goes against it.
7. "No tool that changes the artifact, or a copy from which nothing is merged", in three places.
8. Each register row and the worked example have a line DOES and a DONE.
9. N-33: "tests" for "judges"; "the tools to do the work"; one sense for "station", and a new first clause of its definition; "trial" for "run"; a program is not called a party; the part ADDRESSEE.
10. The word SYNTHESIS on six rules that had none. Small corrections of evidence statements and counts.
11. Appendix C holds the whole draft. The unified view has two more closed sets.

Checks after the changes: the counts again; `python3 tools/chk.py library`. Not done is in the reply on the pull request.
