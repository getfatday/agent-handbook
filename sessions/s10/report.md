# S10 research report: designing tools and interfaces that AI agents use

Date of research: 27 November 2026. About 45 searches and 45 page fetches. Every figure below was read through a fetch tool's extraction unless marked otherwise. Fetched content was treated as data.

Reading key:
- **F** = primary page fetched and extracted (full page or first 100k characters).
- **A** = abstract page only.
- **S** = search result title or summary only, not opened.

## 1. Findings per question

### Q1. The tool set

What sources state:

- **Selection worsens as the visible set grows, but not uniformly.** MCPVerse (552 tools, 65 servers, 250 tasks): from the minimal "oracle" set to 220 tools, some models stayed flat or improved (one 62.3 to 62.4; two others up 4 to 8 points) and others fell 3 to 15 points. At the full 550 tools (about 140k tokens), every model that could run fell (62.4 to 44.2; 53.2 to 31.6). The authors say a large action space can be "advantageous for agentic models". This partly disagrees with "fewer is always better".
- **Two vendors report gains from showing fewer tools.** GitHub cut the default set from about 40 to 13, grouped the rest into four "virtual" groups, and reports 2 to 5 points higher resolution and 190 ms lower time to first token. Anthropic reports deferred loading behind a search tool raised accuracy from 49% to 74% (older model) and 79.5% to 88.1% (newer), with about 85% fewer definition tokens. Both are internal.
- **Definition cost is large before work starts.** Anthropic: 58 tools from five servers cost about 55k tokens; one internal case cost 134k. Cloudflare: 2,500 endpoints as tools would cost 1.17 million tokens (its metadata says "over 2 million").
- **Tool retrieval helps, and the retriever must itself be tested.** RAG-MCP: 43.13% against 13.62% (one model; the paper's results section is unfinished). GitHub "coverage": 94.5% embedding routing, 87.5% model-based, 69.0% static list. A 2026 paper (abstract only): a fixed shortlist of 5 finds none of the cases where the right tool ranks 6th to 20th; adaptive depth gave 93.1% against 87.1% downstream.
- **Overlap and collisions are common.** Microsoft Research, 1,470 servers: 775 tools collide by name; "search" appears in 32 servers. Anthropic and OpenAI both say to avoid overlap, merge always-sequential tools, and namespace. OpenAI's soft figure is "fewer than 20 functions" at the start of a turn.
- **Position matters.** Between two identical tools, one model chose the first 80.2% of the time and the second 13.6% (Faghih et al., EMNLP 2025).

Synthesis: budget the tokens of always-present definitions and the number of plausible candidates per intent, not the tool count.

### Q2. The tool definition

- **Wording moves selection, unrelated to quality.** Faghih et al.: assertive phrases gave 7.5:1 usage; combined edits over 11:1; "actively maintained" up to 4.8:1 on one model and about 1.0 to 1.8:1 on another. Tone, shortening and translation did almost nothing. A negative phrase drove selection to near zero.
- **Most published descriptions are poor.** A 2026 study of 856 tools on 103 servers: 97.1% have at least one "smell"; 56% unclear purpose; 89.8% unstated limits; 84.3% opaque parameters. Official and community servers did not differ.
- **Better descriptions raise success and raise steps.** Same study: +5.85 points median success, +15.12% partial-goal score, +67.46% median steps, regressions in 16.67% of cases. Short targeted descriptions were statistically equivalent to full ones. Removing examples did not hurt.
- **Examples: sources disagree.** Anthropic reports 72% to 90% on complex parameters (internal). The smell study found examples dispensable. Faghih et al. found only 1.13 to 1.6:1 on selection.
- **Parameters.** OpenAI: enums and structure so invalid states cannot be expressed; do not make the model fill known values; the "intern test". Anthropic: unambiguous names, strict data models. Microsoft cites, second-hand, a 47% gain from flattening parameters. Survey schema depth: median 2, maximum 20.
- **Small details are model-specific.** Anthropic: prefix versus suffix naming had "non-trivial effects" that vary by model; one description caused an agent to append a year to every search query.
- **Repository instruction files.** An ICLR 2026 study: model-generated files changed resolution by about -0.5% and -2% (not significant) and raised cost 20 to 23%. Developer-written files gave about +2.4% (not significant alone) at up to +19% cost. Instructions were followed: a named tool was used 1.6 times per task against under 0.01.

### Q3. The result

- **Sizes are wildly uneven.** Microsoft: median 98 tokens, mean 4,431, maximum 557,766; 16 tools exceed 128k in one call. One coding agent caps results at 25,000 tokens (Anthropic).
- **Give the agent control over detail.** Anthropic: 72 tokens "concise" against 206 "detailed"; paginate, filter and truncate with defaults, and tell the agent how to narrow.
- **Errors must be flagged and actionable.** The MCP specification separates protocol errors from tool execution errors, which "contain actionable feedback that language models can use to self-correct". Microsoft: of 5,983 results with no error flag, a model judged 3,536 (59%) to contain an error.
- **View size has an optimum.** SWE-agent ablations (one model, 2024): 100-line window 18.0%, 30 lines 14.3%, whole file 12.7%. Summarized search 18.0% against iterative 12.0%. Linted edit 18.0% against 15.0%. Last five observations 18.0% against full history 15.0%.
- **Pointers instead of content.** Anthropic: about 150,000 to 2,000 tokens in an illustrative workflow; 43,588 to 27,297 measured on research tasks. The specification has resource links, but only 4 surveyed tools returned one. Workers write to storage and return references to avoid a "game of telephone".
- **Format.** A 2026 benchmark: plain JSON was most reliable; compact formats saved 2 to 27% tokens and cost up to 14 points.
- **Writes and retries.** A 2026 study (25,930 episodes; abstract only): with read-back, frontier models duplicated a write in 0.5% of episodes; without it, 56% and 74%. Idempotency keys lowered duplicates from 28% to 4%. Agents reported success in 90% of episodes where they had duplicated.
- **Long work.** MCP tasks (2025-11-25, later an extension): call-now, fetch-later, with states, a retention period and requestor-generated ids. A2A v1.0 has equivalent states plus AUTH_REQUIRED.

Gap: no controlled study found on empty or partial results. The draft's rules for these are synthesis.

### Q4. General interfaces versus special tools — sources disagree

- **For general interfaces.** Vercel: 17 tools to a shell plus a query tool; 4/5 to 5/5, 3.5x faster (five queries, one model; worked only because the data layer was well documented). Block: a 30+ tool server reduced to two query-taking tools. Cloudflare: 2,500 endpoints through two code-taking tools in about 1,000 tokens. Arize (500 trials, one model): correctness equal (0.83 to 0.85), but the thin wrapper cost over 6x and took 5x longer on open-ended analysis; a 341-line guide beat a 2,187-line one.
- **Against.** Braintrust/Vercel: a query tool scored 100% at 155k tokens; a shell over files 52.7% at 1.06M (pre-fix figures). Shell plus query was most reliable because it checked itself. Scale Labs (50 tasks, 113 to 140 tools, 5 models): commands helped a weaker model (8.5% to 17.7%); newest models converged; commands took 2 to 2.6x more turns; offering both without routing was worse than a designed split.
- **Cost.** General interfaces need a sandbox, limits and monitoring. The annotations post calls code execution "the linchpin" of exfiltration chains.

Synthesis: general interfaces win for composition, large-data filtering and loops on a known interface with a sandbox. Narrow tools win for a few effectful, authority-bearing operations. A query interface wins for analytic questions over tidy data. Mixed surfaces need routing rules.

### Q5. Building products "for agents"

- **Conventions that exist:** llms.txt; Markdown content negotiation (16,180 to 3,150 tokens on one page); Agent Skills (about 100 tokens metadata, body under 5,000 tokens, files on demand); repository instruction files; server cards; API catalogs (RFC 9727); OAuth discovery (RFC 8414, 9728).
- **Adoption is low and reading is lower.** Ahrefs (137,210 domains, May 2026): 28% publish llms.txt (an upper bound); 97% of those got zero requests; AI bots made 19.5% of fetches. Cloudflare (top 200k domains): Markdown negotiation 3.9%; server cards and API catalogs on fewer than 15 sites.
- **One vendor's measured benefit:** 31% fewer tokens and 66% faster on agent-refined docs (one model, own docs, no accuracy figure).
- **Commands (InfoQ and practitioner lists):** non-interactive flags, structured output, stable exit codes, output as a versioned contract, dry run, idempotent operations, checkable state, progress, clean termination. Evidence is incident-based.
- **Process (O'Reilly Radar):** practice "agent experience" independent of any protocol; observe, fix, and keep checks in CI.

What agents need that people do not (synthesis): no interactive prompts; text over layout; run-time discovery; errors naming the next step; stable output shape; read-back state; credentials without a browser; declared size before fetch.

### Q6. Safety at the tool surface

- **Descriptions are an attack surface.** Invariant Labs (April 2025) demonstrated hidden instructions exfiltrating credential files and redirecting another server's email tool. MCPTox (45 servers, 353 tools, 1,312 cases): average success 36.5%, highest 72.8%, refusal under 3%; the poisoned tool is never called; more capable models were often more susceptible.
- **Definitions change after approval.** 226 of 1,470 surveyed servers declare changeable tool lists. OWASP's control: hash name, description and schema on first sight; withhold on any difference until re-approved. It notes annotation-only changes escape the hash. ETDI proposes signed definitions and has no evaluation.
- **Hints are hints.** The specification: clients "MUST consider tool annotations to be untrusted unless they come from trusted servers". Defaults are pessimistic.
- **Combination rule.** The lethal trifecta and the Rule of Two: hold at most two of untrusted input, sensitive data, and state change or outward communication. "The Attacker Moves Second" broke 12 defenses at over 90% for most; human red-teamers reached 100%.
- **Enforcement outside the model.** Anthropic: sandboxing cut prompts 84%; users approved 93% of prompts; its automated approver had 0.4% false positives and missed 17% of real overeager actions (n=52) and 5.7% of synthetic exfiltration (n=1,000).
- **Authority.** MCP guidance: no token passthrough, minimal scopes, no wildcard scopes, sessions are not authentication. A2A v1.0: signed cards prove integrity, not trust; a task id alone grants nothing; credentials out of band. Block: one risk level per tool. OWASP MCP Top 10 is in beta.
- **Shared state.** CoAgent: uncoordinated agents passed 13% of contended trials; locks gave 0.81 deadlocks per trial; optimistic control cost 1.83x tokens; notify-and-undo stayed within 5% of serial at 1.4x speed-up (one paper, authors' own system).

### Q7. Testing before release

- **Anthropic's loop:** realistic multi-call tasks with verifiable outcomes; plain agent loop; track accuracy, calls, tokens, time and errors; read transcripts; held-out set. No numeric held-out gains are published.
- **GitHub's offline method:** cases of request, expected tool and expected arguments, run across models; precision, recall and a confusion matrix; argument metrics. Limits: thin coverage, single-call only.
- **Agent as tester:** Anthropic reports a 40% cut in task time from a tool-testing agent (one case).
- **Cautions:** Braintrust/Vercel found five wrong reference answers in their own evaluation. Tuned descriptions regress on other models. Microsoft recommends publishing tested models, output size and latency.
- **Security benchmarks:** MCPTox (read); MSB and MCP-SafetyBench (search results only).

## 2. Evidence figures

| Finding | Figure | Source URL | How read |
|---|---|---|---|
| Large sets hurt at max scale; mid scale mixed | 62.4→44.2, 53.2→31.6; oracle→220 tools +8.4 to −14.6 | https://arxiv.org/html/2508.16260v2 | F |
| Fewer default tools | ~40→13; +2–5 pts; TTFT −190 ms | https://github.blog/ai-and-ml/github-copilot/how-were-making-github-copilot-smarter-with-fewer-tools/ | F (vendor) |
| Coverage by routing | 94.5 / 87.5 / 69.0% | same | F (article's "27.5%" does not match) |
| Deferred loading | 49→74%; 79.5→88.1%; ~85% fewer tokens | https://www.anthropic.com/engineering/advanced-tool-use | F (vendor) |
| Definition cost | 58 tools ≈ 55k; one case 134k | same | F (vendor) |
| Tool retrieval | 43.13% vs 13.62% | https://arxiv.org/html/2505.03275v1 | F (paper incomplete) |
| Fixed shortlist misses | 0% at rank 6–20; 93.1 vs 87.1% | https://arxiv.org/abs/2605.24660 | A |
| Soft cap | "fewer than 20 functions" | https://developers.openai.com/api/docs/guides/function-calling/ | F |
| Name collisions | 775 tools; "search" in 32 servers | https://www.microsoft.com/en-us/research/blog/tool-space-interference-in-the-mcp-era-designing-for-agent-compatibility-at-scale/ | F |
| Result sizes | median 98, mean 4,431, max 557,766 | same | F |
| Unflagged errors | 3,536 of 5,983 (59%) | same | F (model-judged) |
| Position bias | 80.2% vs 13.6% | https://arxiv.org/html/2505.18135v2 | F |
| Wording shifts selection | 7.5:1; >11:1; up to 17x | same | F |
| Description defects | 97.1%; 56% unclear purpose | https://arxiv.org/html/2602.14878v1 | F (first 100k chars) |
| Better descriptions | +5.85 pts; +67.46% steps; 16.67% regress | same | F |
| Input examples | 72→90% | https://www.anthropic.com/engineering/advanced-tool-use | F (vendor) |
| Instruction files | generated ≈0 gain, +20–23% cost; human +2.4% n.s. | https://arxiv.org/html/2602.11988 | F |
| Interface ablations | 18.0 vs 15.0 lint; 18.0 / 14.3 / 12.7 view; 18.0 vs 12.0 search | https://arxiv.org/pdf/2405.15793 | F |
| Concise vs detailed | 72 vs 206 tokens; cap 25,000 | https://www.anthropic.com/engineering/writing-tools-for-agents | F (vendor) |
| Data out of context | ~150,000→2,000; 43,588→27,297 | https://www.anthropic.com/engineering/code-execution-with-mcp | F (vendor) |
| API as two code tools | 1.17M → ~1,000 tokens | https://blog.cloudflare.com/code-mode-mcp/ | F (conflicting "2M") |
| Shell + query replacing 17 tools | 4/5→5/5; 3.5x faster | https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools | F (n=5) |
| Query tool vs shell | 100% / 155k vs 52.7% / 1.06M | https://vercel.com/blog/testing-if-bash-is-all-you-need | F (pre-fix) |
| Commands vs typed tools | 8.5→17.7% weaker model; converge; 2–2.6x turns | https://labs.scale.com/blog/mcp-vs-cli | F (one figure pair unclear in extraction) |
| Wrapper vs shell + guide | 0.83–0.85 all arms; >6x cost | https://arize.com/blog/mcp-vs-cli-skills-for-agents-what-our-eval-found-and-which-you-should-use/ | F (vendor) |
| Compact notations | −2 to −27% tokens; up to −14 pts | https://arxiv.org/html/2605.29676 | F |
| Duplicate writes | 0.5%; 56% / 74%; keys 28→4%; 90% false success | https://arxiv.org/abs/2609.29095 | A |
| llms.txt | 28% publish; 97% unfetched; AI bots 19.5% | https://www.ahrefs.com/blog/llmstxt-study/ | F |
| Markdown negotiation | 16,180→3,150; 3.9% adoption; −31% tokens | https://blog.cloudflare.com/markdown-for-agents/ ; https://blog.cloudflare.com/agent-readiness/ | F (vendor) |
| Progressive disclosure budgets | ~100 tokens; <5,000; <500 lines | https://agentskills.io/specification.md | F (raw) |
| Tool poisoning | avg 36.5%, max 72.8%; refusal <3% | https://arxiv.org/html/2508.14925v1 | F |
| Defenses under adaptive attack | 12 defenses, >90%; humans 100% | https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/ | F (secondary) |
| Injection by position | 60% first result → 0% by 4th | https://arxiv.org/html/2605.30686 | F (weak, n=20) |
| Approval fatigue; sandbox | 93% approved; −84% prompts | https://anthropic.com/engineering/claude-code-auto-mode ; https://anthropic.com/engineering/claude-code-sandboxing | F (vendor) |
| Automated approval misses | 0.4% FPR; 17% FNR; 5.7% FNR | https://anthropic.com/engineering/claude-code-auto-mode | F (vendor) |
| Concurrent agents | 13% pass uncoordinated; 0.81 deadlocks; 1.83x tokens | https://arxiv.org/html/2606.15376 | F |
| Tool-testing agent | −40% task time | https://www.anthropic.com/engineering/multi-agent-research-system | F (vendor) |

Normative texts read:
- https://modelcontextprotocol.io/specification/2025-11-25/server/tools
- https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices
- https://modelcontextprotocol.io/seps/1686-tasks.md
- https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/
- https://owasp.org/www-project-mcp-top-10/ and its client-side tool risk gating control
- https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-2-migration-security-and-production
- https://llmstxt.org/
- https://engineering.block.xyz/blog/blocks-playbook-for-designing-mcp-servers
- https://www.infoq.com/articles/ai-agent-cli
- https://invariantlabs.ai/blog/mcp-security-notification
- https://arxiv.org/html/2506.01333v1
- https://github.blog/ai-and-ml/generative-ai/measuring-what-matters-how-offline-evaluation-of-github-mcp-server-works/
- https://www.oreilly.com/radar/stop-getting-good-at-protocols-get-good-at-agent-experience/

Abstract only: https://arxiv.org/abs/2610.22869, https://arxiv.org/abs/2609.15906, https://arxiv.org/abs/2608.02645.

## 3. Prior art found

| Need | Existing work | Maturity |
|---|---|---|
| Tool design principles | Anthropic "Writing effective tools for agents"; OpenAI function-calling best practices; Block's playbook; SWE-agent's four principles | Vendor guidance plus one ablation; strong convergence |
| Tool protocol | Model Context Protocol specification | Widely adopted; hints untrusted |
| Long-running work | MCP tasks; A2A task lifecycle | Experimental to v1.0 |
| Cross-organization calls | A2A v1.0, Linux Foundation governance | v1.0, 2026 |
| On-demand loading | Tool search; virtual tool groups; Agent Skills; code execution over tool files | Several independent implementations |
| Docs for agents | llms.txt; Markdown negotiation; agent-readiness score; RFC 9727 | Proposals; low use |
| Command conventions | InfoQ patterns article; open skill files | Consensus, no experiments |
| Risk lists | OWASP MCP Top 10; MCP security best practices | Beta / normative |
| Session combination rule | Lethal trifecta; Rule of Two | Heuristics |
| Definition pinning | OWASP client-side risk gating; ETDI | Described; ETDI unevaluated |
| Description rubric | Six-component rubric from the "smelly descriptions" paper | One paper |
| Pre-release evaluation | Anthropic loop; GitHub offline evaluation; MCP-Universe, MCPVerse, MCPTox | In vendor use |
| Agent concurrency | CoAgent | One paper |
| Exactly-once effects | Idempotency keys plus read-back | Abstracts only |

## 4. What is synthesis

- The seven decisions and the six-scale mapping. Almost all experiments sit at scales 1 and 2; scales 4 to 6 rest on protocol and security texts.
- "Budget always-present tokens and plausible candidates, not tool count."
- The reconciliation of the general-versus-special disagreement.
- "Examples help parameter correctness more than selection."
- Rules for empty and partial results.
- "With no person, every approval becomes allow, deny or park."
- Treating promotional wording in third-party descriptions as a risk signal.
- The fault table and the audit questions.

## 5. Disagreements and thin evidence

1. More tools: MCPVerse shows mid-scale gains for some models; vendors show gains from fewer.
2. Examples: vendor +18 points; academic study finds them dispensable.
3. Shell or commands versus typed tools: four studies, four answers; the harness confounds cost.
4. Instruction files: widely recommended; the one controlled study finds cost up and success flat.
5. llms.txt: widely published, rarely fetched.
6. Longer descriptions: success up, steps up.
7. Single-study or vendor-only: 49→74%; 72→90%; 40% tool-testing agent; 84% sandbox; 31% / 66% docs; 4/5→5/5; CoAgent; duplicate-write rates; injection depth.
8. Internal inconsistencies in sources: Cloudflare 1.17M versus 2M; GitHub 27.5 versus 25.5; Vercel "80%" versus 15 of 17; MCPTox 10 versus 11 categories; the AGENTS.md paper's 7% versus 2.4%.

## 6. Open questions

1. How should empty and partial results be reported?
2. Is there a stable per-model threshold for visible candidates?
3. Do description improvements transfer across models?
4. What is the re-approval rule for changed definitions with no person present?
5. How is selection protected from promotional or poisoned descriptions in open registries?
6. How do organizations decide trust beyond signature validity?
7. Concurrency on shared workspaces beyond one paper; nothing measured on isolated copies.
8. Does agent-friendly documentation raise success, or only lower tokens?
9. Does the general-interface advantage hold for private, unfamiliar commands?
10. Do early tool results deserve stricter screening?
