# Session 3 transcript: control, counterpart, reach and view (third pass)

- Date: 2026-11-27 08:34 to about 09:30 (America/Chicago)
- Output: ARA-003 Agent Control Architecture Manual
- Capture rules: user turns verbatim. No employer name appeared in this session; phrases in assistant replies that pointed at the user's job are shown as [employer]. Assistant opening and final replies verbatim, except the final reply of turn 2, which was posted after this file was published and is given as a summary. Interim progress notes (posted while research threads ran) are condensed to one line each. Tool calls logged by name and target only. Tool outputs, system context and stored memory are omitted. The research report that turn 1 delivered as a file is in Appendix C (`sessions/s3/report.md`).

---

## Turn 1 · User · 2026-11-27 08:34

One thing that I've noticed when I try to connect separate agents together, say Instinct with Duet versus Muse versus local Claude Code sessions through my agent bus, that it's very often hard to get those sessions to work together and know a couple of things. One, the Claude Code session starts to assume that there's a human in the loop instead of an agent in the loop to try to have a conversation back and forth with it. I've noticed times where a surface level agent like Instinct, if it can actually go into my Outlook, might hand off work to my laptop to look something up on the Outlook. Not necessarily because it's more efficient, it's not, but because in that context it's assuming that it should go to the laptop for said work. And then sometimes it's very hard for get these sessions to communicate with each other. I'm guessing that they are all sort of primed and set up for a single human in the loop interaction where it's me with the session. But I'm curious if there is, with all these systems, sort of a best practice to have agentic systems that know how to speak agent to agent or agent to human in a process. I think that it's very confusing for these systems in the setup that I've created, and maybe it's a bit of an anti-pattern, or maybe it's a configuration issue, but the tooling too that I would want an agent to have, say let's say I have a local Claude Code session that is being managed remotely by paperclip, and then the tickets or the conversations are happening from Instinct. It feels like these systems have a hard time knowing who's in control. And so maybe it's just a configuration issue, but I'm wondering if there's any industry best practices for kind of how do you integrate these systems, make sure that the system, tries to do the job themselves. However, instead of being overly eager and trying to do everything themselves, knows how to offload to another system when needed. Now, maybe that's an MCP, maybe that's like a sessions MCP, but it's hard to know that. My inkling is it is some form of sessions MCP where the agent bus or the agent in charge, let's say it's the Instinct talking to me on a particular task as a human in the loop, is then the kind of orchestrator is a strong word because it's reaching across other systems, but I think it's cross-network orchestration. But I would also imagine that these agents also need like a view into remote sessions so that they can start to have more meaningful conversations, which leads me to believe that, maybe whoever that orchestrator is needs some form of an MCP service or a way to see all the live sessions, see if a session is active or not, sort of do a TLL on the session. But again, the priority here is, how do you kind of set it up so that any node, whether that's a local session, Duet, Instinct, Muse, what have you, knows that it's a session in charge, and then the other sessions don't all start to pop up. That's the other thing I'm getting is like Duet and Muse all start to take on tasks that were not part of the initial Instinct loop, and so they're all trying to help, and now I have all these sessions trying to like take over a task. So I wonder if there's any patterns or industry standards or best practices of recent research that's been done like this to kind of how do you combat it? How do you make these systems work fluently with each other? What sort of patterns exist there already for systems like this where a different node may be in charge of a task, and that's well understood. Anyway, I'm just curious if you can do some deep research to find out what there's out there today, and let me know what strategies and tactics folks are taking.

### Tools

- Skill: deep-research
- Memory read: notes on the agent systems area
- Bash: create research_notes and reports folders
- Task list: research, write report, check and deliver
- Agent (research): agent interop protocols and standards (33 tool calls)
- Agent (research): ownership and orchestration patterns (35 tool calls)
- Agent (research): agent-versus-human counterpart and delegation decisions (48 tool calls)
- Agent (research): session registry and tooling (55 tool calls)
- Agent (research): multi-agent failure research (45 tool calls)
- Agent (writer): final report from the five notes files
- Read reports/Multi agent control and handoff patterns.md
- Bash: check two report claims against the research notes
- SendUserFile: Multi agent control and handoff patterns.md

## Turn 1 · Assistant

*Opening*

Digging into this now: I'll pull what's known about your current bus setup, then research the published patterns for agent-to-agent control, handoff, and session visibility.

*Interim progress notes (condensed)*

- Research started in five threads: protocols; ownership patterns; agent versus human counterpart; session visibility; evidence.
- Threads reported back one at a time (evidence, protocols, ownership, counterpart, session tooling); no findings were relayed until all five were in.
- All five finished; the report was written from the combined notes and checked.

*Final*

The report is in "Multi agent control and handoff patterns.md". Short version: it's both an anti-pattern and a configuration problem, and a sessions MCP fixes the smaller half.

- *Pile-ons are an ownership problem.* Every agent reads and writes the same board as you, so nothing is ever awarded to one of them. Every framework surveyed keeps a single "active agent" pointer, but none of those cross product boundaries. Linear has the model natively (agent as delegate, human as assignee, sessions only on mention or delegation), and the likely leak is that your agents bypass it by signing in as you through the stock connector.
- *Over-delegation is the routing rules.* "Always send X to the laptop, don't try first" is the form Anthropic's own prompting guidance says causes over-delegation. The fix is a reachability test: do it here if a tool here can reach the resource, probe once, then delegate.
- *Human-in-the-loop behaviour is configuration.* Claude assumes a human may be present unless the operator says otherwise. Claude Code has documented flags for unattended runs, typed results, and hooks that catch question-shaped endings. No vendor documents wording for "your caller is an agent", so that paragraph is yours to write.
- *Your registry mostly exists.* Claude Code can now list, message, spawn and stop sessions across machines, and Paperclip has atomic issue checkout. Neither crosses your personal/[employer] account boundary, so the only build is a thin per-host adapter. Paseo and Cyrus are the two existing projects to evaluate first.
- *Skip* standing up A2A servers, AGNTCY, Temporal, and any group-chat topology.

Two caveats matter most:

- The Linear-bypass diagnosis is an inference from Linear's design, not something Linear states.
- Whether Paperclip's Claude Code adapter passes extra CLI flags wasn't checked, and the worker-profile fix depends on it.

Net: fix who may act and why (ownership, routing rules, worker profile) before who can see whom. The first three are wording and configuration; the registry bridge is the only code.

---

## Turn 2 · User · 2026-11-27 08:57

https://claude.ai/artifact/VtswaFtAK3ueEgGWfpKj1E

Okay, this is great, thank you. So what I'm looking for is a sort of system level design and patterns that will work at any layer of our architecture, whether that's across the network of agents or agents running in a single session. All these parameters still apply. All of the sort of best practices and rules to use versus what to avoid still apply. In 2 other sessions, I wrote similar architectural documentation. I want you to do the same here. I don't think I spoke anything about work, but I also want you to save this conversation as raw text to this new architectural document that you're creating that covers this area. But also I want you to do some deep research on the architecture that's been created so far in the sessions that were mentioned there, just to see if there's any overlap and duplicated content. Ideally, we would try to shore up and have this additional document be focused on truly what is unique about this session, or update, amend any of the other architectural documentation. Actually, don't update any architectural documentation. I'm going to do a sweep that tries to combine all architectural documentation to a single view later. So let's keep it faceted on this, but you can say so-and-so is already covered by this documentation and give a brief summary and then a link to it in the other documentation if there's repeated material. The goal would be not to repeat. Also check if there's any divergent content that doesn't agree with this session in those other architectural documentations and sort out what the right path forward is in the document that you make. Do some deep research there, and then let's update and add a 3rd section to this document.

### Tools

- Skill: docs (the link is a multi-file page, not a doc; no docs call was made)
- Artifact read: index.html
- Artifact guide: pages
- Task list: read earlier manuals, map overlap and divergence, write session 3 documents, publish and check
- Artifact read_file: sessions/s1/manual.html, sessions/s1/sources.html, sessions/s2/manual.html, sessions/s2/sources.html
- Artifact read_file: first 70 lines of sessions/s2/transcript.md, first 40 lines of sessions/s2/report.md
- Artifact list_files
- Bash: working copy; scrub job phrases from the report copy
- Write: sessions/s3/manual.html, sessions/s3/sources.html, sessions/s3/transcript.md
- Edit: index.html (session 3 menu entry)
- Bash: render check
- Artifact publish_files: session 3 files and index.html

## Turn 2 · Assistant

*Opening*

I'll open the existing architecture artifact first to see how the two earlier sessions are structured and what they already cover.

*Method note*

The comparison with sessions 1 and 2 was done by reading the two manuals and their source appendices directly. No web research and no research threads were used for this turn; the web research is all from turn 1. The session 1 transcript was not read.

*Final (summary; posted after this file was published)*

- Session 3 was added to the library: ARA-003 Agent Control Architecture Manual, Appendix A (sources, evidence figures, open items), Appendix B (this transcript) and Appendix C (the turn 1 research report, with product names).
- ARA-003 keeps to what is new in this session: standing and award, counterpart, reach, and view. Section 12 lists thirteen subjects that ARA-001 and ARA-002 already contain, each with a summary and a link. Section 13 lists eleven differences with a resolution for each.
- ARA-001 and ARA-002 were not changed.
- Scrubbing: four job phrases in the report copy and one in the turn 1 reply are shown as [employer]. The user turns are verbatim.
