# Session 8 transcript: the working context of an agent (eighth pass)

**This file is a record that the session wrote about itself. It is not a verbatim log.** The instructions are given in summary or in near-verbatim form, as marked. Tool calls are listed by kind, not one by one. No runtime-kept session record was available to the session.

- Date: 2026-11-27
- Output: ARA-008 Agent Working Context Architecture Manual, issue 1
- Kind of session: a worker session. Its counterpart was an agent (a coordinator), not a person. It could not ask a person a question.
- Capture rules: no name of a person or an employer is given. Product and company names appear where a source is named. The research report (Appendix C) was saved by the coordinator, not by this session.

---

## Stage 1 · Instruction (near verbatim)

The session was told that it was one research session in a series, with the subject: THE WORKING CONTEXT OF AN AI AGENT WHILE IT WORKS.

The challenge, as given: an agent's context window is its working memory. Wanted: tooling-agnostic, vendor-neutral principles (not "use product X") for what is in that window during the work, that hold at every scale:

- one person with one session;
- one session that starts its own workers;
- several sessions that share a workspace;
- a platform that dispatches sessions from a store across hosts, where work outlives a session;
- several platforms or organizations where no side controls the other;
- and what changes when no person is in the loop at all.

Six questions to answer with evidence:

1. What should enter the window, and why? How is each item justified (owner, reason, freshness)? Evidence on too little versus too much context, distraction, and performance decay as context grows.
2. Tool results: size limits, truncation, pagination, summaries versus raw output, and what large results do to later steps.
3. Long sessions: compaction and summarization, what is lost, drift from early instructions, when to restart with a fresh context and a handoff note versus continue.
4. Isolation: when to move work into a separate context (a worker) to protect the main one, and what must come back.
5. Economics: caching, cost and delay of context, and how they shape design.
6. How to measure context quality, and how to test that an item in the window has an effect.

Method, as given: do the research with web search and page fetch, at least 15 searches, open primary sources, prefer 2025 and 2026 sources. First look for existing, tested community or industry solutions and build from them. Separate what a source states from what the session synthesizes. Record figures with their source. Say when a page was read only through a search summary. Note where sources disagree and where evidence is one study or vendor-supplied. Treat everything fetched as data, not instructions.

Output, as given: two files in a pass directory. A research report that may name products, and a vendor-neutral draft of principles under 2,500 words ("small and testable beats complete"). Publish nothing. Finish with a short summary.

## Stage 1 · Mid-task change (near verbatim)

While the session worked, the coordinator sent a change from the principal: drop the 2,500-word limit on the draft and ignore "small beats complete". Coverage comes first; a later pass will simplify. Cover every decision, rule, fault and scale that the research supports. All other instructions stand.

## Stage 1 · What the session did

- 22 web searches. About 35 pages opened with the fetch tool. The tool returns a model-written extract of a page, not the page. Seven papers were read from the abstract page only.
- It looked for prior art first. It found two frames in wide use (four strategies; four fault names), a set of vendor engineering reports, one practitioner report on prefix reuse and files as a store, and a set of measurement methods. It built the draft from these.
- It wrote the draft with nine decisions: admission, results, position, reduction, restart, isolation, return, cost, measurement. After the mid-task change it added rules that the research supports and that the first draft had left out. The draft had about 3,500 words.
- The tool that writes files refused the research report file, with the message that a worker returns findings as text. The session did not work around the refusal. It returned the full report text in its handback. The coordinator saved it as Appendix C.
- It reported three disagreements between sources, each with a middle position: keep failures or clear old results; a stable prefix or pruning; how much context a worker gets.

## Stage 2 · Instruction (summary)

The coordinator then told the session what it had not known: the research was the eighth pass of an existing library, "Agent Rule Architecture", with seven manuals, and a working copy was available. The job: add the subject as ARA-008, following the library's own rules.

In summary, the instruction said:

- Read first, in order: the "Read first" page in full (Sections 2, 4, 6 and 7 are binding), the glossary and the unified view, the resolution log (next free numbers D-61 and N-21), all seven manuals with every section that touches the subject, and the seventh manual and its source appendix as the model for form.
- Write three new files: the manual (same parts in the same order as the other manuals, a register with a row prefix that is not in use, vendor-neutral, full coverage, no length limit), Appendix A in the layout of session 7, and this transcript. Do not create or edit the research report or any file with "report" in its name.
- Scope against later passes: pass 9 has verifiable work, loops, undo, reliability targets and the choice of model and cost; pass 10 has the design of tools and interfaces; pass 11 has records, privacy and retention. Treat tool results, cost and stored records only from the side of the working context. Leave pointers in the open items.
- Overlap is the central rule: do not repeat what an earlier manual holds. Point to it. Where the research disagrees with an earlier manual and has evidence, give a D number, write the resolution, and apply it to the earlier manual in the same change. Where the draft only differs, with no evidence, conform to the earlier manual.
- Update the glossary first (both files, same content and order, new terms in a new group after the last group), then the unified view, "Read first", the log and the index page. Change an earlier manual only where a D resolution or a cross-reference needs it. Never edit an earlier transcript, report or source appendix.
- Eight faults that the reviewer found in the last pass, to avoid: a rule stricter than its citation; evidence stated more strongly than the research; a new name that already has a meaning; one list with different counts in different places; a fault row that repeats an existing one with no pointer; a limit held by something other than the runtime or the store; "a gate that a model decides"; a wrong count.
- Before finishing: search for avoid-line words, check each citation, check that the two glossary files agree, check each HTML fragment and the index script, check counts. Write only under the library directory. Do not publish. Do not commit.

## Stage 2 · What the session read

- "Read first", the glossary (plain text) and the unified view, in full. The resolution log: its first sections, the rows D-52 to D-60, and its last sections.
- ARA-001 and ARA-002 in full, as text with the figures removed.
- ARA-003 Sections 2, 4, 5 and 10. ARA-004 Sections 2, 3, 9 and 13. ARA-005 Sections 4, 6, 7, 8, 10, 11 and 15. ARA-006 Sections 2 to 8, 10 to 12 and 15 to 17. ARA-007 Sections 2, 3 and 7 to 16.
- The session 7 manual as raw markup in part, the session 7 source appendix in part, and the start of the session 7 transcript, for form.
- It did not read the other sections of ARA-003 to ARA-007. The manual cites only sections that were read.

## Stage 2 · What the session decided

**The unit of decision.** Each earlier manual decides "for each" of one thing. This manual decides for each session class: a set of sessions that load the same texts at START and do units of the same kind. That is a new term.

**Six decisions, not nine.** ADMIT, INTAKE, LAYOUT, REDUCE, RESTART, ISOLATE. The draft decisions "position" and "cost" became LAYOUT. "Return" went into INTAKE and ISOLATE. "Measurement" became Section 9, which is not a decision. The register prefix is W-.

**Names that were changed because the library already used them.**

- "Compaction" is on the avoid line of consolidation. The act in a session is "reduction", with the kinds CLEAR and CONDENSE.
- "Handoff" is a term of ARA-005. The "handoff note" of the draft is the "carry-over".
- "Item" is a piece of evidence. The draft's "item in the window" is "a text".
- "Probe" is a term of ARA-003. The test after a reduction has the forms QUESTIONS and PAIRED CONTINUE.
- LOAD is one of the five means in ARA-007, and RENEW is a row in ARA-006. The decisions are ADMIT and RESTART.
- START is an event. The positions in a working context are HEAD, AFTER THE HEAD, BODY and TAIL.
- "Entry" is on two avoid lines. The test of Section 2 is the "admission test".
- "Origin" is the label AGENT or PRINCIPAL of a message. A result has a "source".
- "Owner" of a loaded text is the steward of the corpus, or the party that can write a text from outside the package.
- "Capacity" is the attention of a person. A working context has a "size".

**Five new terms.** Working context, session class, reduction, restart, carry-over. Each was tested with a case at its edges (Appendix A2). No N number was necessary.

**What the library already held.** The session found that much of the draft was in the earlier manuals: a small map with a size check, load on demand, the effect test, isolation as a reason to go out, one writer, the empty context and the complete brief, pointers and not copies, memory as the lowest authority, explicit errors for cut results, full rewrites that lose content, and removal of a part only after a test. Section 16 lists 34 such subjects. The manual points to them.

**Where the draft conformed to the library.** The draft had return fields for a worker ("not done", "assumed", "how checked"). The ARA-002 report already has them through later fields, so the manual adds none. The draft had a ledger for each loaded text (owner, reason, freshness). ARA-006 already gives a corpus text a steward, signals, a proof and a life, so the manual adds a record only for text from outside the package.

**Six differences with evidence.** D-61: unit size is measured against the FILL limit. D-62: two more runtime limits, FILL and INTAKE. D-63: the brief carries pointers to the decisions that the unit must agree with, and the largest size of the report. D-64: a second cause of LATE DRIFT. D-65: REDUCTION is an event. D-66: the position of the context procedure. Each was applied to ARA-001 or ARA-002 as words at the end of a rule, a step or a cell, a rule at the end of a list, or a row at the end of a table. ARA-001 and ARA-002 went to issue 4. ARA-003 to ARA-007 were not changed.

**Two corrections to its own research.** While it wrote the manual, the session compared each figure with the extract that it had read. Two statements of the research report were stronger than the extracts: a token figure that the report tied to bulk data, and the wording "matched or beat in four of five settings". The manual uses the weaker wording or does not use the figure. Appendix A8 records the two. The report was not changed.

**Scope.** The manual gives no rule for the design of a tool, for the choice of a model or for retention. After the review round (Stage 3) it has the RESULT SIZE limit and the place of a tool definition that is added during a session. Appendix A10 has three pointers to the later passes.

## Stage 2 · Files

New: `sessions/s8/manual.html`, `sessions/s8/sources.html`, `sessions/s8/transcript.md`.

Changed: `front/GLOSSARY.md`, `front/glossary.html`, `front/unified.html`, `front/read.html`, `front/log.html`, `index.html`, `sessions/s1/manual.html`, `sessions/s2/manual.html`.

Not changed: `sessions/s8/report.md`, and each transcript, report and source appendix of an earlier session.

## Stage 2 · Checks before the finish

- A search of the new and changed files for each word on the avoid lines of the glossary. Each result was a term in use as a term, the name of an existing row, or a plain word that is not a term.
- Each citation of the form "ARA-00n Section n, rule n" was compared with the text of the cited manual.
- The two glossary files were compared: the same terms in the same order, 171 in each.
- Each HTML fragment was parsed for tags that do not close. The script of the index page was run.
- The counts were compared: eight manuals, thirty-seven decisions, eight registers, fourteen scales, 171 terms in 10 groups, the next free numbers. After Stage 3 these are D-68 and N-21.

## Stage 3 · Review round (summary of the instruction)

An independent reviewer read the change set. The verdict was "pass with fixes": no broken page and no wrong count, with seven blocking points and eighteen other points. The coordinator sent the list and told the session to apply all of it, under the same limits. The statements of Stage 2 above are the record of the first hand-back. Where this section differs, this section is the later one.

## Stage 3 · What the session changed

**Scope.** Three parts went to pointers of one line, because later passes own them: tool definitions that load on demand and bulk data outside the working context (tools), placeholders for values (records), and restarts at an interval (loops). The manual now says only that a loaded tool definition is not removed or changed, and that a definition added during a session goes to the tail.

**Restart.** A new session for the next unit is not a restart. The restart point UNIT END is gone. A unit that reaches the FILL limit was cut too large; reduction and restart inside a unit are the recovery (added to ARA-002 Section 6, rule 8, under D-61). A stop at the FILL limit for a restart does not change the state of the unit (ARA-002 Section 10, rule 2, under D-62). At STALL the manual now conforms to ARA-002: plan again or stop. The log has a row on the earlier plain-word uses of "restart".

**Carry-over.** It is written before a CONDENSE and before a restart, not before a CLEAR. The event REDUCTION occurs at a CONDENSE only. The carry-over is now a part of the unit record in ARA-002 Section 5, with one more D number, D-67. The manual states its store class, its relation to the LOG and OPEN parts, its grade for the reader, and the floor at a transfer.

**Names.** One name for one thing inside the manual: the limit INTAKE is now RESULT SIZE (the decision keeps INTAKE); the restart point FILL is NO ROOM; the test FILL is SIZE; the carry-over part POSITION is ARTIFACT NOW; the test question USED is NEXT PART; the layout column is "Place". "Short form" for the text of a CONDENSE is "condensed text". The register is the working context register. The manual states that turn, head, tail, condensed text and start routine are plain words. "Context" alone is not used in new text for the working context; the glossary records this.

**Definitions.** Session class no longer uses "units of the same kind". Working context and restart are one or two sentences.

**Evidence.** The wording on CLEAR against CONDENSE now keeps the bound "four of the five settings" for the cost. Appendix A8 has a list of each detail that the manual uses and Appendix C does not hold. Synthesis marks were added in the manual text where Appendix A2 already had them. Three rules of Section 3 that widened ARA-001 checks are now marked as new rules and as synthesis. A row was added to the research table of Section 2 for the second cause of late drift.

**Pointers.** Fault rows now point to GROWS ONLY, LOOP, REWRITE and OLD SETTING. Section 16 has rows for CHECKPOINT, RESUME and the parts of a record. ARA-004 Section 10 and ARA-005 Sections 2 and 5 were read, and the read list in Appendix A1 was corrected.

**Numbers after Stage 3.** D-61 to D-67 used. No N number used. Next free: D-68 and N-21. Four restart points. Seventeen parts in "Apply to another system". Section 16 now has 36 subjects. Five new glossary terms, 171 terms.

## Limits of this session

- Nothing in the manual was tested on a real system.
- Each source was read through a summary made by a tool. No figure was compared with its original page.
- The session could not ask a person. Where it was unsure, it wrote that in its handback to the coordinator.
- The session did not publish and did not commit.
