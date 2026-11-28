# S12a research summary: how trust in an AI agent system is built, measured and spent

Date of research: 28 November 2026. About 40 searches and 40 page reads. Pages were read through a fetch tool that returns a model-written extract. Two gaps: the OpenAI Model Spec page itself could not be opened (tool error, then a redirect stub), so chain-of-command detail rests on OpenAI's own explainer post; Karpathy's 2026 talks were reached only through secondary summaries. This file is the summary the session handed back; the full vendor-neutral draft is in the session's draft.

## Findings per question

**A. The ladder.** Sources converge on one ordering, though none states the whole thing:
1. Remove the ability / structure (pstack `correct`: "architecture first"; Anthropic: supervise what the agent is able to do, not what it does).
2. Bound the environment (sandbox, egress, caps). Anthropic calls this the layer hit when every probabilistic layer misses.
3. Deterministic checks (types, lint, policy rules; OpenAI's "rules-based protections").
4. Behaviour checks against the real artifact (pstack `prove-it-works`).
5. Play-out without effect (replay, shadow, emulated sandbox). Thinnest evidence.
6. Recoverability (Anthropic exempts in-project edits from review because version control can reverse them).
7. Independent machine review, with a measured miss rate.
8. The agent's own judgment and prose rules ("nothing fails when an agent skips them" — pstack).
9. A person: intent, plan approval, exceptions, gate-loosening, grader calibration, post-hoc audit. Not serial approval.

The requester's hypothesised order holds, with two corrections: capability removal and environment bounds sit above deterministic checks, and recoverability is both a rung and a dimension.

**B. Earning.** Measured: how people actually widen freedom, and monitor error rates. Not measured: any promotion/demotion rule. Graduated-autonomy schemes with thresholds exist (AWS architecture blog, Aug 2026; "autonomy certificates", Feng et al. 2025) but are proposals with no outcome data. pstack has a four-condition qualitative test before an unattended loop. Sample-size reasoning is synthesis from standard statistics (zero failures in n gives roughly a 3/n upper bound at 95%); RAND's 2016 "cannot drive your way to safety" result supports the corollary that rare severe failures cannot be earned by count and must be capped structurally.

**C. Measuring.** Well sourced: held-out sets from real failures (20–50 to start), capability vs regression sets, pass^k for consistency, calibrating model graders against people, reading transcripts, production monitoring, coverage reconciliation (METR). Monitors have material and partly unknown miss rates; OpenAI says it cannot quantify false negatives on real traffic.

**D. Dimensions.** Reversibility is named almost everywhere but measured once (0.8% of tool calls judged irreversible). Reach, financial impact, autonomy level, task complexity and exposure to untrusted input are used; time-to-mitigate, novelty and rate of action are asserted with no numbers. Karpathy adds verifiability; Anthropic adds overseer capacity.

**E. Blanket rule.** Against: 93% of prompts approved; human monitors AUC 0.65 at 103 minutes per transcript (tiny sample); IMDA tells organisations to audit override rate and review time for rubber-stamping; Anthropic advises against mandating approve-every-action. For: Operator confirmations cut model-mistake risk by about 90% (vendor, attended). Notably, pstack's own `never-block-on-the-human` principle keeps the rule and names "send external messages" as irreversible; IMDA does the same. OpenAI's guide is the closest to the requester's position: human oversight on high-risk actions "until confidence in the agent's reliability grows".

**F. Worked scenario.** In the draft, section 11. Assembled from sourced parts; the class split, thresholds and fallback sequence are synthesis.

## Evidence table

| Finding | Figure | Source | How read |
|---|---|---|---|
| Users approve permission prompts | 93% | anthropic.com/engineering/claude-code-auto-mode (25 Mar 2026) | Full page via summariser |
| Classifier approval, full pipeline | 0.4% false block (n=10,000); 17% miss on real overeager actions (n=52); 5.7% miss on synthetic exfiltration (n=1,000) | same | Same. Vendor; n=52 is small |
| Run stopped after repeated denials | 3 consecutive or 20 total; headless run terminates | same | Same |
| Sandbox cut prompts | 84% | anthropic.com/engineering/how-we-contain-claude (25 May 2026) | Full page. Vendor |
| Injection success | ~0.1% single attempt; 5–6% after 100 adaptive attempts | same | Vendor citing third-party test |
| Phished prompt led to credential exfiltration | 24 of 25 retries | same | Vendor red team |
| Auto-approve grows with experience | ~20% under 50 sessions; over 40% by 750 | anthropic.com/research/measuring-agent-autonomy (18 Feb 2026) | Full page. Vendor, single study |
| Experienced users interrupt more | ~5% of turns to ~9% | same | Same |
| Human in loop / irreversible | 73% of tool calls; 0.8% irreversible (n=998,481) | same | Model-classified; authors call it an upper bound |
| Agent asks more on complex tasks | more than 2x | same | Same |
| Machine review in a coding agent | 200x fewer stops; 99.1% of escalations approved; overeagerness recall 90.3%; injection recall 99.3% | alignment.openai.com/auto-review (30 Apr 2026) | Full page. Vendor; partly synthetic data |
| Production monitoring | tens of millions of trajectories, 5 months; review within 30 min; ~1,000 moderate alerts; caught every employee-reported case; miss rate not quantifiable | openai.com/index/how-we-monitor-internal-coding-agents-misalignment (19 Mar 2026) | Full page. Vendor |
| External red team of that monitor | 75–94% of eligible traffic covered; ~10% of coding traffic unmonitored May–Jul 2026; agent could postpone monitoring indefinitely | metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring | Full page. Independent; no evasion rate given |
| Confirm before critical action | 92% recall (607 tasks); ~90% cut in mistake risk; injection monitor 99% recall, 90% precision (77 attempts) | openai.com/index/operator-system-card (23 Jan 2025) | Full page. Vendor |
| Control protocols | safety 15% (upfront audit), 62% (trusted monitor), 79% (untrusted monitor), 92% (trusted editing at 20%); 2% audit budget | arxiv.org/abs/2312.06942 | First half of paper. One toy setting; authors flag overfitting |
| Sabotage monitoring | best monitor AUC 0.87; humans 0.65 (32 transcripts, 103 min each); catching 80% implies over 20% false positives | arxiv.org/abs/2506.15740 | First half of paper. Single study |
| Consistency | 61.2% single-run success, under 25% for 8 of 8 | arxiv.org/abs/2406.12045 (Jun 2024) | Partial paper |
| Reliability lags accuracy | 15 models, 2 benchmarks, 12 metrics | arxiv.org/abs/2602.16666 | Partial paper; per-model numbers not seen |
| Emulated sandbox | 68.8% of flagged failures judged real | arxiv.org/abs/2309.15817 | Abstract only |
| Supervising agent on same model | approved lenient requests ~8x as often as it denied | anthropic.com/news/project-vend-2 (18 Dec 2025) | Full page. One deployment |
| Eval practice | 20–50 starting tasks; 75% per trial gives ~42% for 3 of 3 | anthropic.com/engineering/demystifying-evals-for-ai-agents (9 Jan 2026) | Full page |
| Government framework | approval for irreversible actions including sending communications; audit override rate and review time; deny when approver unreachable | IMDA Model AI Governance Framework for Agentic AI v1.5 (20 May 2026) | First ~80% of PDF |
| Proving rare-failure safety by count | hundreds of millions to hundreds of billions of miles | rand.org/pubs/research_reports/RR1478.html (2016) | Summary page |

## pstack: what it actually says

- Public source: `cursor/plugins/pstack`; mirror read in full at github.com/backnotprop/pstack (head dated 27 Nov 2026).
- The words "inverted triangle", "pyramid" and "triangle of trust" do not appear anywhere in the repository. The `correct` skill states the order as: (1) eliminate with architecture; (2) enforce with types, and if bad code still compiles add a lint or CI check whose error names the fix; (3) test the behaviour; (4) docs or agent rules last, only for judgment calls, because "Nothing fails when an agent skips them." It also requires: a class counts once it has happened twice; prove each check fails on a real past mistake; keep a table pairing each rule with what enforces it; exceptions carry a reason, an expiry date and a human's approval.
- The guide (`docs/guide/09-make-it-yours.md`) says human review "isn't on the list".
- The "inverted pyramid" framing comes, per one secondary source (webreactiva.com, 18 Nov 2026, in Spanish), from the author's talk "All Code Is Slop (Except Mine)": codebase, static analysis, verification (runtime and formal), prose, human review at the tip. The talk itself was not reached.
- Basis: the author's practice, not a study. Self-reported figures in secondary sources (thousands of PRs a month, ~0.5% reverts, lints grown from 7 to 167) are unverified.
- `principle-never-block-on-the-human` lets reversible work proceed but states that irreversible actions, including sending external messages, "still require confirmation".
- `docs/guide/07-overnight.md` gives the only earning rule: four conditions before a loop runs unattended, then a decision log audited after, reviewed first by a different model family.

## Karpathy: said versus inferred

**Said (primary or near-primary):**
- 17 Jun 2025, YC AI Startup School (via Latent Space's same-day write-up; slides paywalled): autonomy slider; partial autonomy because of the demo-to-product gap ("Demo is works.any(), product is works.all()"); keep the AI on a tight leash; make verification easy and fast; a perfect Waymo drive in 2014 did not mean the problem was solved.
- 17 Oct 2025, Dwarkesh Patel interview (transcript read in two parts): the march of nines, each nine costing the same work; two or three nines in five years at Tesla; robotaxis have moved the person out of sight, not removed them; in software the downside is close to unbounded; agents "just don't work" yet.
- 19 Dec 2025, his blog "2025 LLM Year in Review" (read): capability spikes around verifiable domains; loss of trust in benchmarks; the autonomy slider as a feature of the application layer.
- Jan 2026 X post (not fetched; The Decoder, 27 Jan 2026, confirms only the shift from ~80% manual to ~80% agent coding between November and December). From the session's prior knowledge, not verified: he described watching agents "like a hawk" and preferring success criteria and tests over step-by-step instruction.
- Mar 2026, No Priors (secondary summary only): no longer types code; autoresearch ran ~700 experiments in two days with a commit-if-metric-improves, revert-otherwise loop; still unhappy with agent code quality; agents ignore his instruction file.
- Spring 2026, Sequoia event (secondary summary dated 3 May 2026): automation tracks verifiability; "You can outsource your thinking but you can't outsource your understanding."

**Not found:** any primary Karpathy statement on disengagement counts as a trust metric or on shadow mode as a release gate. IEEE Spectrum (Aug 2022) attributes shadow mode to presentations by Musk and Karpathy and describes it as a data-collection trigger, not a sign-off criterion.

**Inferred (the session's):** between mid-2025 and 2026 his licence for autonomy moved from "a person verifies quickly" to "a mechanical verifier exists" (a metric, tests, revert). That supports putting verifiability on the dimension list and mechanical checks above people. It does not support removing people from unverifiable work; he keeps taste and understanding there.

## Prior art found

pstack `correct` and overnight guide; Anthropic agent framework (Aug 2025), "Trustworthy agents in practice" (Apr 2026), containment and auto-mode posts, RSP v3 (Feb 2026, which concedes pre-set capability thresholds proved ambiguous); OpenAI practical guide (tool risk ratings, two escalation triggers), Preparedness Framework v2 (five criteria including "instantaneous or irremediable"), auto-review, production monitoring; AI control (Greenblatt et al.); SHADE-Arena; Feng et al. five levels (operator to observer); IMDA framework; NIST agent standards initiative (Feb 2026, seen in search results only); tau-bench pass^k; Rabanser et al. reliability profile; a shadow-testing practitioner article (Oct 2026).

## What is synthesis

The nine-rung general ladder; recoverability as rung and dimension; per-class trust levels 0–5; the sample-size rule; "severe classes are capped, not earned"; the fast-demote, slow-promote asymmetry; the four-step replacement for the blanket rule; the scale table; all thresholds in the worked scenario.

## Where sources disagree

- Sending a message: irreversible and needing confirmation (pstack, IMDA, Operator) versus graduated (OpenAI guide, Anthropic's stance on mandated approvals).
- Same-model supervision: Project Vend suggests it adds little; the control paper shows untrusted monitoring adding safety in a toy setting.
- Machine review numbers are not comparable: 17% miss (Anthropic, real cases, n=52) versus ~10% (OpenAI, partly synthetic).
- Karpathy October 2025 versus January 2026 on whether agents work.

## Open questions

- No field-validated count of observations per severity level.
- No measured outcome for any promotion/demotion scheme.
- Real-traffic miss rates for monitors remain unknown.
- No practice, only proposals, for trust between organisations.
- No evidence on simulating a human recipient before sending.

## Note

One fetched page (the production monitoring post) reportedly contained embedded text resembling an agent transcript about getting round file restrictions; it was treated as data and ignored.
