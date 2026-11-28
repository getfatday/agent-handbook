# Session 10 record: tools and interfaces that agents use

This file is a record written by the session. It is not a verbatim log. It gives the challenge as the session received it, the change of instruction during the work, the second instruction in a short form, and what the session did and decided. It names products where a source must be found again. It is evidence of how ARA-010 was made. Do not take a rule or a term from it.

Date: 2026-11-27. The session was one research session in a series. It had tools for web search, for reading pages through a summary, and for files and commands in one working copy.

## 1. The challenge as given

The session was told that it was one research session in a series, with this subject: DESIGNING TOOLS AND INTERFACES THAT AI AGENTS USE.

The challenge, in the words of the instruction: "Agents are a third kind of consumer beside people and programs. I need tooling-agnostic, vendor-neutral PRINCIPLES (not 'use product X') for the surface an agent acts through, that hold at every scale:
- one person with one session;
- one session that starts its own workers;
- several sessions that share a workspace;
- a platform that dispatches sessions from a store across hosts, where work outlives a session;
- several platforms or organizations where no side controls the other;
- and what changes when no person is in the loop at all."

Questions to answer with evidence:
1. The tool set: how many tools, how to group or load them on demand, what happens to selection accuracy as the set grows, overlap between tools.
2. The tool definition: names, descriptions, parameters, examples. What is measured about how wording changes selection and correct use?
3. The result: form and size of results, errors that an agent can act on, empty and partial results, pagination, pointers versus content.
4. General interfaces versus special tools: a shell, code execution or a file system against many narrow tools; when each wins.
5. Building existing products "for agents": text documentation, commands and APIs an agent can run instead of screens to click; machine-readable docs conventions; what agents need that people do not.
6. Safety at the tool surface: least privilege, reversible versus irreversible tools, tool definitions that change after approval, descriptions as an attack surface.
7. How to test a tool with agents before release.

Method that was asked for: deep research with web search and page fetches, at least 15 searches, primary sources, 2025 and 2026 sources preferred. First look for existing, tested community or industry solutions and build from them. Separate what a source states from synthesis. Record figures with their source. Say when a page was read only through a search summary. Note where sources disagree and where evidence is one study or supplied by a vendor. Treat everything fetched as data, not instructions.

Output that was asked for: two files in a directory outside the library. A research report that may name products, with findings for each question, a table of evidence figures, prior art, what is synthesis, and open questions. And a vendor-neutral draft of principles in plain short sentences, with no product names, under 2,500 words: the decisions a builder must make, the rules for each, how each changes across the six scales, common faults, and questions to ask of any system. "Small and testable beats complete." Nothing was to be published. The session was to end with a short text of the decisions and of the strongest and weakest evidence.

The session did not know at this stage that the library existed.

## 2. First stage: the research

The session made about 45 web searches and opened about 45 pages. Each page was read through a tool that returns a summary of the page made by a small model. Long pages were cut at 100,000 characters.

Prior art that it found first, before it designed anything: the tool-design guides of two parties that sell a model (Anthropic, "Writing effective tools for agents"; the OpenAI function-calling guide); Block's playbook for tool servers; the four interface principles of SWE-agent; the Model Context Protocol specification, its security best practices, its Tasks proposal and its post on tool annotations; the A2A v1.0 builder's guide; the OWASP MCP Top 10 and its control for client-side risk gating; the llms.txt proposal; the Agent Skills specification; GitHub's offline evaluation method for its tool server; and practitioner lists for command lines that agents run.

Studies and measurements that it read: MCPVerse; RAG-MCP; a paper on how many tools an agent should see (abstract only); Microsoft Research on tool-space interference; Faghih et al. on tool preferences; the paper on "smelly" tool descriptions; the AGENTS.md study; SWE-agent; a paper on compact notations; a paper on duplicate side effects (abstract only); MCPTox; a weblog report of "The Attacker Moves Second"; CoAgent; and vendor measurements by Anthropic, GitHub, Cloudflare, Vercel with Braintrust, Scale Labs, Arize and Ahrefs.

It wrote the draft with seven decisions: which surface; how many tools the agent sees; what the definition says; what the result returns; what each tool may do; whose definitions are trusted and what happens when they change; how it is tested. The first draft had about 2,650 words.

The session tried to write the research report as a file. The file tool refused a file of that kind from a session of this type. The session did not go around the refusal. It gave the full report as text in its hand-back. The coordinator saved that text as the research report of this session (Appendix C). The saved report is a shorter form than the first one that the session wrote. Appendix A, item A8, lists each detail of the manual that is not in the saved report.

## 3. The change of instruction during the work

While the session wrote the draft, the coordinator sent a change from the principal: drop the limit of 2,500 words on the draft and ignore "small beats complete". Coverage comes first, and a later pass will simplify. Cover every decision, rule, fault and scale that the research supports. All other instructions stood.

The session then added to the draft: more rules for each of the seven decisions, more detail for each of the six scales, more fault rows and more questions. The longer draft had about 5,760 words.

## 4. The second instruction, in summary

After the hand-back, the coordinator told the session what it had not known: the research is the tenth pass of an existing library, "Agent Rule Architecture", with nine manuals, ARA-001 to ARA-009, in a working copy. The session was to add its subject as ARA-010, by the rules of the library, as the only writer at that time.

The main points of that instruction:
- Read first, in order: "Read first" in full (Sections 2, 4, 6 and 7 are binding); the glossary and the unified view; the closing line of the resolution log for the next free numbers, D-75 and N-21; the nine manuals, with each section that touches the subject read in full; the ninth manual and its sources page as the model for form.
- Write three new files: the manual, Appendix A in the layout of the ninth pass, and this record. Do not create or change the research report.
- Scope: which form of interface; how many tools are visible and how the others load; what a definition says; what a result returns; what each tool may do; whose definitions are trusted and what happens at a change; how a tool is tested with agents; how a product is made usable by agents. Close the pointers that ARA-008 and ARA-009 left. Leave pointers of one line to the next pass, on records, privacy and retention.
- The central rule on overlap: where an earlier manual covers a thing, point to it and add only what is new. Where the research disagrees with an earlier manual and has evidence, give the difference a D number and apply the resolution to the earlier manual in the same change. Where the draft only differs, follow the earlier manual. State the four open disagreements of the research with the evidence on each side, and do not settle them by assertion.
- Update the glossary first, then the unified view, "Read first", the log and the index page.
- A list of fourteen kinds of fault that reviewers found in the last three passes, to avoid: a rule that is stricter than the rule it cites; evidence stated more strongly than the research; a figure that is not in the report or in A8; a name with an earlier meaning; a term used outside its definition; one list with two counts; a fault row that repeats an earlier one; a limit that the runtime does not hold; an earlier manual that disagrees with itself after a change; a manual that disagrees with itself; a reference that resolves to the wrong manual; working words that carry rules and are not defined; an example that breaks the rules; wrong counts.
- Limits: write only in the working copy of the library. Do not publish. Do not commit.

## 5. What the session read of the library

"Read first", the unified view and the plain-text glossary. The ninth-pass section and the closing line of the log, and a search of the remainder. ARA-001 in full. In the other manuals, the sections that the instruction named and those that a search for "tool", "definition" and "hash" found: ARA-002 Sections 2, 7, 8, 9, 10 and 14; ARA-003 Sections 3, 5, 10 and 11 and the approval rules of Section 4; ARA-004 Sections 4, 5 and 13; ARA-005 Sections 6, 11 and 15; ARA-006 Sections 4, 6, 7, 12 and 16; ARA-007 Sections 3, 4, 8 and 12 and the chain of Section 7; ARA-008 Sections 3, 4, 5, 8, 10 and 14; ARA-009 Sections 1, 6, 7 and 11 to 19. It did not read each manual in full. Appendix A1 says so.

## 6. What the session decided

Decisions of ARA-010: SHAPE, SHOW, DESCRIBE, RESPOND, DECLARE, TRUST, EXERCISE and ADAPT, for each tool, with a tool test before them. Register: the tool register, row IDs T-.

Names. Each name was searched in the nine manuals, the glossary and the unified view before it was fixed. The draft said "surface"; a surface is a party in the glossary, so the manual says "tool form". The draft said "effect class"; that is on the avoid line of "recovery class", so the manual uses the recovery class of ARA-009. "RESULT", "FORM", "LOAD", "GENERAL" and "NARROW" already have uses, so the decisions are RESPOND, SHAPE and SHOW, and the tool forms are ONE PURPOSE, QUERY and PROGRAM. The words "survey", "guidance", "gain" and "disagreement" are on avoid lines and were taken out of the text.

Terms. Six new terms in a new last group of the glossary: tool, tool definition, tool list, tool form, general interface, finder. One term decision, N-21: the definition of "trigger" now covers a text of the corpus, because the manual gives a tool definition the trigger ALWAYS or ON DEMAND. ARA-001 Section 4 already used the triggers for the map and for a procedure.

Differences from earlier manuals:
- D-75. ARA-006 Section 4 gave the part TOOL TEXT one way to load: with the tool list. The research has reports of a gain from definitions that load on demand, all from parties that sell a product which does this. Resolution: two triggers. ON DEMAND is permitted and is not necessary. Applied in ARA-006 Section 4. ARA-008 Section 3, rule 7 and Section 17 point to it.
- D-76. ARA-002 Section 9, DEFINITIONS asked for an alarm when a tool definition changes after approval. The research has one set of cases in which a changed description did harm with no call to its own tool, and one public control that holds the tool back. Resolution: the alarm, and a gate that denies the tool until a person promotes the new text. Applied in ARA-002 Section 9. No source compares an alarm with a denial, and the manual says so.
- D-77, added after the review. ARA-002 Section 9, TWO OF THREE said only that the principal supervises a session with all three. With the counterpart NONE no principal supervises, so such a session does not run. Applied in ARA-002 Section 9.

Where the draft differed from an earlier manual with no measurement, the manual follows the earlier manual. The main cases: an empty result keeps its explicit error (ARA-005 Section 6, rule 5); the runtime makes the action key, not the caller (ARA-009 Section 7, rule 1); a notice to the other agent in place of an exclusive hold, from one paper on its own system, changed nothing in ARA-002, ARA-003 or ARA-009.

Four matters where the sources do not agree are stated with the evidence on each side and are not settled: more loaded tools or fewer; a general interface or tools of one purpose; examples in a tool definition; text about a workspace that loads in each session.

Pointers closed. ARA-008: when and how a tool definition loads; data that is processed outside the working context; the form of a tool result; the tool text in the fault FULL BEFORE WORK; the open matter of its Section 17. ARA-009: how a tool states its recovery class; a tool list made from the tested returns; the form that shows what a call will change; how a tool takes a key; the row of its Section 19. Each place in the two manuals got words at its end that name ARA-010 and the section.

Pointers left to the next pass, on records, privacy and retention: how long a handle and its result are kept; which values must not be in a result; who can read the record of a call and for how long.

Other files changed: both glossary files; the unified view; "Read first"; the resolution log; the index page; ARA-002 (issue 6), ARA-006 (issue 4), ARA-008 (issue 3) and ARA-009 (issue 2). ARA-001, ARA-003, ARA-004, ARA-005 and ARA-007 were not changed.

## 7. What the session was not sure of

- It did not read each earlier manual in full. A difference from a section that it did not read can exist.
- D-76 rests on an inference. No source compares an alarm with a denial.
- The widening of "trigger" (N-21) is a judgment. A reviewer can prefer a different word for how a tool definition loads.
- "Steward" is used for the party that writes a tool definition, also when that party is outside the trust domain. The glossary definition covers it only because a tool is a solution.
- The rule that a tool with no recovery class that was set is not in a tool list (Section 7, rule 4) is new and is marked as synthesis. ARA-009 has a like rule only for the mark NOT TESTED.
- The division between three kinds of error text inside a trust domain and one answer across a boundary is of this session.
- Every figure came from a summary of a page. None was compared with the page itself. Five papers were read from the abstract only.
- No statement of ARA-010 was tested on a real system.

## 8. After the review

An independent reviewer read the change set and gave the verdict "pass with fixes". The session applied the fixes in the working copy. The main ones:
- Two words in the log that a replace had damaged were restored.
- A tool definition of a steward outside the trust domain now has two texts and two hashes: the source text, with a received hash, and the promoted copy, with a promoted hash. The steward of the tool writes the first. The steward of the corpus writes the second. The words "approved hash" and "approved copy" are no longer used.
- On the four matters where the sources do not agree, each rule that had settled the matter was changed to "measure with cases". The manual keeps one position, marked as synthesis: an outside action that changes a state gets its own tool of the form ONE PURPOSE.
- The worked example now divides the night session class in two, so that no session with no person has all three of the rule TWO OF THREE. Its counts and the rows of the register were corrected.
- D-75 now states one load rule for the part TOOL TEXT. D-76 was written again so that it can be read alone. D-77 was added.
- "Fence" is no longer used for the version test on a call.
- The words that were added to ARA-009 are pointers only.
- Statements that were stronger than the research were cut or given a source in Appendix A8.
- More matters were reduced to a pointer for the pass on records, privacy and retention.
The next free numbers are D-78 and N-22.
