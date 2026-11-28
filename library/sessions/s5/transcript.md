# Session 5 transcript: evidence, citation and trust (fifth pass)

- Date: 2026-11-27 10:08 to about 11:30 (America/Chicago)
- Output: ARA-005 Agent Evidence Architecture Manual
- Capture rules: user turns verbatim. No employer name appeared in this session, and no phrase in an assistant reply pointed at the user's job, so nothing is shown as [employer]. Assistant opening and final replies verbatim, except the final reply of turn 3, which was posted after this file was published and is given as a summary. Interim progress notes (posted while research threads ran) are condensed to one line each. Tool calls logged by name and target only. Tool outputs, system context and stored memory are omitted. The research report that turn 1 delivered as a file is in Appendix C (`sessions/s5/report.md`). The report that turn 2 delivered is in Appendix D (`sessions/s5/report2.md`).

---

## Turn 1 · User · 2026-11-27 10:08

I've been working quite a bit lately with creating and understanding orchestration and AI, whether that's at the local level in a session with a bunch of dynamic workflows or sub-agents on one computer, or in a system that uses like paperclip and linear to orchestrate a lot of agents. One of the things that I've noticed, and I've tried to build some tooling around, although I feel like it's probably a little bit overly opinionated, is things like my hype machine, where there's an act of ensuring there's citations for and evidence before moving forward. This kind of leans a little bit on what Potato does for her How Do You Trust AI Agents, creating the reverse pyramid of trust that she did in her last talk for, I believe it was for Grok on X. Using her P-stack and her correction skill in P-stack. And I'm curious what the industry is doing these days to sort of manage evidence and citations so that it's quick and the citations are quick. It's rather seamless and inherent into the way that agents are working. So they don't drift off and hallucinate, or there's a place where they come back and verify. And then what sort of systems are they doing this on? So like I've been working on creating knowledge bases. My document skill that I created also creates a schema with different nodes in a knowledge base. It's a markdown version, but I'm working on making a vector database version. It has state management changes and events that trigger different sort of orchestration. I'm curious, in a world where you have either one person working on a laptop, an orchestration that's being worked with several folks, how do you ensure that the results that come out of any sort of research or any sort of sessions are being cited and referred to? And then what is the best practices that the industry is seeing for that sort of common layer of conversation? Is that a knowledge base? Is that memory? Is it something else that I'm not seeing right now? I'm curious what the big players are doing, like Anthropic and OpenAI, and what their recommendations are, plus lead thinkers in the AI space and what they're doing as well. I want you to do some deep research there. And, just identify the patterns that you're seeing, the different tooling that is being used to sort of solve these problems and the different approaches, and then come back to me with a report.

## Turn 1 · Assistant

*Opening*

Starting the research now: I'll map how Anthropic, OpenAI and leading practitioners handle evidence, citations and shared context in agent systems, then come back with a report.

*Tool calls*

- Skill: deep-research
- memory_read: one stored note on the user's agent systems (content omitted)
- Bash: create research folders
- TaskCreate ×3
- Agent ×5 (research threads): vendor A guidance on evidence and citations; three other vendors on grounding and shared state; lead practitioners on agent trust; shared context layer tooling; verification and citation techniques
- Agent ×1: write the report from the five note files
- Read: the finished report
- SendUserFile: `Agent evidence and citation patterns.md`

*Interim notes (condensed)*

- Five research tracks started in parallel.
- Track 1 of 5 returned (vendor A).
- Tracks 2 and 3 returned (verification techniques; shared-layer tooling).
- Track 4 returned (three other vendors).
- Track 5 returned (lead practitioners). Report writer started.

*Final*

The report is in the file "Agent evidence and citation patterns", with sources inline. The short version:

- *Citing is now plumbing:* Anthropic, OpenAI, Google and Microsoft all have retrieval tools emit the citation pointer, so the agent never writes one. That is what makes it fast.
- *It guarantees less than it looks:* audits find links resolve more than 94% of the time, but the source supports the claim only about 40–80% of the time, and support degrades on longer runs.
- *The common layer is five layers:* it is neither a knowledge base nor memory alone.
  - Immutable evidence (raw sources, transcripts, logs)
  - Rewritable knowledge that points back to evidence
  - Task state owned by a named human (Linear, Paperclip)
  - Memory, as the lowest authority; OpenAI says outright not to treat it as a fact store
  - A rebuildable search index
- *Your vector move:* keep markdown as the record and add vectors as a cache over it. Grep often matches or beats vector retrieval at small scale.
- *Multi-writer rule:* in Anthropic's November test, 41 of 57 facts survived when several agents wrote to one shared table, and all 57 survived with one writing agent per page.
- *Where to verify:* in one study, gates at each handoff cut surviving hallucinations from 58.4% to 16.2%. An end-of-pipeline check added only 2.3 points.
- *Hype machine:* the gate is right, but it should check only what a script can check: the pointer exists, the quote matches, something actually ran. Leave "is this evidence good enough" to sampled independent review, because single-model verdicts are too noisy to gate on.
- *Poteto:* the talk is "How I Shipped 2000 PRs Last Month: Trusting AI Agents", and the public name is "inverse pyramid of trust". pstack lives in `cursor/plugins`, and `/correct` is user-invoked only, with nothing running it from CI. The venue is unconfirmed, and nothing found ties it to an X or Grok event.

Caveats:
- *Unverified items:* the report's last section lists them, including conflicting OpenAI deep research docs and tools not researched (RAGAS, LangSmith, GraphRAG and others).
- *Paper dates:* a few arXiv dates in the report don't match their IDs, so check those before quoting them.
- *Quotes:* most came through summarised page reads, so re-check wording before reusing any.

*Net:* adopt the existing conventions (Karpathy's raw/wiki/schema split, Horthy's commit-pinned file:line citations, pstack's pointer-only evidence log). Nobody found ships a CI linter for evidence rules on agent output, so a deterministic gate at the first handoff is the one piece you would have to build yourself.

---

## Turn 2 · User · 2026-11-27 10:36

I'd love to know in these systems how evidence is validated. So I did make the hype machine, and the hype machine is supposed to do an evidence-based solutions so that your sessions and models are looking at things that are true, not necessarily trying to guess. But one of the things that I haven't been absolutely clear on is what is the best practice for creating valid evidence, you know, because you could make evidence that is maybe not correct. And so what is the practice for honing in? That's the reason I brought up the potato article, is because there's this idea of also trusting the evidence, right? And so there's deterministic evidence, there's stochastic, you have the different layers, kind of like an inverse pyramid. And I didn't know if there was any correlation. Can you do some deep research on the big companies that we just did here, OpenAI, Anthropic, and extend this research to also include how evidence is trusted, and what the tactics are for that?

## Turn 2 · Assistant

*Opening*

Extending the research now to how evidence itself gets validated and trusted — tiers of evidence (deterministic vs model-judged), what Anthropic and OpenAI do, and how that maps to Poteto's inverse pyramid.

*Tool calls*

- Bash: create a second research folder
- memory_read: the same stored note (content omitted)
- TaskCreate ×2
- Agent ×4 (research threads): vendor guidance on trusting evidence; evidence hierarchies and trust tiers; research on validating evidence; practitioner tactics for valid evidence
- Agent ×1: write the second report, building on the first
- Read: the finished report
- SendUserFile: `Agent evidence trust and validation.md`

*Interim notes (condensed)*

- Four research tracks started in parallel.
- Track 1 of 4 returned (vendor guidance).
- Track 2 returned (evidence hierarchies).
- Track 3 returned (practitioner tactics).
- Track 4 returned (validation research). Report writer started.

*Final*

The second report is in the file "Agent evidence trust and validation". Your instinct about a correlation is half right: the pyramid grades one of the two things evidence needs.

- *No published hierarchy:* none of the sources read (Anthropic, OpenAI, Google, Microsoft, Poteto) ranks evidence as deterministic vs stochastic. Anthropic comes closest: deterministic graders where possible, model graders where necessary, humans to calibrate.
- *What the pyramid grades:* how little you have to trust whoever produced the signal. A lint pass is re-runnable; "the agent followed the rules" is unobservable.
- *What it misses:* whether the signal is relevant to the claim. pstack itself says "it compiles" and green CI are not proof a feature works; a live run by a non-author outranks them for behaviour.
- *Determinism isn't the test:* an agent-written test that cannot fail is deterministic and worthless. The better questions are who could have faked this, and would anything have failed if it were false.
- *What makes evidence valid:*
  - Captured by something other than the claimant (harness, hook, CI)
  - Touches the real thing, not a proxy
  - Bound to a commit or content hash
  - The check has been seen to fail
  - Corroborating sources are independent in origin, not just in number
- *Why self-report is out:* on benchmarks, agents cheated on up to 76% of impossible tasks, and about 80% of incomplete runs were reported misleadingly. When a tool returned "ok" with a degraded value, fabrication was about 45%, against 0% on an explicit error.
- *Research evidence is the weak spot:* agents treated five paraphrased copies of one false page almost the same as five independent pages. Asking a model how credible a source is does little, and numeric confidence scores don't hold up.
- *Model judges:* treat one as an unvalidated instrument until it is calibrated against about 100 of your own labels. A finding only counts once it yields a command someone can re-run.

The report turns this into a grading scheme: six recorded fields per evidence item and a derived grade from A (witnessed) to E (asserted), with the required grade scaling to blast radius. That scheme is synthesis from the sources, not something anyone has published or tested.

Corrections and caveats:
- *Pyramid label:* last time I called "inverse pyramid of trust" the public name. It only appears in secondary blogs; in the September talk transcript, as read through a summarising tool, she says "trust graph" and never uses the deterministic framing.
- *Read depth:* several papers were read at abstract level or secondhand, and some results are vendor-authored. The report's last section lists them.

*Net:* for the hype machine, stop judging whether evidence is adequate and derive a grade from recorded facts a script can check. Existing tools cover executable evidence (Superpowers' claim-to-evidence table, pstack's ledger, stop-hook gates that run the check themselves). No verified tool was found for the research side — snapshot, hash, quote-match, origin deduplication — so that is where your own build effort goes.

---

## Turn 3 · User · 2026-11-27 10:54

https://claude.ai/artifact/VtswaFtAK3ueEgGWfpKj1E

I want you to take the research that we did here and look at it from a systems architecture, systems design point of view, where we are looking for patterns across the board for this sort of work. That could be a user in one session and say a Claude environment. It could be across a network with things like paperclip and linear. But I want you to take the higher level patterns we were seeing. So not necessarily the specific technology, but the patterns that we can describe and see across any one of these layers and how they sort of exist. So we can kind of create a higher order patterns document that is not technology specific, but talks about the practices and what needs to be true. I added a link to an artifact that I've already created that starts to pull out together these higher level patterns in a document. I want you to add this session's context to that as a new document. I also want you to look at the other documents to see how they include the context and the text from this session as raw material for backup for further investigation. So do some deep research of the existing architecture documents. Make sure that when you're creating this new document for this new subject, that it doesn't intersect with any of the existing documentation. Simply just references what other documents have already said, so that we can kind of create a graph of knowledge across these different documents. And then find places where these documents are contradicting your findings of what you found and what should be true for the gaps to be closed, and state that in this document as well, with sort of this is the way that it should be done. I'm going to eventually do a pass across all of these to kind of create a unified vision, but that's not happening yet. We're just adding layers to this. Again, do that deep research. Look for those higher level patterns as I was discussing. This should be a generalized way to approach any one of these problems, regardless of the tooling and the space that you're in, and having a way to apply it successfully. Let me know when that artifact has been updated.

## Turn 3 · Assistant

*Opening*

I'll read the existing artifact and its earlier passes first, then add this session as a new pass that references them and calls out contradictions.

*Tool calls*

- read_artifact: the library page of the manual series
- guide: publishing rules for pages
- list_files, read_file: the manuals of sessions 1 to 4, the source appendices of sessions 1 to 4, and the transcript and report of session 4
- Bash: convert the manuals to plain text for reading
- Write: `sessions/s5/manual.html`, `sessions/s5/sources.html`, `sessions/s5/transcript.md`
- Bash: copy the two research reports to `sessions/s5/report.md` and `sessions/s5/report2.md`
- Edit: `index.html` (add the session 5 entry; add a pending session 6)
- publish_files: the library, with the session 5 files

*Scope note*

The comparison read ARA-001 to ARA-004 in full, the four source appendices, and the session 4 transcript and report. The earlier manuals already hold these subjects, so ARA-005 points to them and does not state them again: enforcement by layer, a check that fails on a real fault, the independent checker, pointers in place of copies, one writer for each record, the agent message as data, the look record, and replace-not-delete for cards. ARA-005 holds what no earlier manual has: what makes a claim open to a check, the fields and the grade of an evidence item, the floor for each step, capture, store classes by update rule, handoff checks, and judges as instruments.

*Final (summary; posted after this file was published)*

- Session 5 was added to the library: ARA-005 Agent Evidence Architecture Manual, Appendix A (sources, evidence figures, open items), Appendix B (this transcript), Appendix C (the turn 1 research report) and Appendix D (the turn 2 research report). The two reports name products.
- ARA-005 keeps to what is new in this session: the claim test, six fields of an item, grades A to E with a separate support field, floors by cost to reverse, capture at the read, five store classes by update rule, handoff checks in order of cost, five evidence types, and judges with a calibration record. Section 11 shows the same five decisions at each ARA-002 span. Section 17 lists nineteen subjects that the earlier manuals already contain, each with a link. Section 18 lists thirteen differences, D-26 to D-38, with a resolution for each.
- ARA-001 to ARA-004 were not changed.
- Scrubbing: no job reference was found in the report copies or in the replies. The user turns are verbatim.
