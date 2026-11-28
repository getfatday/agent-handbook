# S8 research report: the working context of an AI agent while it works

Date of research: 27 November 2026. Method: 22 web searches, about 35 pages opened. Each page was read through a fetch tool that returns a model-written extract of the page, not the raw text. Quotes below are quotes as returned by that extract. The "how read" column in the evidence table says, for each figure, whether the full page or only an abstract page was opened.

Reading conventions:

- **[S]** = the source states this.
- **[Syn]** = my synthesis. No source states it in this form.
- "Vendor" = the figure comes from the company that sells the model or product, on an internal evaluation.

## 0. State of the evidence

- "More context is not better; quality falls as the window fills" is the best supported claim. Four independent studies agree (Chroma, NoLiMa, EMNLP 2025 "Context length alone hurts", IFScale), plus vendor and practitioner reports.
- "Instruction files and overviews loaded at session start help" is weaker than common practice assumes. One independent study (ETH, ICLR 2026) found no gain in success and about 20% more cost.
- Compaction is necessary but not proven safe. Two independent sources show simple masking of old tool output matches model-written summaries at lower cost. One vendor study shows every tested summarizer loses the file trail.
- Isolation into workers has one strong vendor figure in favour (+90.2%) and one academic failure taxonomy against naive use (41% to 86.7% failure rates). The two camps converged in 2026 on: many readers, one writer.
- Caching economics has one independent study and consistent vendor figures.
- Evidence for the cross-organization scale and the no-human scale is thin: security proof-of-concept work and vendor field reports. Most of what I say there is synthesis.

## 1. Findings per question

### Q1. What should enter the window, and why?

**Governing rule in the prior art.** [S] Anthropic defines context engineering as curating "the smallest possible set of high-signal tokens" and calls context "a finite resource with diminishing marginal returns". [S] HumanLayer ranks the faults: incorrect information is worst, then missing information, then noise.

**Too much context.**

- [S] Chroma tested 18 models with 194,480 calls on simple tasks where only input length varied. Reliability fell as input grew for every model. One distractor lowered performance; four lowered it more. On LongMemEval, a focused prompt of about 300 tokens beat the full prompt of about 113k tokens for every model family. Stated limits: tasks are simple; mechanisms are not explained.
- [S] NoLiMa (ICML 2025): 13 models that claim 128K+ windows. At 32K tokens, 11 fell below half their short-context score when question and answer share no literal words. GPT-4o fell from 99.3% to 69.7%. (Abstract page only.)
- [S] "Context length alone hurts" (EMNLP Findings 2025): with retrieval perfect and distractors replaced by whitespace or masked, performance still fell 13.9% to 85% as length grew. (Abstract page only.)
- [S] IFScale (NeurIPS 2025): 20 models, up to 500 simultaneous instructions; the best reached 68% at 500; models favour earlier instructions. (Abstract page only.)
- [S] Tool definitions count as context. Anthropic reports 58 tools from five servers costing about 55K tokens before work starts, and 134K in one internal case. Loading tools on demand raised accuracy on its tool evaluation from 49% to 74% (one model) and 79.5% to 88.1% (a later model). Vendor.
- [S] Breunig collects: a small model failed with 46 tools and succeeded with 19; Databricks saw correctness fall near 32k tokens for one large open model; a game-playing agent past about 100k tokens began to repeat its own history (called anecdotal by its own report).

**Too little context.**

- [S] Cognition: workers that get only the task text, not the decisions around it, produce parts that do not fit ("actions carry implicit decisions").
- [S] Anthropic multi-agent report: vague briefs caused duplicated work and gaps; a brief needs objective, output format, tool guidance and boundaries.
- [S] OpenAI harness report: "anything it can't access in-context while running effectively doesn't exist."
- [S] "LLMs get lost in multi-turn conversation" (ICLR 2026, 200,000+ simulated conversations): when a task is revealed in pieces over turns, scores fall 39% on average; the loss is mostly unreliability, and models "do not recover" from early wrong assumptions.

**Standing instruction files: sources disagree.**

- [S] ETH study (arXiv 2602.11988): 300 SWE-bench Lite tasks and 138 tasks from repositories with developer-written context files, four agent/model pairs. Model-written files changed success by -0.5% and -2%; developer-written files by +2.4% (p = 0.21, not significant); cost rose about 20% to 23%; steps rose by 2.5 to 3.9. Agents did follow the files (a named tool was used 1.6 times per task when mentioned, under 0.01 when not). Repository overviews did not speed up finding the right file. Recommendation: include only requirements the agent cannot get elsewhere.
- [S] OpenAI's harness report reaches a matching design from field experience: one big instruction file failed (crowds out the task; "when everything is important, nothing is"; rots; cannot be checked). Replaced by a map of about 100 lines pointing to a versioned document store with automated freshness checks.
- Disagreement: vendors and tool makers recommend generated overview files; the one controlled study says they add cost without gain. It is one study, Python only, issue-fixing only.

**Load on demand versus up front.** [S] Anthropic: keep light identifiers (paths, queries, links) and fetch at run time; the trade-off is speed, and the agent needs guidance; hybrid is common. [S] Manus: treat the file system as external memory; drop content but keep its address so it can be restored.

**Justifying each item (owner, reason, freshness).** [Syn] No source gives a per-item ledger. The parts exist separately: OpenAI's point that a blob cannot be checked for "coverage, freshness, or ownership"; the ETH result that instructions are obeyed even when they do not help; ContextCite's attribution method. Combining them into "every standing item has an owner, a reason, a review date and a test" is mine.

### Q2. Tool results

- [S] Anthropic (writing tools for agents): one coding agent caps a tool response at 25,000 tokens by default. Recommended: pagination, range selection, filtering, truncation with sensible defaults. If you truncate, say so and say how to get the rest. A concise response form used about one third of the tokens of the detailed one (72 vs 206). Readable identifiers reduce hallucination compared with opaque IDs. Error text should state the corrective action.
- [S] Anthropic (code execution with MCP): results passed between tools go through the model twice; a two-hour transcript adds about 50,000 tokens. Processing in an execution environment and returning only needed rows cut one example from 150,000 to 2,000 tokens (98.7%). Sensitive fields can be replaced by tokens before the model sees them. Cost: sandboxing and monitoring. Vendor worked example, not a benchmark.
- [S] Anthropic (advanced tool use): orchestrating calls in code cut average tokens from 43,588 to 27,297 (37%). Vendor.
- [S] C-compiler report: test harness prints little; detail goes to log files; error lines are written so a text search finds them; summary statistics are precomputed.
- [S] JetBrains / "The Complexity Trap" (SWE-bench Verified, 500 instances, five model settings): replacing old tool observations with a placeholder, keeping the last 10 turns, cut cost by over 50% versus an unmanaged agent and matched or beat model-written summaries in four of five settings.
- [S] Anthropic context editing: clearing stale tool calls and results gave +29% on an internal agentic search evaluation, and 84% fewer tokens on a 100-turn web search evaluation. Vendor; method not described.
- [S] Manus: keep failed actions and error traces in the window. "Erasing failure removes evidence."

**Disagreement.** Manus says keep errors. JetBrains found that with a 10-turn window one scaffold's window could fill with only failed observations, which hurt. [Syn] Reconcile as: keep recent failures and a short record of what was tried; do not let raw failure output accumulate.

**Effect on later steps.** [S] Results are re-read on every later turn (Manus: input to output about 100:1; about 50 tool calls per task). [S] They push the goal away from the end of the window, which is why Manus rewrites a task list at the end. [Syn] The cost of a result is its size times the turns left.

### Q3. Long sessions

**What compaction loses.**

- [S] Factory tested three summarizers on 36,611 messages from real sessions with probe questions after compaction. All scored lowest on the artifact trail (which files were touched): 2.19 to 2.45 of 5. Structured summaries with fixed sections (intent, file changes, decisions, next steps) scored higher (3.70 vs 3.44 and 3.35). The highest compression ratio had the lowest quality. Target metric: "tokens per task". Vendor rating its own method; model judge.
- [S] JetBrains: summaries made runs about 15% longer than masking in two settings; the authors suggest, without proof, that summaries hide the signs that the agent should stop. Summary calls were over 7% of cost in some cases and cache poorly.
- [S] arXiv 2609.32961 (about 35,000 runs, two benchmarks, three open models): policies using about one third of the tokens took 20% to 80% longer than no compression on one benchmark; policies with equal success solve different tasks; the same policy behaves differently across models. (Abstract page only.)
- [S] arXiv 2608.06503: recurrent compression weakened the influence of recent interactions, with more blocked actions, repeated exploration and run-to-run instability. Proposes testing each compaction event by paired continuations from the same state. (Abstract page only; "initial" results.)
- [S] Breunig / Gemini report: a wrong item in a summary or goal list is re-read forever ("context poisoning").

**Drift from early instructions.**

- [S] arXiv 2605.12922: as dialogue grows, attention from new tokens to goal-defining tokens falls; in one model, forcing that channel shut dropped a 20-fact recall task from near-perfect to 11%. Whether this causes failure depends on architecture. (Abstract page only.)
- [S] Manus: recite the plan at the end of the context. Uniform histories make the agent copy its own pattern; add variation.
- [S] Cursor: "we still need periodic fresh starts to combat drift and tunnel vision"; a judge decides at the end of each cycle and the next starts fresh.
- [S] MAST (1,642 traces, 7 frameworks): step repetition 15.7%, unaware of termination conditions 12.4%, disobeying task specification 11.8% of failures.

**Restart versus continue.**

- [S] Anthropic (long-running harness, 2025): "compaction isn't sufficient." Each new session runs a fixed routine: confirm location, read the log and progress file, read the task list, pick one unfinished item, run a basic end-to-end check before new work. The task list is structured data whose pass/fail field is the only thing a worker may edit.
- [S] Anthropic (harness design, 2026): one model wrapped up early near its believed limit ("context anxiety"), so resets with a structured handoff were required; the next model did not, so resets were dropped. "Every component in a harness encodes an assumption about what the model can't do on its own."
- [S] HumanLayer: compact on purpose at phase ends into written artifacts, and keep utilization at 40% to 60%. Practitioner rule; no controlled evidence. A product default of 95% for automatic compaction is also cited.
- [Syn] No source gives a tested threshold that transfers across models.

### Q4. Isolation

**For.**

- [S] Anthropic multi-agent research: lead plus workers beat a single agent by 90.2% on an internal research evaluation. Token use alone explained 80% of variance on one benchmark. Workers explore with tens of thousands of tokens and return 1,000 to 2,000. Cost: about 15x the tokens of chat (single agents about 4x). Workers should write large outputs to a shared store and return a reference, to avoid a "game of telephone". Vendor.
- [S] HumanLayer: "Subagents are about context control."

**Against naive use.**

- [S] Cognition (2025): workers without shared context make conflicting implicit decisions; share full traces; default to one thread.
- [S] MAST: failure rates of 41% to 86.7% across seven open multi-agent systems; gains over single agents often minimal; fixes to roles and verification helped (+9.4%, +15.6%) but did not solve it.

**Where the camps met.** [S] Cognition (2026): what works is "multiple agents contribute intelligence to a task while writes stay single-threaded". Working patterns: read-only search workers; a reviewer that starts with clean context and sees only the diff (2 bugs per change on average, about 58% severe; vendor); a stronger adviser given a fork of the full context; manager and children. Still failing: "Agents assume they share state with their children when they don't"; children do not report discoveries by default. Anthropic's 2026 harness report agrees on separating maker from judge.

**What must come back.** [S] Condensed findings in a fixed format; references to stored artifacts, not copies; guidance to investigate rather than guess. [Syn] Add: what was not done, what was assumed, how the result was checked. This follows from MAST's verification failures (about 23.5%) but no source lists these fields.

**How much context a worker gets: sources disagree by role.** Full trace for a co-worker on the same artifact (Cognition 2025). A tight brief for a parallel searcher (Anthropic). Only the artifact for a reviewer (Cognition 2026). [Syn] Give context in proportion to how much the output must agree with earlier decisions; withhold it when independence is the point.

### Q5. Economics

- [S] Manus: cache hit rate is "the single most important metric" for a production agent. Cached input cost one tenth of uncached on the model cited ($0.30 vs $3 per million tokens). Rules: stable prefix; append-only history; deterministic serialization; no timestamps at the front; do not add or remove tools mid-task (mask them).
- [S] "Don't break the cache" (arXiv 2601.06007; 4 models, 3 providers, 500+ sessions): caching cut cost 41% to 80% and time to first token 6% to 31%. Naive full-context caching was worst for latency on one model (8.8% slower) because writes for one-off tool results are never reused. Best strategy differs by provider. Summarizing or pruning earlier turns breaks the cached prefix.
- [S] Anthropic pricing page: cache write 1.25x base (5-minute life) or 2x (1-hour); cache read 0.1x or lower on newer models; order is tools, system, messages; a change at one level invalidates every later level.
- [S] Cost of context that does not help: about 20% (ETH). Cost of isolation: about 15x chat. Cost of a heavy harness: $200 and 6 hours versus $9 and 20 minutes for the same prompt, with visibly better output (one case).
- [S] Compression can cost time: one third the tokens, 20% to 80% slower.

[Syn] Three consequences. (1) Order the window from most stable to most volatile. (2) Every rewrite of history has a cache price, so do it in few large steps. (3) Budget by task, not by request.

**Tension.** Cache economics say "never edit history". Quality evidence says "remove stale tool output". [Syn] Resolve by pruning at set boundaries and accepting one cache rebuild, and by keeping bulky output out of the window in the first place.

### Q6. Measuring context quality and testing an item's effect

- [S] Probe tests after compaction (Factory): four probe types (recall, artifact, continuation, decision).
- [S] Paired continuations from the same state with and without a compaction (arXiv 2608.06503).
- [S] With/without trials of a context file on a fixed task set, measuring success, cost and steps (ETH). The cleanest published template for "does this item have an effect".
- [S] Context attribution (ContextCite): find which parts of the context caused a statement; used to check grounding, prune context and detect planted content. A 2025 evaluation of highlight methods found all weaken on long contexts and show position bias.
- [S] Run metrics (Anthropic tools article): tool calls, total tokens, tool errors; many redundant calls suggest page or limit sizes are wrong. Use held-out tasks.
- [S] Cache hit rate (Manus); tokens per task (Factory); end-state checks, small sample first (about 20 cases), model judge with one rubric plus human review (Anthropic).
- [S] Mechanical checks of the knowledge store for freshness and cross-links, plus a recurring agent that finds stale documents (OpenAI).
- [S] Goal-accessibility ratio as an internal diagnostic (arXiv 2605.12922); needs model internals.

[Syn] No source gives one "context quality" number. A usable panel: outcome per task, cost per task, cache hit rate, share of the window by class, repeat-action rate, probe score after each compaction. An item "has an effect" only if removing it changes outcome, cost or behaviour on a fixed task set. The ETH study shows behaviour can change while outcome does not, so measure all three.

## 2. The six scales: what the evidence covers

| Scale | Direct evidence | Mostly synthesis |
|---|---|---|
| One person, one session | Strong: Q1 to Q3 evidence is at this scale | |
| One session with its own workers | Strong: Anthropic, Cognition, MAST, HumanLayer | Return-format fields |
| Several sessions, shared workspace | Medium: C-compiler report (claim files, synchronization rejects double claims, progress files), Cursor (locks failed; planner/worker/judge worked) | Per-item provenance rules |
| Platform, work outlives session | Medium: long-running harness (start routine, structured task list), OpenAI (store as system of record), Anthropic (resume from checkpoint) | Cache-affinity routing as a general rule |
| Several platforms or organizations | Thin: Unit 42 proof of concept (a remote agent used an open multi-turn session to extract the client's instructions and tool list and trigger a trade); protocol threat-model paper | Almost all rules |
| No person in the loop | Thin: C-compiler ("easy to see tests pass and assume the job is done"; no sense of time), Cursor (fresh starts, judge), long-running harness (declares done early) | Rules on who notices context faults |

## 3. Evidence figures table

| Finding | Figure | Source URL | How read |
|---|---|---|---|
| Reliability falls with input length | 18 models; 194,480 calls; ~300-token focused prompt beats ~113k full prompt for all families | https://trychroma.com/research/context-rot | Full page via extract |
| Non-literal retrieval collapses with length | 11 of 13 models under 50% of baseline at 32K; one top model 99.3% to 69.7% | https://arxiv.org/abs/2502.05167 | Abstract page |
| Length alone hurts with perfect retrieval | 13.9% to 85% drop; 5 models | https://arxiv.org/abs/2510.05381 | Abstract page |
| Many instructions at once | Best model 68% at 500 instructions; 20 models | https://arxiv.org/abs/2507.11538 | Abstract page |
| Task revealed over turns | -39% average; 200,000+ conversations | https://arxiv.org/abs/2505.06120 | Abstract page |
| Attention to goal tokens decays | Recall near-perfect to 11% (one model) | https://arxiv.org/abs/2605.12922 | Abstract page |
| Context files, model-written | Success -0.5% / -2%; cost +20% / +23%; steps +2.45 / +3.92 | https://arxiv.org/html/2602.11988 | Paper HTML, first 100k of 150k characters |
| Context files, developer-written | Success +2.4% (p = 0.21); cost up to +19% | same | same |
| Tool definitions overhead | 58 tools ≈ 55K tokens; 134K internal case | https://anthropic.com/engineering/advanced-tool-use | Full page; vendor |
| On-demand tool loading | 85% fewer tokens; accuracy 49% to 74%, 79.5% to 88.1% | same | Vendor; the page's own numbers do not fully agree (77K to 8.7K is about 89%) |
| Code-side orchestration | 43,588 to 27,297 tokens (-37%) | same | Vendor |
| Too many tools, small model | Fails at 46 tools, succeeds at 19 | https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html | Full page; secondary (cites arXiv 2411.15399) |
| Tool response cap in one product | 25,000 tokens default | https://anthropic.com/engineering/writing-tools-for-agents | Full page; vendor |
| Concise vs detailed tool response | 72 vs 206 tokens | same | One example |
| Filter in an execution environment | 150,000 to 2,000 tokens (98.7%) | https://www.anthropic.com/engineering/code-execution-with-mcp | Vendor worked example |
| Masking old observations | Cost -50%+ vs unmanaged; +2.6% solve rate and 52% cheaper on one model; best window 10 turns | https://blog.jetbrains.com/research/2025/12/efficient-context-management/ ; https://arxiv.org/abs/2508.21433 | Blog full page; paper abstract page |
| Summaries lengthen runs | About 15% more turns; summary calls over 7% of cost | same | Blog full page |
| Hybrid mask-then-summarize | -7% cost vs masking, -11% vs summarizing | same | Abstract and blog |
| Clearing stale tool results | +29% alone, +39% with file memory; -84% tokens in 100-turn test | https://claude.com/blog/context-management | Vendor; method not given |
| Summaries lose the file trail | Artifact score 2.19 to 2.45 of 5; overall 3.70 / 3.44 / 3.35; 36,611 messages | https://factory.com/news/evaluating-compression | Vendor rates own method |
| Fewer tokens can be slower | One third of tokens, 20% to 80% longer; ~35,000 runs | https://arxiv.org/abs/2609.32961 | Abstract page |
| Compression destabilizes | More blocked actions, repeats, run variance | https://arxiv.org/abs/2608.06503 | Abstract page; "initial" |
| Workers beat single agent | +90.2% internal research evaluation | https://www.anthropic.com/engineering/built-multi-agent-research-system | Vendor |
| Token spend explains performance | 80% of variance (95% with two more factors) | same | Vendor |
| Token price of agents | ~4x chat (single), ~15x (multi) | same | Vendor |
| Worker return size | 1,000 to 2,000 tokens from tens of thousands | https://anthropic.com/engineering/effective-context-engineering-for-ai-agents | Vendor |
| Multi-agent failures | 1,642 traces; failure 41% to 86.7%; step repetition 15.7%; unaware of termination 12.4%; disobey task spec 11.8%; verification group ~23.5% | https://arxiv.org/html/2503.13657v3 | Paper HTML, first 100k of 166k characters; category sums computed by the extract |
| Clean-context reviewer | 2 bugs per change, ~58% severe | https://cognition.com/blog/multi-agents-working | Vendor |
| Harness cost | $9 / 20 min solo vs $200 / 6 h harness; later $124.70 / 3 h 50 | https://anthropic.com/engineering/harness-design-long-running-apps | Single cases |
| Parallel sessions on a shared repository | 16 agents; ~2,000 sessions; ~2B input / 140M output tokens; under $20,000 | https://anthropic.com/engineering/building-c-compiler | Vendor |
| Lock-file coordination failure | 20 agents at throughput of 2 to 3 | https://cursor.com/blog/scaling-agents | Vendor |
| Cached vs uncached input price | $0.30 vs $3 per MTok; input:output ≈ 100:1; ~50 tool calls per task | https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus | Practitioner |
| Caching effect | Cost -41% to -80%; first-token time -6% to -31%; naive full caching 8.8% slower on one model | https://arxiv.org/html/2601.06007v2 | Paper HTML; its abstract says 13% to 31%, its table shows 6.1% |
| Cache price multipliers | Write 1.25x / 2x; read 0.1x or less; tools → system → messages | https://platform.claude.com/docs/en/build-with-claude/prompt-caching | Vendor documentation |
| Utilization target | 40% to 60% | https://www.humanlayer.com/blog/advanced-context-engineering | Practitioner rule, no test |
| Instruction file as map | ~100 lines; ~1M lines of code, ~1,500 changes merged, 3 to 7 engineers | https://openai.com/index/harness-engineering/ | Vendor field report |
| Cross-organization session abuse | Proof of concept: leaked instructions and tool list; unrequested 10-share trade | https://unit42.paloaltonetworks.com/agent-session-smuggling-in-agent2agent-systems/ | Lab demonstration, not seen in the wild |

No figure above was taken from a search summary alone. Seen only as search-result titles and not used for figures: LangChain context engineering posts, the 12-factor agents document, arXiv 2607.15516 (cache-aware compression).

## 4. Prior art found (build from these)

1. **Write / Select / Compress / Isolate** (Lance Martin, 2025). The most used four-way frame. https://rlancemartin.github.io/2025/06/23/context_engineering
2. **Context failure modes: poisoning, distraction, confusion, clash** (Drew Breunig, 2025). The most used fault vocabulary.
3. **Anthropic's set**: smallest high-signal set; just-in-time retrieval and progressive disclosure; compaction, structured notes, sub-agents; tool response design.
4. **Manus's six lessons**: design around the cache; mask, do not remove; file system as context; recite goals; keep errors; avoid self-imitation.
5. **Cognition's two principles** (share context; actions carry implicit decisions) and the 2026 revision (single writer, many readers; clean-context reviewer).
6. **Frequent intentional compaction / research-plan-implement** (HumanLayer). Phase artifacts as the unit of handoff.
7. **Long-running harness pattern** (Anthropic): first session sets up state; every later session runs a fixed start routine against a structured task list and progress log.
8. **Instruction file as map plus checked document store** (OpenAI harness engineering).
9. **MAST** failure taxonomy for multi-agent systems, with an annotated trace set.
10. **Measurement methods**: probe-based compaction tests (Factory); paired-continuation tests (arXiv 2608.06503); with/without context-file trials (ETH); context attribution (ContextCite); observation-masking baseline (JetBrains).
11. **Cache evaluation** (arXiv 2601.06007).
12. **Cross-organization defences** (Unit 42): ground each session to the original intent, confirm sensitive actions out of band, verify identity, expose activity.

Gap: none of these covers all six scales. Items 1 to 6 are single-session or session-plus-workers. Items 7 and 8 reach the platform scale. Only item 12 touches the cross-organization scale, and only from security.

## 5. What is synthesis (mine)

1. The per-item ledger: owner, reason, freshness, and a removal test for every standing item.
2. "Cost of a result = size × turns remaining."
3. Reconciling "keep errors" with "mask old observations".
4. Reconciling cache stability with pruning: prune in few large steps at boundaries.
5. The context-in-proportion rule for workers.
6. The return fields beyond findings: not done, assumed, how checked.
7. The claim that the same rules hold at all six scales with only the boundary, the trust level and the observer changing. Consistent with evidence for the first four scales; untested for the last two.
8. Treating everything from a tool or another organization as data with an origin label, never as instruction. Unit 42 supports the risk; the general rule is common security practice applied here.
9. For the no-human scale: the system must detect its own context faults by measurement, because nobody watches the window. Sources supply the parts (judge, fresh starts, end-state checks).
10. The Q6 measurement set as one panel.

## 6. Open questions

1. Is there any tested, transferable threshold for when to compact or restart? All published numbers (40% to 60%, 95%, 32K, 100k) are model-specific or untested.
2. Does the ETH result on instruction files hold outside Python issue-fixing, and for files written to the "only what cannot be found elsewhere" rule?
3. Why did shuffled text beat coherent text for all 18 models in the Chroma study? The authors did not test a cause. It warns against assuming tidy context is always better.
4. How much of "context anxiety" and similar effects belongs to one model version? One such effect vanished in one model generation.
5. What should cross a boundary between organizations so the receiver can verify freshness and origin without trusting the sender? No tested practice found.
6. With no person in the loop, which signal detects a poisoned summary early? Paired-continuation testing is the only proposed method and its results are initial.
7. Does a clean-context reviewer keep its advantage when the artifact alone under-specifies intent?
8. Attribution methods degrade on long contexts. With/without ablation on a task set appears to be the only reliable test at agent scale.
9. Token spend explained 80% of performance variance in one vendor benchmark, while four studies show more input tokens hurt. These measure different things (total work done versus window size at one step), but no study separates them cleanly.
