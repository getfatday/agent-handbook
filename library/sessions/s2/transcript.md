# Session 2 transcript: agent coordination and orchestration (second pass)

- Date: 2026-11-26 20:13 to 2026-11-27 08:24 (America/Chicago)
- Output: ARA-002 Agent Coordination Architecture Manual
- Capture rules: user turns verbatim. No employer name appeared in this session; phrases in assistant replies that pointed at the user's job are shown as [employer]. Assistant opening and final replies verbatim. Interim progress notes (posted while research threads ran) are condensed to one line each. Tool calls logged by name and target only. Tool outputs, system context and stored memory are omitted. The two research reports the replies refer to as attached files are superseded by the combined report in Appendix C (`sessions/s2/report.md`).

---

## Turn 1 · User · 2026-11-26 20:13

I'm looking for a sort of best practices or industry standards for how to create an agent-to-agent systems across several different agent orchestration models. So if I were to take the most simplest term, right, you could have a single session that is running something like Claude Code, like this one, and in the process it might create subagents, it might create a dynamic workflow that has also subagents, where the main session acts as the orchestrator that is sort of encapsulated. You could have an agent with an agent team, and those teams are running back and forth and having a conversation. Typically there's still a sort of main orchestrator agent that is managing everything. You could have a system like Paperclip, where Paperclip gets requests, it acts like an orchestrator, the orchestrator then hands off that work to a different session. That session, just like this one here, could have subsessions and create a network. I could have an agent that is trying to communicate to another agent, let's say from something like Instinct or Duet or Muse to Paperclip, and it needs to relay back and forth conversations to the tasks that it needs its Paperclip's agent swarms to do. What is the common way for those communication protocols to happen? It seems like there's, basically a disruption in barriers. I've seen cases where they recommend tunneling to SSH. I know that Claude has sort of a agent communication protocol where it can send messages back and forth between sessions. I know that some agents will use emails to have conversations back and forth. I want you to do some deep research looking at sort of the best practices of what Anthropic's most recent research says for managing agent swarms and these sorts of communications, and then do some deep research across industry standards for how do you manage agents that are across different sort of orchestration platforms, right? If you consider Claude Code, Claude, Codex, Cursor, other LLM models and orchestrators, things like Paperclip or Hermes. What is the best way if you had a bunch of these systems to get them to communicate together? Or what are the options that are available? And what is the industry standard? Do some deep research and let me know what you find.

### Tools

- Skill: deep-research
- Bash: create research_notes and reports folders
- Task list: research, write report, check and deliver
- Agent (research): Anthropic multi-agent guidance (40 tool calls)
- Agent (research): open agent interop protocols (57 tool calls)
- Agent (research): cross-vendor coding agent orchestration (84 tool calls)
- Agent (research): agent messaging transports and substrates (52 tool calls)
- Agent (research): multi-agent security and reliability (70 tool calls)
- Agent (writer): final report from the five notes files
- Read reports/Agent to agent communication standards.md
- SendUserFile: Agent to agent communication standards.md

## Turn 1 · Assistant

*Opening*

I'll research Anthropic's current multi-agent guidance and the cross-platform agent interop standards (MCP, A2A, and the rest), then map them onto your orchestration tiers.

*Interim progress notes (condensed)*

- Research started in five parallel threads: Anthropic's guidance, open protocols, cross-vendor orchestration, transports, security and reliability.
- Threads reported back one at a time; no findings were relayed until all five were in.
- All five finished; the report was written from the combined notes.

*Final*

The report is attached as "Agent to agent communication standards.md". There is no single industry standard for agent-to-agent communication; only some layers are settled.

- *Agent to tool:* MCP is the actual standard. The July 2026 revision made it stateless, and long-running work moved to a poll-based Tasks extension.
- *Agent to agent:* A2A 1.0 (March 2026) is the leading candidate, now under the same Linux Foundation body as MCP. Microsoft and AWS ship it; we found no native support from Anthropic or OpenAI, and among coding harnesses only Gemini CLI uses it, as a client.
- *Driving a coding agent:* Zed's Agent Client Protocol is the de facto driver layer (46 agents listed), but it is local stdio only and is not peer messaging.
- *Orchestration:* no standard exists. What works across vendors is an issue tracker for assignment and status, git and PRs for the work product, and one CLI adapter per harness. Paperclip, Linear's agent sessions and GitHub agent assignment all work this way.
- *Anthropic's guidance:* start with one agent and add more only for context isolation, parallelism or specialization. Hand off through files, keep one writer per artifact, and use a separate verifier. Multi-agent runs cost roughly 3-10x a single agent.
- *Claude session messaging:* cross-session messaging is shipped and on by default in Claude Code, but it only connects your own Claude sessions. Reaching other machines needs a claude.ai sign-in and Remote Control, which is off on Team and Enterprise until an owner enables it, so it likely won't reach your [employer] laptop.
- *Transports:* email works anywhere but is an open prompt-injection path. We found no authoritative source recommending SSH tunneling or tmux for agent traffic. Queues assume every agent can reach a shared broker.
- *Security:* treat every peer-agent message as data with no authority, because published injection filters fail under adaptive attack.

Two corrections to older assumptions: `codex mcp-server` has been removed, and `claude mcp serve` exposes Claude Code's tools only, not its agent loop.

Some of this is thinly sourced. The Paperclip heartbeat details come from a third-party mirror of its docs, and the cross-platform relay recommendation is our synthesis, not something a source states. The report's last table lists what is experimental, in preview or unverified.

Net: your Linear plus Paperclip setup already matches what the industry does in practice. The gap is the message format, not the transport: a small envelope with task ID, sender, reply address, typed status and artifact links.

---

## Turn 2 · User · 2026-11-26 20:40

I think there's another layer that I want to add to this in the way of orchestration and planning. So I know that Claude has things like plan mode. I know it has dynamic workflows. Those dynamic workflows, in my opinion, are more of a scripted way to do the same thing that you would do in GitHub or linear. And I believe that Claude, correct me if I'm wrong, has a new way to inline write tools to do more work. If I remember seeing that correctly, you might want to do some deep research on that. But I'm curious, based on this and other vendors, what does the process now look like at kind of like a high level of taking work and dividing it up? I see that you said that Claude recommends starting with one session and then splitting it out as it goes. But I also then wonder about things like Matt Pocock's skill for Wayfinder, where you have a big project and you're trying to split that across and make it durable across many different sessions. But I believe probably dynamic workflows, planning, what Matt Pocock is doing with Wayfinder, all have similar shapes and patterns. And that is an orchestration layer. Like, I know people will take a GitHub issue or a series of issues and just like crank through work, and that's almost like a to-do list. But it doesn't mean that the to-do is necessarily interrelated to a single goal. So when we think about a goal, an orchestration across the goal, what are all the different industry ways that are doing that now? What are the most popular? What are the patterns that we're seeing? Please do some deep research and add that to the report.

### Tools

- Bash: create the second research_notes folder
- Task list: research, write expanded report, check and deliver
- Agent (research): Claude planning and workflow features (42 tool calls)
- Agent (research): other vendors' planning layers (62 tool calls)
- Agent (research): community planning methodologies (64 tool calls)
- Agent (research): goal orchestration patterns and evidence (56 tool calls)
- Agent (writer): combined report from the new notes plus the first report and its notes
- Read reports/Agent goal orchestration and planning.md
- SendUserFile: Agent goal orchestration and planning.md

## Turn 2 · Assistant

*Opening*

I'll run a second research round on goal-level orchestration and planning (Claude's plan mode, workflows and inline tool-writing, other vendors, and community methods like Wayfinder), then fold it into an expanded report.

*Interim progress notes (condensed)*

- Research started in four parallel threads: Claude's planning layer, other vendors, community methods, patterns and evidence.
- Threads reported back one at a time; the merge was held until all four were in.
- All four finished; the combined report was written from the new notes plus the first report.

*Final*

The combined report is attached as "Agent goal orchestration and planning.md". Your instinct about a shared shape holds, but three of your assumptions need correcting.

**Corrections**
- *Dynamic workflows aren't a scripted tracker:* a workflow is a JavaScript script Claude writes for one run, fanning out up to 1,000 subagents. It has no backlog, no assignment and no mid-run human input, and it starts over in a fresh session. The tracker-like layer is Projects.
- *"Writing tools inline":* no Claude feature registers new tools at runtime. You most likely saw dynamic workflows (Claude writes its own orchestration script, launched late May 2026) or programmatic tool calling on the API (Claude writes Python that calls existing tools, November 2025).
- *Wayfinder plans, it doesn't build:* `/wayfinder` in `mattpocock/skills` splits the planning of a big effort into decision tickets on a tracker, one per session. It then hands off to `/to-spec`, `/to-tickets` and `/implement`.

**The shared shape**
- *One loop everywhere:* state an outcome with a checkable finish, have an agent draft a plan a human approves, cut it into units that fit one fresh context, run isolated workers, and let something other than the worker judge completion.
- *Where the plan lives is the real choice:* repo files (Spec Kit, Kiro specs, OpenAI's ExecPlans), tracker records (GitHub issue trees, Linear, Pocock's skills), or vendor session state (Codex and Claude `/goal`, Cursor plans, Factory missions).
- *No conflict with "one agent first":* Anthropic's advice limits how many agents run at once; Wayfinder makes one agent's work survive many sessions.

**Goal versus to-do queue**
- *What a goal adds:* one object stating the outcome and its check, tasks linked to it in dependency order, an owner who re-plans, and an independent completion check.
- *Evidence:* Cursor's flat queue of equal agents failed because nobody owned the hard problems. A root planner with recursive sub-planners and isolated workers worked.
- *Trackers stop short:* Linear and GitHub expose hierarchy and blocking to agents and will draft sub-issues, but we found no vendor agent that owns a project through to completion.

**Most popular (GitHub stars, read today)**
- `mattpocock/skills` at about 329k and Superpowers at about 321k
- Spec Kit at about 146k, OpenSpec 73k, BMAD 55k
- Beads and Task Master at about 28k each

**Claude status changes**
- *Ultraplan:* removed.
- *Task list tools:* off by default on models newer than Opus 4.7.
- *Projects:* public beta on Pro and Max only, not Team or Enterprise, so it is out for your [employer] account.
- *Local features:* `/goal`, plan mode and workflows all run locally.

The evidence is mostly single-vendor experience reports, with no controlled comparisons. Stars are a rough popularity signal only.

Net: the missing piece in a Linear-as-bus setup is a goal object with an owner and an independent check sitting above the issues. Wayfinder's map issue and Codex/Claude `/goal` are the two existing models for that.

---

## Turn 3 · User · 2026-11-27 08:24

https://claude.ai/artifact/VtswaFtAK3ueEgGWfpKj1E

Okay. So what I want you to do is the same thing I did with the other architectural document in this artifact. I want to add a new architectural document that goes through and basically takes the patterns and just talks from a very high level systems engineering standpoint, systems architect standpoint, of the patterns that we see across the board without naming any specific tools or LLMs about what we're seeing and how they work across each other. What I'm trying to do is I'm trying to make a corpus of AI architectural patterns that can be applied to any layer, whether that's in session or across the network. And trying to come up with basically best principles and practices so that we can eventually make unified tooling and techniques that are in protocols that work across all of these layers in a way that you can make a homogenized system. And so no matter what sort of project we're working on with an LLM, multiple LLMs across the network on local devices, these patterns are something that you can build against. Go read this artifact that I sent you. It also should contain a session content from when I created this document in the other session, and look for how that session was prompted, and then the artifact that came out of it. We also removed any references to work. I don't think I did that in this session, but if I did, scrub those out as well. I want you to make the second document in the series. With the content that we created here. And then do the same thing. Capture the entire session when it's done.

### Tools

- Skill: docs; Claude_Docs read (refused: the link is a multi-file page, not a doc)
- Artifact read_artifact, list_files: index.html and sessions/s1/*
- Artifact read_file: sessions/s1/manual.html, sources.html, transcript.md
- Artifact guide: pages
- Read reports/Agent goal orchestration and planning.md (remainder); Bash scan for personal references (none found)
- Write sessions/s2/manual.html, sources.html, transcript.md; copy report to sessions/s2/report.md
- Bash: validate the markup of the new files
- Artifact publish_files (add sessions/s2), edit_version (index.html library entry)

## Turn 3 · Assistant

Added session 2 to the library: ARA-002 Agent Coordination Architecture Manual, Appendix A (sources, synthesis notes and open items), Appendix B (this transcript) and Appendix C (the combined research report as raw text, which does name products). Session 3 is a placeholder slot.

*How ARA-002 is built*
- **Same form as ARA-001:** STE-style sentences, four diagrams, a procedure, a worked example, a register, a fault-isolation table and an "apply to another system" checklist. It names no products or models.
- **Five decisions per goal:** span, owner, record, channel and check.
- **One loop at every span:** state the goal, plan, cut, dispatch, report, check. Only the record and the channel change between one context and a federation of platforms.
- **Section 16 ties the two manuals together:** each coordination rule is placed on an ARA-001 enforcement layer.

*What to treat as unproven*
- The span scale, the envelope, the rendezvous rule, the register and the checklist are synthesis. Appendix A, section A2 lists each one.
- The claim-expiry rule has no source behind it.
- The page was checked for well-formed markup, not rendered on a phone.

---

## Handoff to session 3

- Start from: ARA-001 and ARA-002.
- Open items: see ARA-002 Appendix A, section A7. ARA-001 Appendix A, section A4 items are still open.
- To add a session: add files under `sessions/s3/` and one entry to the `LIBRARY` list in `index.html`.
