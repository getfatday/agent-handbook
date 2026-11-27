# Session 6 transcript: improvement, cases and the corpus (sixth pass)

- Date: 2026-11-27 11:09 to about 12:30 (America/Chicago)
- Output: ARA-006 Agent Improvement Architecture Manual
- Capture rules: user turns verbatim. No employer name appeared in a user turn. An employer abbreviation appeared twice in assistant replies and is shown as [employer]. Phrases such as "your work account" that name no employer are left as written. Assistant opening and final replies verbatim, except the final reply of turn 2, which was posted after this file was published and is given as a summary. Interim progress notes (posted while research threads ran) are condensed. Tool calls logged by name and target only. Tool outputs, system context and stored memory are omitted. The research report that turn 1 delivered as a file is in Appendix C (`sessions/s6/report.md`). The notes of the five research threads are not in the library; the report was written from them.

---

## Turn 1 · User · 2026-11-27 11:09

I've been working quite a bit with different agentic models, whether that's a local session in Claude Code using dynamic workflows and sub-agents, or using more of a distributed system. I guess distributed is not the right word, but a network system where you're using paperclip and linear and having a bunch of and Matt Pocock's Wayfinder to orchestrate work across several different agents. And one of the things that I'm trying to better understand is where to put your data and why, and then what sort of outside of session automations, tools, life cycles need to be there to, improve your corpus and your way of working. So as an example, looking at what Muse has created, they have basically a practice where in session, if something goes wrong, they will automatically draft an eval. That eval then will be reviewed on some cadence, and that eval will be tested to see if it's correct. That draft eval then will be probably merged back into the main corpus. I believe this is how they do this, of evals, and then run the eval test again to ensure that everything works accordingly. And this whole idea of like looking at what's been done in sessions, retroactively discovering things, and then curating it and putting it into a place. I see something similar with memory systems inside of like Claude Code and OpenAI, where they will try to remember something. They'll put it in sort of a common corpus that's available to all sessions and agents. I believe there's a dreaming phase that also cleans things up. But I don't think it's as trusted as maybe evals in a layer. I'm also looking at systems like agents like Muse, where they have these like very rich agent corpuses that have a bunch of eval statements, a bunch of documents set up, and infrastructure, and I'm not entirely sure how they are coming up with all the pros. I can't imagine that they're all handwritten. I would have to imagine that there's an intent for what an agent is supposed to do, and those evals are tested and curated and maintained over time. The thing is, there's a difference between creating those agents and all of their environments versus actually running a session. And so there's like a runtime eval where like, hey, I've made a mistake, I draft it. And then there's a compile time where you reevaluate the evals, make sure that everything's in the right place, you test the whole system again, and then you make sure that your agentic system is what you want it to be. And I haven't seen a lot of like industry guidance on how that should be done, right? So like, how does Anthropic and Open Code or Muse take these sort of like big systems, basically create like software architecture in prose, evaluate and test that system, find solutions to basically self-heal and improve that system, and then bring it all back together. I would like to have a sort of a systems architecture point of view of what that looks like, what the best practices are, and what I would need to be true in my systems to do something similar. Please do some deep research, try to find the latest, try to also find industry leaders in AI, not just these companies that are talking about these sort of self-healing memory / eval systems that they're building for their agents so that they improve over time. In a way that is provable, right? Not necessarily like it feels like it's getting better, but like actually proven. You'll see in the other research sessions that I've done lately that I've been talking about pstack from Potato. She uses that to ensure that the code is trustable and you can do PRs. But if you think of your agent as a code base, then there's a sort of like, how do you trust that the evals are working correctly? How do you get to a place where some of the work is done through tools and is deterministic? Some of the tool work is actually just from pros and evals. But I want you to do some deep research to understand how this works. Finally, I'm going to throw an agentic agent repository that has captured things like Muse's system prompt and agent to look for the similar patterns that we see there, and anything else that I might have missed in this entire setup to better understand what good looks like in the industry. Let me know what you find and create a report for me, please.

https://github.com/asgeirtj/system_prompts_leaks/tree/main/Meta/muse-agent

## Turn 1 · Assistant

*Opening*

Starting the research now: I'll pull your earlier pstack sessions, read the Muse agent repo, then survey what Anthropic, OpenAI, Meta and others have published on eval-driven, self-improving agent systems, and write it up as a report.

*Tool calls*

- Skill: deep-research
- memory_read: one stored note on the user's agent systems (content omitted)
- conversation_search: the earlier session on the procedure pack and its correction procedure
- WebFetch: the repository page of the captured corpus (refused by the site; a research thread cloned the repository instead)
- Bash: create research folders
- TaskCreate ×3
- Agent ×5 (research threads): the captured consumer-agent corpus and four other captured corpora; vendor A guidance and tools; other vendors and tool makers; research literature on provable improvement; data placement and jobs outside a session
- Agent ×1: write the report from the five note files
- Read: the finished report
- SendUserFile: `Self improving agent eval architecture.md`

*Interim notes (condensed)*

- Five research tracks started in parallel.
- Track 1 of 5 returned (other vendors and tools). One review product is the only vendor with a sustained before-and-after trend tied to a named loop. One engineering report names each stage of a full loop. No vendor publishes its learning function on against off.
- Track 2 returned (captured corpus). The captured consumer-agent corpus contains no evals: no cases, graders or draft-on-failure instruction. It has timed background jobs, measurement tables, a draft-approve-file tool for product feedback, and hash-pinned amendments. Among the other captured corpora, only one has explicit eval machinery. None shows the full chain from a draft at the point of failure to a standing suite.
- Track 3 returned (data placement and lifecycle). No source names a runtime and compile-time architecture; the pieces exist apart. Enforcement order is consistent across sources. Promotion is human-gated wherever it was read. Transcript mining stops at proposals. Two name corrections: the planning skill is not an orchestrator, and the "inverted pyramid" wording is not in the procedure pack.
- Track 4 returned (vendor A). The eval post of January 2026 is the canonical source. The shipped eval tool tests a plugin in isolation and leaves out personal instruction files, hooks and memory. Memory is context, not enforcement. Dreaming is documented for the managed agent service only. Session mining stays manual. Cloud scheduled tasks are unavailable when an organization disables cloud sessions; this line named the employer and reads: "At [employer] the documented options for out-of-session runs are GitHub Actions cron, Desktop scheduled tasks, or an external scheduler calling `claude -p`."
- Track 5 returned (research literature). Learning without an eval loop does not hold up. Wholesale rewrites destroy context. Self-modifying agents game their graders. Memory evidence is the weakest. Practitioners split on where the human sits. Report writer started.

*Final*

The report is in "Self improving agent eval architecture.md". Its main finding: nobody in the material reviewed runs the loop you described as one automated pipeline, and the captured Muse corpus has no evals in it at all.

- *What Muse shows instead:* scheduled background jobs (hourly memory upkeep, nightly dreaming, daily skill review that retires what "measurably" doesn't help) and measurement tables. The judging lives in runtime code the capture doesn't include.
- *Where your loop does exist:* Meta's "organizational second brain" post names every stage, from trace feedback through adversarial check and human PR review to a regression case. Gemini CLI has a similar fail-first eval rule.
- *Reference architecture:* the runtime loop only proposes and the compile-time loop proves. A draft eval must fail on the pre-fix system and pass on a known-good answer, then a human merges it. Anything mechanical moves out of prose into hooks, lints and CI. This is a synthesis; no source names it as one design.
- *Evidence:* the strongest results are negative. Self-generated skills and context files don't help without an eval loop, benchmarks and model judges are often broken, and memory can be poisoned. Only Cursor's Bugbot publishes a sustained before/after trend.
- *Your setup:* the report lists ten conditions, each mapped to an existing tool. The one piece you'd build yourself is staging and promoting draft evals; no standard exists for it.

Three things to check before relying on it:

- **Figures:** most vendor pages were read through a summarizing fetch. I checked the report against the research summaries, not the original pages, so verify numbers before quoting them onward.
- **Muse capture:** it is third-party and unverified, so absence of evals there says nothing about Meta's internal suite.
- **Work account:** whether `claude plugin eval` is enabled at [employer], and whether the audit commands run headless, is untested.

*Net:* treat the agent as filing evidenced bug reports against its own instructions, with a build pipeline deciding. The report's suggested first milestone is a plugin-packaged corpus with 20–50 cases from real failures and a pinned-model CI run.

---

## Turn 2 · User · 2026-11-27 11:34

https://claude.ai/artifact/VtswaFtAK3ueEgGWfpKj1E I want you to take the discovery that you have here and start to look at sort of common patterns that we see, whether that's in a single user in a single session in something like Claude, or a network of agents across things like paperclip and linear. My assumption here is a lot of these patterns, regardless of the scale, are similar, and you can start to use the exact same techniques across the board. This architectural documentation is trying to do that by pulling out the specific tooling, but talking about the system design that needs to be in place across whatever scale to ensure that you have a high quality agentic experience. I want you to take the research that we've done here and do some deep research then against all the different architectural documentations that are in this artifact and create a new one that covers what we talked about here. Also check for overlaps in concepts. So if there is concepts that are overlapping already, I want you to, instead of restating it, I want you to summarize it and then point to the existing architectural documentation that already covers the subject matter. I also want you to find gaps or disagreements and talk about, where those are wrong and what the correct viewpoint should be going forward. And then also look how these other ones copied the raw text from our conversation and put them as reference, so that as more research is done, we can sort of have a raw version of the corpus and the summarized view, so that we can start to dive deeper when we need to, or pull out to these higher level patterns. Once you're done with that deep research and you've created a new section of the artifact, let me know so I can review it.

## Turn 2 · Assistant

*Opening*

Reading the artifact first so the new pass matches how the earlier ones are structured, then I'll run the cross-pass research and add the sixth section.

*Tool calls*

- Skill: docs (the link is a published page, not a doc; the page tools were used)
- read_artifact: the library page of the manual series
- guide: publishing rules for pages
- read_file: the manuals of sessions 1 to 5, the source appendix of session 5, and the start and end of the session 5 transcript and first report
- Bash: convert two manuals to plain text for reading
- Write: `sessions/s6/manual.html`, `sessions/s6/sources.html`, `sessions/s6/transcript.md`
- Bash: copy the research report to `sessions/s6/report.md`; search the copies for employer and product names
- publish_files: the session 6 files
- edit_version: `index.html` (add the session 6 entry; add a pending session 7)

*Scope note*

The comparison read ARA-001 to ARA-005 in full and the session 5 source appendix. It did not read the source appendices, transcripts or reports of sessions 1 to 4. No new web research was done in this turn; the comparison used the research of turn 1.

The earlier manuals already hold these subjects, so ARA-006 points to them and does not state them again: the fix order by layer, the retention loop, the effect test, the rule register, one versioned package, controls at events, the independent checker, one writer for each record, the check that is seen to fail, judges with a calibration record, protected checks, store classes, the examination of memory against records, the sample by a person, and the look before a build. ARA-006 holds what no earlier manual has: the change test, the two loops, the parts of the corpus and the placement test, signals and candidates, cases and their classes, the eight proof steps, the limits of the improver, trust in the suite, runs by event and the four ends, and consolidation as a source of candidates.

*Final (summary; posted after this file was published)*

- Session 6 was added to the library: ARA-006 Agent Improvement Architecture Manual, Appendix A (sources, evidence figures, session assumptions that the research did not support, open items), Appendix B (this transcript) and Appendix C (the turn 1 research report, which names products).
- Section 12 shows the same five decisions at each ARA-002 span and states the limit: the decisions are the same at each scale, the mechanisms are not. Section 18 lists twenty-four subjects that the earlier manuals already contain, each with a link. Section 19 lists fourteen differences, D-39 to D-52, with a resolution for each.
- ARA-001 to ARA-005 were not changed.
- Scrubbing: the employer abbreviation in two assistant replies is shown as [employer]. The report copy names no employer. The user turns are verbatim.
