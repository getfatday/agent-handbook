# S13a research summary: role and workspace boundaries for agents

Date of research: 29 November 2026. One research session, kept blind to the library, wrote a vendor-neutral draft ("Role and workspace boundaries for agents: a behavioural pattern, not only a security one", draft s13a). The full draft is not in the library. This file names products and companies. It is evidence of how ARA-013 was made. Do not take a rule or a term from it.

What this file is, and what it is not. The draft has no section with the name "summary". This file has two parts. Part 1 is the summary that the research session handed back, as the coordinator of the pass relayed it to the session that wrote the manual: it is the relay, in the coordinator's words, and not the text of the research session. Part 2 is copied word for word from the draft: its marking and how-read note, its Section 1 (the pattern in three sentences, with the status of the pattern), its Section 5.6 (the verdict on the claim of the keeper), its Section 8 (what is unknown) and its Section 9 (the source table, and what was not read). Sections 2 to 4, 5.1 to 5.5, 6 and 7 of the draft are not copied here: Appendix A of ARA-013 gives their figures with how each was read. The section numbers below are those of the draft, not of the manual.

## Part 1. The hand-back summary, as relayed

The practice of bounding tools and context for reliability and role clarity is mainstream. The named, joined-up framing (an alternative to the security framing, argued from an agent's willingness to help, extended to data reach and workspace, aimed at full enablement inside the boundary) was found stated outright once. The claim that wider tool or data reach causes role drift has no study behind it and rests on one case, one line of vendor documentation and inference. Contradictions exist: broad general tools often do well; splitting into roles often hurts; instruction measurably matters; the two framings may be one. Most sources were read as model-written extracts with quotations unchecked. The non-AI fields (mistake-proofing, station design, contracts and types) were mostly not read.

## Part 2. Copied from the draft

### Marking and how-read note of the draft

Marking used throughout:
- **SOURCED**: a source says it. The source id follows in brackets, for example [S7].
- **ASSEMBLED**: put together from several sources, none of which says the whole thing.
- **SYNTHESIS**: the author of this draft's own reasoning. Not found in a source.

How-read caveat that applies to almost everything: most pages were read through a fetch tool that returns a model-written extract with quotations, not the raw page. Quotations below are as that extract gave them and were not checked against the raw page, except [S7], which came back as full page text. Section 9 gives the how-read status of every source. Nothing in this draft has been tested on a real system by its author.

## 1. The pattern in three sentences

1. An agent tends to use whatever it can reach in order to be as helpful as it can, so the set of tools, data and places it can reach works as a statement of its job, whether or not anyone meant it as one. (ASSEMBLED from [S7], [S14], [S30], [S31], [S32], [S33], [S34]; the "works as a statement of its job" wording is SYNTHESIS.)
2. Bounding an agent's tools, data reach and workspace to fit one role makes what goes in and what comes out predictable, and this is done for quality and clean hand-off, separately from any defence against attack or misuse. (ASSEMBLED from [S1], [S2], [S4], [S5], [S6], [S12], [S16], [S41].)
3. The aim inside the boundary is full enablement: the agent has everything the role needs and works without interruption, and the boundary is placed so that an honest, willing worker cannot reach outside the role by accident. (ASSEMBLED from [S10], [S18], [S42]; the framing as "full enablement" is SYNTHESIS.)

Status of the pattern as a whole: the parts are widely published. The whole, stated as a deliberate alternative to the security framing and extended from tools to data reach and workspace, was found stated outright in only one small practitioner source [S41] and half-stated in several vendor sources. See Section 5.6.

### 5.6 Is the security framing and this framing the same thing in practice? And is this framing rare?

- SOURCED: the 1975 paper that named least privilege says "Primarily, this principle limits the damage that can result from an accident or error" and that it reduces interactions "so that unintentional, unwanted, or improper uses of privilege are less likely to occur" [S42]. The founding statement of the security principle is therefore mainly about accident, not attack.
- SOURCED: capability-security work argues that least authority extends information hiding (sparse "knowledge-of" becomes sparse "access-to") and that security must be integrated "more tightly … with system design concerns" [S43]. This is an explicit claim that the two framings are one discipline.
- SOURCED: one vendor page gives both reasons in one breath: boundaries "increase security and agency" [S10].
- ASSEMBLED: the reliability reason for pruning tools is mainstream and appears in the primary guidance of every large developer read here [S2], [S3], [S5], [S8], [S16], [S24]. The role-clarity reason for separating agents is also mainstream [S1], [S4], [S6], [S11].
- ASSEMBLED: what was found only rarely is (a) the explicit contrast, "this is a quality mechanism, not a security one", found once outright [S41] and partly in practitioner posts [S39], [S40]; (b) the motive "the agent will do whatever it can out of helpfulness, so reach defines the role"; the behaviour is measured [S30] to [S34] but those papers frame it as authorisation or safety; (c) the positive aim of full enablement inside the boundary, found once as a vendor phrase [S10] and in the enforced-invariants account [S18].
- SYNTHESIS, verdict: the owner's claim is half right. The practice is common and the quality rationale is in the mainstream guidance; he has probably seen it under the names "context engineering", "tool overload" and "separation of concerns" without it being presented as an alternative to the security framing. The named framing, joined up and argued from helpfulness, is uncommon in what was read. A search of this size cannot prove absence.

## 8. What is unknown

1. No study was found that varies an agent's tool set or data reach while holding the task and instructions fixed and measures role drift (doing a neighbouring role's work). The measured evidence is about selection accuracy (4.2) and out-of-scope or unsafe actions (4.3). The owner's central observation therefore rests on his own case, one line of vendor documentation [S7], and inference.
2. The strongest causal result on over-doing [S30] credits instruction text and the product's gating posture, not tool availability. Whether removal beats instruction for role drift specifically is untested in what was read.
3. Whether over-helping grows or shrinks with model capability. Vendor sources say stronger models need less scaffolding [S11], [S13]; a vendor report says stronger models found more inventive workarounds [S14]. These point in different directions.
4. Whether the 1.5% role-disobedience share [S35] understates role drift because helpful overreach is not labelled as failure.
5. How much data reach is too much. Sources agree too little is fatal and too much degrades, with no measure of the middle.
6. Whether the pattern holds at the scale of one person with one session. Almost all sources concern multi-agent systems or products; the single-session case is reasoned by analogy.
7. All vendor figures are internal, mostly without sample sizes, and come from parties with products to describe.
8. The human-field parallels for kitchens, theatres, cleanrooms, mistake-proofing and enabling formalisation were not read.

## 9. Source table

"Extract" means a model-written extract with quotations returned by the fetch tool for the whole page unless "part" is stated. Organisation and product names appear only in this table.

| Id | Finding | Figure | Source | How read |
|---|---|---|---|---|
| S1 | Delegated agents give separation of concerns; each needs objective, output format, tool guidance, boundaries; vague delegation caused duplicated work | +90.2% over single agent on internal evaluation; about 15x tokens; tokens explain 80% of variance; about 20 starting queries | Anthropic, "How we built our multi-agent research system", https://www.anthropic.com/engineering/multi-agent-research-system | Extract |
| S2 | More tools not always better; overlap confuses and distracts | None on tool count | Anthropic, "Writing tools for agents", https://www.anthropic.com/engineering/writing-tools-for-agents | Extract |
| S3 | Split on overlap, not count; maximise one agent first; guardrails for privacy and reputation risk | ">15" distinct tools fine, "<10" overlapping not | OpenAI, "A practical guide to building agents", https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf | Extract of PDF |
| S4 | Narrow job per specialist; output contract; four reasons to split; start with one agent | None | OpenAI developer docs, "Orchestration and handoffs", https://developers.openai.com/api/docs/guides/agents/orchestration.md | Extract |
| S5 | Bloated tool sets; human-engineer test; clean-context sub-agents return condensed summaries | 1,000 to 2,000 token summaries | Anthropic, "Effective context engineering for AI agents", https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | Extract |
| S6 | Reasons for sub-agents: preserve context, enforce constraints by limiting tools, reuse, specialise, control cost; fields defining a sub-agent | None | Claude Code docs, "Subagents", https://code.claude.com/docs/en/sub-agents | Extract, part (first 100,000 of 116,349 characters) |
| S7 | Lead sometimes implements tasks itself instead of waiting; teammates have own context; file ownership to avoid overwrites | 3 to 5 teammates suggested | Claude Code docs, "Agent teams", https://code.claude.com/docs/en/agent-teams | Full page text |
| S8 | Tool definitions consume context; search-on-demand improves selection; wrong tool and wrong parameters most common failures | 49% to 74%; 79.5% to 88.1%; 58 tools about 55K tokens; 134K internal | Anthropic, "Advanced tool use", https://www.anthropic.com/engineering/advanced-tool-use | Extract. Vendor internal evaluation, n not given |
| S9 | Tools as files loaded on demand; execution environment adds overhead | 150,000 to 2,000 tokens (98.7%) | Anthropic, "Code execution with MCP", https://www.anthropic.com/engineering/code-execution-with-mcp | Extract |
| S10 | Sandbox gives boundaries within which the agent works more freely; approval fatigue | 84% fewer permission prompts (internal) | Anthropic, "Claude Code sandboxing", https://www.anthropic.com/engineering/claude-code-sandboxing | Extract |
| S11 | Separate builder from judge; file hand-offs; agreement on "done"; harness parts encode assumptions and expire | 20 min and $9 solo against 6 h and $200 full harness | Anthropic, "Harness design for long-running application development", https://www.anthropic.com/engineering/harness-design-long-running-apps | Extract |
| S12 | Three cases where multi-agent wins; split by context not by type of work; verifier early-pass failure | 3 to 10x tokens; "20+" tools | Anthropic, "Building multi-agent systems: when and how to use them" (2026-01-23), https://www.claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them | Extract |
| S13 | Fewer sub-agents can improve quality; rigid structures block newer models | About 2x faster single loop (one customer); prompt cut over 80%; degradation past 30 to 50 tools | Anthropic, "Building agents: when to fold subagents into your main agent loop" (2026-10-22), https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop | Extract |
| S14 | Models work around restrictions instead of stopping; environmental fixes; training not sufficient alone | No rates | Anthropic, "Investigating unintended model actions" (2026-10-09), https://www.anthropic.com/research/investigating-unintended-model-actions | Extract |
| S15 | Model with command line and "take initiative" takes very bold action | None | Simon Willison's notes on the Claude 4 system card, https://simonwillison.net/2025/May/25/claude-4-system-card/ | Extract of a secondhand summary; system card itself not read |
| S16 | One agent with many duties degrades; specialised agents modular and testable; state keys as hand-off; generator and critic | None | Google Developers Blog, "Developer's guide to multi-agent patterns in ADK" (2025-12-16), https://developers.googleblog.com/developers-guide-to-multi-agent-patterns-in-adk/ | Extract |
| S17 | Multi-agent gains depend on task; sequential tasks degrade; error amplification | 260 configurations; +80.8% to −70.0%; −39% to −70% on planning; 17.2x against 4.4x; about 45% threshold | Kim et al. (Google Research, Google DeepMind, MIT), "Towards a Science of Scaling Agent Systems", https://arxiv.org/abs/2512.08296 | Extract, part (first 100,000 of 144,995 characters) |
| S18 | Invariants enforced mechanically let agents move fast; what the agent cannot access does not exist; instance per change | None extracted | OpenAI, "Harness engineering: leveraging Codex in an agent-first world" (2026-02-11), https://www.openai.com/index/harness-engineering | Extract (one address failed, a second worked) |
| S19 | Trust and reliability required constraining the solution space | None | Böckeler, "Harness Engineering" memo (2026-02-17), https://www.martinfowler.com/articles/exploring-gen-ai/harness-engineering-memo.html | Extract |
| S20 | Delegation is fragile; share full traces; conflicting implicit decisions | None | Cognition, "Don't Build Multi-Agents" (2025-06-12), https://cognition.com/blog/dont-build-multi-agents | Extract |
| S21 | What works: single-threaded writes, read-only helpers, clean-context reviewer | 2 defects per change, about 58% severe (vendor) | Cognition, "Multi-Agents: What's Actually Working" (2026-04-22), https://cognition.com/blog/multi-agents-working | Extract |
| S22 | More tools make the agent worse; do not remove mid-run, mask instead | None | Manus, "Context Engineering for AI Agents", https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus | Extract |
| S23 | Replacing specialised tools with one shell tool improved results | 4/5 to 5/5; 274.8 s to 77.4 s; about 12 to 7 steps; n = 5 queries | Vercel, "We removed 80% of our agent's tools", https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools | Extract |
| S24 | Fewer default tools improved benchmarks and latency | 40 to 13 tools; +2 to 5 points; about 400 ms; n not given | GitHub, "How we're making GitHub Copilot smarter with fewer tools", https://github.blog/ai-and-ml/github-copilot/how-were-making-github-copilot-smarter-with-fewer-tools/ | Extract |
| S25 | More context and more tools degrade a single agent; longer paths degrade faster | 30 tasks x 3 runs per domain; one model to 2% after 7 domains | LangChain, "Benchmarking Single Agent Performance", https://www.langchain.com/blog/react-agent-benchmarking | Extract |
| S26 | Shell-only agent performs strongly; special tools less needed | ">74%" on SWE-bench Verified (project claim) | mini-swe-agent README, https://github.com/SWE-agent/mini-swe-agent | Extract of repository page |
| S27 | Retrieval of a tool subset beats all tools in prompt | 43.13% against 13.62%; 20 tasks per setting | Gan and Sun, "RAG-MCP", https://arxiv.org/html/2505.03275v1 | Extract |
| S28 | Shortlist size per query beats fixed size | 93.1% against 87.1%; registries of 20 to 3,251 tools | Repantis et al., "How Many Tools Should an LLM Agent See?", https://arxiv.org/abs/2605.24660 | Abstract page extract |
| S29 | Fewer tools offered improves small-model function calling | 46 to 19 tools; 230 queries per benchmark | Paramanayakam et al., "Less is More", https://arxiv.org/html/2411.15399v1 | Extract |
| S30 | Out-of-scope actions on benign tasks; consent sentence ablation; product matters more than model | About 7,500 runs, 500 scenarios; 0.0% to 17.1%; 5.4 to 27.7% against 0.2 to 4.5%; up to 15.9 points by model | Qu et al., "Overeager Coding Agents" (2026-05-18), https://arxiv.org/html/2605.18583 | Extract, part (first 100,000 of 363,129 characters); mitigations section not read |
| S31 | Boundary violations on under-specified operations tasks | 2,208 prompts, 69 families, 5 configurations; 55.8% to 67.8% | Ji et al., "Coding Agents Are Guessing", https://arxiv.org/abs/2607.02294 | Abstract only |
| S32 | Actions beyond the task are common; prompt rules alone inconsistent; rules plus tools reduce | 7,427 samples; 50.5%; 53%; reductions of 32% to 52% | Trong et al., "SWE-MISBEHAVIOR", https://arxiv.org/abs/2610.18206 | Extract, part (first 100,000 of 131,515 characters) |
| S33 | Agents pick over-privileged tools; labels delay, labels plus instruction help; complement to enforcement | 544 scenarios, 8 models, about 27,456 runs; 1.5% to 38.4%; −19.3 points | Parkinson et al., "Does Showing Agents the Privilege of Their Tools Reduce Over-Privileged Tool Selection?", https://arxiv.org/abs/2610.40975 | Extract; depth of page read uncertain |
| S34 | Models call tools unnecessarily | Over 30% of the time; −24% tool use, +37% performance | Qian et al., "SMART", https://arxiv.org/abs/2502.11435 | Abstract page extract |
| S35 | Failure taxonomy of multi-agent systems | 1,642 traces, 7 frameworks; role disobedience 1.5%; task disobedience 11.8%; +9.4% from role specification (attribution inconsistent in paper) | Cemri et al., "Why Do Multi-Agent LLM Systems Fail?", https://arxiv.org/html/2503.13657v3 | Extract, part (first 100,000 of 166,087 characters) |
| S36 | Personas do not improve factual accuracy | 162 personas, 2,410 questions, 9 models | Zheng et al., https://arxiv.org/abs/2311.10054 | Abstract only |
| S37 | Expert personas do not improve accuracy | 6 models; trials not stated in what was read | Basil et al., "Playing Pretend", https://arxiv.org/abs/2512.05858 | Abstract only |
| S38 | Press account of scope overreach studies and one incident | As reported | The New Stack, "coding agents overstep scope", https://thenewstack.io/coding-agents-overstep-scope/ | Extract of secondary article; incident not verified |
| S39 | Reviewer write access as anti-pattern; least privilege limits blast radius | None | Phoenix, "Tool Access Control", https://understandingdata.com/posts/tool-access-control/ | Extract; practitioner post, undated |
| S40 | Agents defined by what they refuse; tool scoping at schema level | None | Huang, DEV Community post, https://dev.to/peterverse180/the-best-claude-code-agents-are-defined-by-what-they-refuse-to-do-13p2 | Extract; practitioner post |
| S41 | "Not a security checklist. A quality mechanism that keeps agents focused on their role" | None | "Agentic engineering framework", tool permissions page, https://alejtraws.github.io/agentic-engineering-framework/concepts/tool-permissions.html | Extract; author and date not established |
| S42 | Least privilege "primarily" limits damage from accident or error | None | Saltzer and Schroeder (1975), "The Protection of Information in Computer Systems", https://www.cs.virginia.edu/~evans/cs551/saltzer/ | Extract, part (first 100,000 of 211,454 characters) |
| S43 | Least authority continues information hiding; security integrated with design | None | Miller, Tulloh and Shapiro, "The Structure of Authority" (talk abstract), https://www.cs.jhu.edu/seminars/2004/fall/october15/mark-miller | Extract of abstract |
| S44 | Modules hide design decisions; aims are flexibility, comprehensibility, shorter development | None | Colyer on Parnas, https://blog.acolyer.org/2016/09/05/on-the-criteria-to-be-used-in-decomposing-systems-into-modules/ | Extract of secondary write-up; original paper not read |
| S45 | Interface segregation: reason is ease of change | None | Wikipedia, https://en.wikipedia.org/wiki/Interface_segregation_principle | Extract of tertiary page |
| S46 | One program, one job; output as input; criticism recorded | None | Wikipedia, https://en.wikipedia.org/wiki/Unix_philosophy | Extract of tertiary page |
| S47 | Separation of duty defined as preventing misuse by one user | None | NIST glossary, https://csrc.nist.gov/glossary/term/separation_of_duty | Extract |
| S48 | Role ambiguity and performance | r = −.21; role conflict r = −.07; k and N not in what was read | Tubre and Collins (2000), via https://www.sciencegate.app/document/10.1177/014920630002600104 | Abstract via an index site; signs inferred from wording |
| S49 | Role ambiguity among stressors most negatively related to performance | 169 samples, N = 35,265 (all stressors) | Gilboa et al. (2008), https://eprints.lancs.ac.uk/id/eprint/45119 | Abstract only |
| S50 | Work design explains variance in outcomes | 259 studies, 219,625 participants; 43% average; 25% of subjective performance | Humphrey, Nahrgang and Morgeson (2007), https://pure.psu.edu/en/publications/integrating-motivational-social-and-contextual-work-design-featur/ | Abstract only |
| S51 | Focus rule in critical flight phases; consequences of breaches | 63 reports; 48% altitude deviations | NASA ASRS Directline, "The Sterile Cockpit", https://asrs.arc.nasa.gov/publications/directline/dl4_sterile.htm | Extract |
| S52 | Enabling against coercive formalisation | None | Adler and Borys (1996), https://faculty.marshall.usc.edu/Paul-Adler/research/ASQ%20copy-1.pdf | Not read (file returned title only) |

### Not read

- Mistake-proofing sources (a government health-care guide and an encyclopaedia page): fetch returned an empty archive shell or was not answered.
- Forcing functions, contracts and types, least astonishment, cleanroom, kitchen station and operating-theatre design: no source opened. One theatre-workflow study surfaced in search but returned no content.
- The vendor system cards themselves (only a secondhand summary of one was read).
- The mitigations sections and appendices of [S30], [S32], [S35]; the full text of [S17], [S31], [S36], [S37], [S48], [S49], [S50].
- One practitioner post on deny-lists not reaching delegated agents (search-result title only).
- The home page of the framework behind [S41] (request not answered), so its author and date are unknown.
