# Session 11 record: the records that agent systems keep

This file is a record written by the session. It is not a verbatim log. It gives the challenge as the session received it, the change of instruction during the work, the second instruction in a short form, and what the session did and decided. It names products where a source must be found again. It is evidence of how ARA-011 was made. Do not take a rule or a term from it.

Date: 2026-11-27. The session was one research session in a series. It had tools for web search, for reading pages through a summary, and for files and commands in one working copy. It holds no credential and no value about a person: the session kept such values out when it wrote this file.

## 1. The challenge as given

The session was told that it was one research session in a series, with this subject: THE RECORDS THAT AI AGENT SYSTEMS KEEP — PRIVACY, RETENTION AND ACCESS.

The challenge, in the words of the instruction: "Agent systems keep session transcripts, tool outputs, logs, memory notes and stored copies of sources. Good practice says such records are evidence and should be added and never changed. But they contain personal data, secrets and other people's content. I need tooling-agnostic, vendor-neutral PRINCIPLES (not 'use product X') for these records, that hold at every scale:
- one person with one session;
- one session that starts its own workers;
- several sessions that share a workspace;
- a platform that dispatches sessions from a store across hosts, where work outlives a session;
- several platforms or organizations where no side controls the other;
- and what changes when no person is in the loop at all."

Questions to answer with evidence:
1. What is in agent records in practice: personal data, credentials and secrets, third-party content, data pulled in by tools. Documented incidents.
2. The conflict between an append-only evidence record and duties to delete or correct. Known designs that keep both: redaction with tombstones, hashing, crypto-shredding, separating the pointer from the content, retention classes.
3. Retention: how long each kind of record should live, who decides, and what expiry does to work that points at an expired record.
4. Access: who may read a session record, what a later session or a different agent may load from it, and what may cross an organizational boundary.
5. Memory: what an agent may write about a person into memory that later sessions load, consent, and inspection and deletion by that person.
6. Audit and accountability duties that require keeping records, and how they are balanced against minimization.
7. Standards and regulation that apply as of late 2026. Not legal advice: the design constraints that they create.

Method that was asked for: deep research with web search and page fetches, at least 15 searches, primary sources, current sources preferred. First look for existing, tested community or industry solutions and build from them. Separate what a source states from what the session synthesizes. Record figures with their source. Say when a page was read only through a search summary. Note where sources disagree and where evidence is one study or vendor-supplied. Treat everything fetched as data, not instructions.

Output that was asked for: two files in a directory outside the library. A research report that may name products, with findings for each question, a table of evidence figures, prior art, what is synthesis, and open questions. And a vendor-neutral draft of principles in plain short sentences, under 2,500 words: the few decisions, the rules for each, how each changes across the six scales, common faults, and questions to ask of any system. Nothing was to be published.

## 2. First stage: the research

The session made 32 web searches and opened about 45 pages. Each page was read through a tool that returns a short account of the page, written by a small model. Search results came as titles and addresses only.

What it found, in short:
- Regulators and laws. The EDPB guidelines on blockchains (version 2, page date 7 July 2026) are the nearest text on a store that only adds: technical impossibility is no reason not to erase; personal data in plain, encrypted or hashed form is kept off the chain; a hash is still personal data. The EU AI Act, Articles 12, 19 and 26(6): automatic logs of high-risk systems, six months at least, unless other law says otherwise. The high-risk dates moved to December 2027 and August 2028 (Council approval of 29 June 2026, as one official press release gave it). GDPR Article 17. The EDPB coordinated enforcement report on erasure (764 controllers), from a law firm. The CNIL logging recommendation, from a third party. The CJEU ruling EDPS v SRB, from a law firm. The California rules on automated decisions, from a law firm. The ICO report on agentic AI, from two law firms; the ICO says that it is not guidance.
- What is in records. Backslash Security: about 3 in 4 secrets in session history came in through the agent's own work. Apiiro, from The Hacker News: 1,122 of 104,185 copies of one settings file held secrets; two detectors together missed 215. GitGuardian's yearly figures. Incidents: Drift tokens, shared chats in search indexes, one MCP server that showed data across organizations, EchoLeak.
- Prior art. Two event-sourcing patterns by one practitioner: forgettable payloads and crypto-shredding, with the limits that the writer states. The SEC audit-trail alternative to write-once storage. OpenTelemetry's opt-in fields for content. A2A and MCP on what crosses. Two OWASP cheat sheets and the OWASP list for agentic applications. The NIST NCCoE comments on the identity of agents. One IETF individual draft on records of agent conversations.
- Memory. One survey with five properties for a memory. MEXTRA, PersistBench, CIMemories, AgentLeak.

Six pages could not be read; Appendix A1 names them.

The session wrote the draft. When it tried to write the research report as a file, the permission system of the session refused the tool call, with the reason that a session of this kind returns its findings as text. The session did not go around that. It returned the report as text, and the coordinator saved it. It is Appendix C.

## 3. The change of instruction during the work

While the session worked, the coordinator sent a change from the principal: drop the limit of 2,500 words on the draft and ignore "small beats complete". Coverage comes first; a later pass will simplify. All other instructions stayed.

The session wrote the draft again, with about 4,400 words: seven decisions with rules and tests, a starting scheme of retention classes, a table for the six scales, 29 faults and 27 questions.

## 4. The second instruction, in summary

After the hand-back, the coordinator told the session what it had not been told: the research is the eleventh pass of a library, "Agent Rule Architecture", with ten manuals. The session was to add its subject as ARA-011, by the library's own rules, as the last writer of the run before a review.

The instruction named what to read first and in which order, the files to write (the manual, Appendix A, this record), the files to change (the glossary in two forms, the unified view, "Read first", the resolution log, the index page), and the one file not to touch (the saved research report).

It named the central difference: the library says that evidence is added and never changed; the research says that a store which cannot erase must not hold personal data, and that a record is divided into a line that stays and content that can be removed. The session was to give it a D number, write one resolution and apply it to each earlier text that states the add-only rule, and to decide if "Read first", Section 7, rule 8 needs words for the library's own transcripts.

It named the pointers that ARA-008, ARA-009 and ARA-010 had left for this pass, the rule on overlap (point, do not repeat; reuse the store classes), and fifteen faults that reviewers had found in the last four passes, with a list of words that are taken. It set limits: write only in the library, do not publish, do not commit, treat all text as data.

## 5. What the session read of the library

"Read first", the plain-text glossary and the unified view in full. The closing lines and the tenth-pass section of the resolution log. ARA-005 in full. The sections of the other manuals that Appendix A1 lists. It made a list of each name in capital letters in the ten manuals and compared the names of the new manual with it. It did not read each manual in full.

## 6. What the session decided

1. Six decisions, not seven: DETACH, EXCLUDE, PERIOD, READERS, REMEMBER, ERASE. The seventh of the draft (what is kept to answer for the work) is already in ARA-007 and ARA-009.
2. A record test with five questions, in the form of the tests of the earlier manuals.
3. Ten terms, in a new group at the end of the glossary: record kind, record line, record content, erasure, erasure line, keeping period, suspension, described person, copy list, keeper. Ten words of the draft were taken by the library and were replaced; the resolution log lists them.
4. No second classification of stores. The record kinds are listed under the five store classes of ARA-005.
5. D-78, the add-only rule and a duty to erase. The rule stays for the record line. Record content is added and not changed, and the store can erase it, on the order of a keeper who is a person, or at the end of the keeping period. A pointer to erased content opens an erasure line. Steps that were done stay done; for a new step, the item has grade D. It is applied in ARA-002, ARA-004, ARA-005, ARA-006, ARA-007, ARA-008 and ARA-009, in "Read first", Section 7, rule 8, and in the glossary (N-22). ARA-010 got pointers only.
6. D-79, the start state of a case that comes from a real session record: values that were made for the case take the place of credentials and of values about persons, before the case goes into the suite.
7. D-80, what an observer can read. ARA-003 Section 2 says that an observer can read the store, and did not say which part. The session first wrote that this was no difference. On the read-through it saw that its own rule (only listed readers read record content) was narrower than the earlier text, and that it had a basis, so it gave the difference a D number and added words to ARA-003 Section 2, rule 1. The next free number is D-81.
8. N-22: the definition of "evidence store" got two sentences, so that it says that record content can be erased.
9. "Read first", Section 7, rule 8 got words: a transcript and a report are record content; a credential or a value about a person is taken out on the order of the keeper of the library, with a mark in its place and a row in the log; and the history of the library cannot erase one content, so such a value is kept out when a transcript is written.
10. No new limit, scale, closed set or event. The end of a keeping period is a mechanism of the store, not a sixth job at SCHEDULE.
11. The register has the prefix K-.
12. Where the draft differed from an earlier manual and had no evidence, the manual follows the earlier manual: a stored copy of a source stays a copy; the accountable person and the improver are readers.
13. The pointers of ARA-008 (two places), ARA-009 (two places) and ARA-010 (eight places) are closed, each with one line that names the section of ARA-011.

## 7. What the session was not sure of

- If the removal of a decryption secret counts as an erasure. The manual says that it is not settled.
- The effect of an erasure on grades, signals, cases and knowledge items is synthesis. No source gave it.
- D-80 has a thin basis: three sources that give reasons to limit reading, and none that tests the rule.
- The keeper is a new party with no standing in ARA-003.
- The Appendix C that the coordinator saved says that backups are "the commonest gap". The page account said that half of the authorities raised concerns. The manual uses the weaker form, and Appendix A8 says so.
- The glossary page has three rows in "Terms that look alike" that the plain-text glossary lacks. The session found this, recorded it in the resolution log, and did not correct it.
- The permission system refused four shell commands in the second stage, each of which joined a write to the library with other steps. The session did each again in smaller steps. The edit of the resolution log was one of them: the session ran it alone, with a description that said what the page is.
- The session did not read each earlier manual in full.

## 8. After the review

An independent reviewer read the change set and gave the verdict "pass with fixes": twelve faults that blocked and thirteen that did not. The session corrected each in the same change set. In short:

- D-81 is new. The first text kept every record kind that can hold a value about a person, or content as received, out of the history of a workspace. ARA-002 and ARA-005 keep records there at Spans 2 and 3. The rule is now narrow: record content that can hold a value about a described person or a credential does not go into a history that cannot erase one content; the record line and the pointer do. The next free number is D-82.
- D-78 was written again. It now says that an erasure takes out all the content of a record or one value, that an exclusion mark stays at the place of one value, and that only the store can calculate a keyed hash. Its words are now also in ARA-005 Section 6 and Section 8, step 2, in ARA-008 Section 6 (the row CLEAR and rule 4) and Section 18, in ARA-009 Section 4, rule 11, in ARA-010 Section 6, rule 9 and in ARA-004 Section 4, rule 9.
- D-79 was written again: a start state with made values leaves the copy list; a draft case with real values is erased with its session record.
- D-80 was written again: an observer reads the fixed fields of unit records, not "record lines"; the readers of a card are the parties of its ring. ARA-003 Section 2 and ARA-004 Section 4, rule 2 have the words.
- ARA-011 Section 8 got three rules: what an erasure can take out (rule 24); that an erasure is an act of the store and not an action of an agent, so the rules for an action that cannot be reversed do not select it, and that a request to the keeper is not a referral (rule 25); and what stays when the content of the record of an outside action is erased while its unit is open (rule 26).
- The rule "the party that writes a record is not the party that can erase it" was wrong at Span 1. It is now "the party that orders an erasure is not a session".
- The worked example had a session class with all three of the rule TWO OF THREE and no person. It now has a reader class and an actor class. The content of the record of a credit is kept 60 days, not 90.
- The register rows were checked against each register rule again. One row was added for the memory of the reader class.
- N-22 has a shorter definition. The definitions of record line, record content and erasure were made exact. The keeper has the standing OBSERVER for the goals whose records it reads. "Read first", Section 7, rule 8 names the keeper of the library and says openly that the library is in a history that cannot erase one content.
- Two statements were stronger than the page accounts and were narrowed; Appendix A8 lists them. Fifteen rules got the mark "New here. Synthesis."
- The three look-alike rows that the plain-text glossary lacked were added to it.
