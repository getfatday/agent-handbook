# Where the handbook's own text names a product, tool or vendor, and what the manuals say about keeping rules apart from solutions

Research for issue 94 of `getfatday/agent-handbook`. Reading only. Nothing under `library/` was changed, no instance was removed anywhere, and no D or N number was taken. No instance is called a fault here: that judgment is the owner's.

- Repository read at `origin/main` = `f0fd4a02cd4252c83d8e6b4e884ad32f5e922224`, from a worktree of that commit.
- Map body (issue 20) read through the REST API at 2026-11-29T15:59:34Z; GitHub gave its `updated_at` as 2026-11-29T15:55:59Z.
- No outside source was read.

## 1. The answer in brief

1. **The twelve manuals name no product, tool, vendor, host, protocol or vendor file name.** This rests on a reading of the whole vocabulary of the twelve `manual.html` files (2,651 distinct words, every one looked at), not only on a search for chosen names. Sections 4 and 5 give the method and its limits.
2. **The front pages name none in text that a reader is shown.** The one exception in `library/` outside the sources level is `library/index.html`, whose markup loads fonts from two Google hosts and names seven fonts of vendors.
3. **The manuals point at products without naming them**, 118 times by one phrase pattern, nearly all in ARA-008 to ARA-012 and nearly all in statements of evidence ("one party that sells a model", "one open format for such procedures"). Whether such a pointer counts as a named solution is not stated anywhere in the library.
4. **`HANDOFF.md` and the map name products and tools; `README.md` names none; `CLAUDE.md` names one (`python3`).** The coordinator's statement is confirmed for the map and `HANDOFF.md` and corrected for `README.md` and `CLAUDE.md` (Section 9).
5. **What the manuals say on keeping names out is one sentence of description, not a numbered rule**: "It does not name products." It stands in Section 1 of each of the twelve manuals. It has no layer, no enforcer and no register row. `read.html` says where product names do stand: "Transcripts and research reports ... They name products."
6. **The manuals do have places for what is bound to one host or one product**: host facts, a card in the catalog, a procedure, a look record. They are places in a system that a reader builds. No sentence says they are places in this library.
7. **No script and no written review condition looks for a named product** (Section 8).
8. **"Solution" in the glossary is not the owner's sense.** The glossary's word is about dependence ("A thing that other work will depend on"), with or without a name. "Recipe" and "cookbook" are nowhere in the library's authoritative text. "Pattern" is not a term. "Plan" is a term with a narrower sense than his (Section 7).

## 2. Sources and how each was read

| Source | How read |
|---|---|
| `library/sessions/s1` to `s12` `manual.html` (twelve) | Not read whole as prose. The whole vocabulary of all twelve was extracted by script (tags, styles and scripts removed; `aria-label`, `title` and `alt` text kept) and every distinct word read. Raw files searched for the list in Section 4. Read as prose, by section: ARA-001 Sections 1, 3, 6, 10; ARA-003 Section 5; ARA-004 Sections 1, 2, 4, 5, 12; ARA-006 Section 4; ARA-010 Sections 1, 10; the first lines of each "Apply to another system" section; the opening of ARA-003 Sections 1 and 2. Other sections: only the sentences that a pattern search returned. |
| `library/front/KERNEL.md` | Read in full. |
| `library/front/kernel.html` | Vocabulary compared with `KERNEL.md` (the same 816 distinct words) and raw file searched. Not read as prose. |
| `library/front/read.html` | Read in full (Sections 1 to 7). |
| `library/front/unified.html`, `log.html`, `SYMPTOMS.md`, `symptoms.html` | Vocabulary read (every word not already in the manuals' vocabulary) and raw files searched. Not read as prose. |
| `library/front/GLOSSARY.md` | Head read; the entries named in Section 7 read; every word not in the manuals' vocabulary read (270 words, most from "avoid" lines); raw file searched. Not read whole as prose. |
| `library/front/glossary.html` | Vocabulary and raw search only. |
| `library/index.html` | Vocabulary with scripts kept, raw search, and lines 7 to 21 and 120 to 130 read. |
| `README.md`, `HANDOFF.md`, `CLAUDE.md` | Read in full. |
| `tools/chk.py`, `vfy.py`, `vfy2.py`, `sec.py`, `.github/workflows/library-check.yml` | Read in full. `tools/mkidx.py`: searched only. |
| Each `sources.html` (13), `transcript.md` (13), `report*.md` (13), `research/drafts/*.md` (7) | Searched and counted only. Transcript lines that a pattern returned were read as single lines. |
| Map body, issue 20 | Read in full at the time given above. |

## 3. Part 1: the table of instances, by file

**The classes are this worker's.** Each instance has one:

- **RULE**: in a rule or a step.
- **EXAMPLE**: in an example that is marked as an example.
- **EVIDENCE**: in a statement of evidence or of a source.
- **STATE**: in a statement of this effort's own state.
- **MACHINERY**: a fifth class that the ticket did not give, added because one file needed it: in markup, style or script of a page, not in text that a reader is shown.

An instance is one name in one place. A name of the repository's own files (`library/front/KERNEL.md`, `tools/chk.py`, an ARA number) is not counted as an instance.

### 3.1 The twelve manuals

Count of named products, tools, vendors, hosts, protocols and vendor file names in each manual: **0**.

| File | Count | What was searched |
|---|---|---|
| `s1/manual.html` (ARA-001) | 0 | Whole vocabulary read; the 166 names of Section 4 searched in the raw file. Nothing found. |
| `s2/manual.html` (ARA-002) | 0 | The same. Nothing found. |
| `s3/manual.html` (ARA-003) | 0 | The same. Nothing found. |
| `s4/manual.html` (ARA-004) | 0 | The same. Nothing found. |
| `s5/manual.html` (ARA-005) | 0 | The same. Nothing found. |
| `s6/manual.html` (ARA-006) | 0 | The same. Nothing found. |
| `s7/manual.html` (ARA-007) | 0 | The same. The list word "skill" was found 4 times, each in its plain sense of a person's ability (Section 4: "needs more skill than the person who did all the work"). |
| `s8/manual.html` (ARA-008) | 0 | The same. Nothing found. |
| `s9/manual.html` (ARA-009) | 0 | The same. Nothing found. |
| `s10/manual.html` (ARA-010) | 0 | The same. Nothing found. |
| `s11/manual.html` (ARA-011) | 0 | The same. Nothing found. |
| `s12/manual.html` (ARA-012) | 0 | The same. Nothing found. |

No manual has an address of an outside site in a link, and none has a style block or a script.

**Three kinds of thing that are not names, reported so the owner can draw his line.** None is counted above.

(a) *A product or a source pointed at and not named.* Counted by one phrase pattern (given in Section 4), so the counts are a floor.

| Manual | Count | Example, with section | Class |
|---|---|---|---|
| ARA-001 to 004, 006, 007 | 0 | | |
| ARA-005 | 1 | Section 7: "One product can hold two classes." | RULE (a sentence of a method section; its neighbours were not read) |
| ARA-008 | 13 | Section 4: "That is the value of one product." | EVIDENCE |
| ARA-009 | 10 | Section 4: "One practitioner reports 700 rounds of the published loop with six kept changes" | EVIDENCE |
| ARA-010 | 43 | Section 10: "One open format for such procedures gives sizes: about 100 tokens for the name and the description, and fewer than 5,000 tokens for the method." | EVIDENCE |
| ARA-011 | 34 | Section 6: "One public weakness of an agent product for office work, made known in June 2025, shows why" | EVIDENCE |
| ARA-012 | 17 | Section 5: "One party that sells a model, for its own product." | EVIDENCE |

ARA-010 Section 1 states the convention: "Where a statement is a figure of one party that sells a related product, the text says \"one party that sells\"." ARA-011 Section 1 has the same sentence.

(b) *A word for a kind of tool.* Words such as "version control", "repository", "branch", "merge", "pipeline", "package", "hash", "command line", "browser", "sandbox", "telemetry", "tokens". Counted for a list of 34 such words (Section 4): ARA-001 28, ARA-002 10, ARA-003 4, ARA-004 15, ARA-005 28, ARA-006 40, ARA-007 13 (4 of them "skill" in its plain sense), ARA-008 20, ARA-009 46, ARA-010 122, ARA-011 76, ARA-012 5. Example in a rule, ARA-001 Section 3: "PROJECT | All people who work in this repository. | The command that runs the tests." Example in the kernel's terms: "Workspace: The files that a session can change, under version control."

(c) *A made-up field name.* ARA-001 Section 6 (a worked example): "Declare the host facts on each host: can_operate_browser, credential_method, build_party." and "counterpart, answer_path, approval_path". ARA-003 has `answer_path`, `approval_path` and `needs-input`. Nothing read says these are the fields of one product. Class: EXAMPLE in ARA-001; not classed in ARA-003, whose sentences were not read.

### 3.2 The kernel and the front pages

| File | Count | Rows, or what was searched |
|---|---|---|
| `front/KERNEL.md` | 0 | Read in full; the list searched. Nothing found. Kind-of-tool words as in (b): "version control" (Section 6), "command", "pipeline". |
| `front/kernel.html` | 0 | Same vocabulary as `KERNEL.md`; the list searched. Nothing found. |
| `front/read.html` | 0 | Read in full; the list searched. Nothing found. One pointer without a name, Section 7, BASIS: "Rules 1 to 3 and rule 9 come from a public domain-modeling procedure that keeps one glossary file with opinionated terms, tight definitions and a list of aliases to avoid." Class: EVIDENCE. |
| `front/unified.html` | 0 | Vocabulary and the list. Nothing found. |
| `front/log.html` | 0 | Vocabulary and the list. Nothing found. It repeats pointers of kind (a) from the manuals' "Resolved differences" sections, and has one field name, Section 2: "N-14 \| operator_present (host fact) \| counterpart (session fact)". |
| `front/GLOSSARY.md` | 0 | Vocabulary and the list. No product, vendor or host is named. The words that the list found ("skill", "plugin", "hook", "subagent", "README", "RFC") are all on "avoid" lines, for example "**Procedure** ... _Avoid_: skill, playbook, runbook, command" and "**Package** ... _Avoid_: plugin, bundle, extension". They are words of hosts in common use, not names of one. 34 "avoid" lines hold a word from this worker's own list of such words. Class of each: RULE (an "avoid" line tells the writer which word not to use). |
| `front/glossary.html` | 0 | Vocabulary and the list: as `GLOSSARY.md`. |
| `front/SYMPTOMS.md`, `front/symptoms.html` | 0 | Vocabulary and the list. Nothing found; "skill" once, in the row SKILL LOSS copied from ARA-007. |
| `library/index.html` | 9 | See the rows below. |

`library/index.html`, 9 instances, all MACHINERY:

| Line | Instance | Class |
|---|---|---|
| 7 | `<link rel="preconnect" href="https://fonts.googleapis.com">` | MACHINERY |
| 8 | `<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>` | MACHINERY |
| 9, 20, 21 | "IBM Plex Sans" and "IBM Plex Mono", loaded from the first host (two names) | MACHINERY |
| 20 | `-apple-system`, "Segoe UI" (fallback fonts) | MACHINERY |
| 21 | "Menlo", "Consolas" (fallback fonts) | MACHINERY |
| script | Calls of the browser's own interface (`document.getElementById`, `navigator.clipboard.writeText`, `fetch`): counted as one instance of a named platform interface | MACHINERY |

The text that the page shows a reader (lines 120 to 130 and the labels of its list) names no product.

### 3.3 `README.md`, `HANDOFF.md`, `CLAUDE.md`

**`README.md`: 0.** Read in full. It names no planning skill, no tracker and no host. Nearest: "Open `library/index.html` in a browser" (a kind of tool), "issues describing where a rule was wrong" (a tracker feature, not named), "web pages", "AI sessions". It says of the handbook: "Tool-neutral rules".

**`CLAUDE.md`: 1.**

| Line | Instance | Class |
|---|---|---|
| 7 | "run `python3 tools/chk.py library` and fix what it reports" | RULE |

The file's own name is a file name that one vendor's host reads. That name is not in its text; it is counted where another file states it.

**`HANDOFF.md`: 17.**

| Line | Section | Instance | Class |
|---|---|---|---|
| 9 | State | "**Published copy:** https://claude.ai/artifact/VtswaFtAK3ueEgGWfpKj1E" | STATE |
| 47 | How a change is made, step 5 | "**Mechanical checks:** `python3 tools/chk.py library`" | RULE |
| 78 | Where our own process breaks the handbook | "a GitHub proxy outside the session attaches the owner's admin credential ... one account, `getfatday`" | STATE |
| 84 | Guards | "by read-only calls to GitHub" | STATE |
| 86 | Guards | "`.github/workflows/library-check.yml` is on `main`. Its `check` job runs ... on every `pull_request` event" | STATE |
| 87 | Guards | "It needs `node` to read the index." | STATE |
| 88 | Guards | "GitHub reports `protected: false` and no rulesets." | STATE |
| 89 | Guards | "(the initial load, README, this file, `CLAUDE.md`)" | STATE |
| 90 | Guards | "GitHub records both merged pull requests as merged by `getfatday`" | STATE |
| 94 | The map and the tracker | "Planning is run on GitHub issue 20 of this repository (label `wayfinder:map`)" (two names: the tracker and the planning skill) | STATE |
| 96 | The map and the tracker | branch names `github-mechanisms`, `proxy-refusals`, `worker-hosts` | STATE |
| 107 | Open items | "skillsaw" | EVIDENCE |
| 107 | Open items | "SARIF 2.1.0" | EVIDENCE |
| 107 | Open items | "Conftest" | EVIDENCE |
| 107 | Open items | "agnix" | EVIDENCE |
| 107 | Open items | "the Agent Compatibility CLI" | EVIDENCE |
| 107 | Open items | "The published \"correct\" skill (`pstack/skills/correct/SKILL.md` in `cursor/plugins`)" | EVIDENCE |

Line 94 is one row with two names, so the rows are 17 and the names are 18. The words of one version-control tool that is not named ("commit", "push", "branch", "pull request", "merge") are throughout the file and are not counted.

### 3.4 The map (issue 20), as read at 2026-11-29T15:59:34Z

| Section | Count | Rows |
|---|---|---|
| Destination | 0 | Read in full; the list searched. Nothing found. ("repository" and "audit" are kinds.) |
| Notes | 12 | Below. |
| Not yet specified | 8 | Below. |
| Out of scope | 2 | Below. |
| Decisions so far | not itemised | Outside the parts the ticket names. The list found 79 hits in it, 36 of them inside the addresses of links. |

Notes:

| Instance | Class |
|---|---|
| "**Every session reads first:** `CLAUDE.md` (it binds)" | RULE |
| "**Skills.** `wayfinder` for the map; `grilling` and `domain-modeling` for every grilling ticket; `research` for research tickets; `prototype` for prototype tickets." (five skill names, counted as one instance of the planning skills) | RULE |
| "**Tracker.** GitHub issues on this repository. Tickets are sub-issues of this map" | RULE |
| "`gh issue` commands may fail where GraphQL is blocked; use the REST API through `gh api`." (the `gh` tool; GraphQL and REST are counted with it) | RULE |
| "It does not correct mistakes outside Wayfinder, which is its interface" | RULE |
| "Wayfinder's own limit still holds: one ticket per session, research excepted" | RULE |
| "the library-check workflow is on `main` (its pull request was merged at the owner's instruction), the `check` job [ran on `main` and passed](https://github.com/...)" | STATE |
| "a GitHub proxy outside the session attaches the owner's admin credential" | STATE |
| "(a push that deletes a branch, a push of anything not a branch, GraphQL, repositories not attached)" | STATE |
| "nothing read says it refuses a write to rulesets or branch protection ... So no GitHub rule is yet known to hold against a session." | STATE |
| The owner's words: "That's the whole point of getting the wayfinder" | EVIDENCE (a quotation) |
| "a search of Section 7 did not find them stated there, though `HANDOFF.md` and `CLAUDE.md` say it does" | STATE |

Not yet specified:

| Instance | Class |
|---|---|
| "Factory's Agent Readiness documents" | EVIDENCE |
| "the host's plugin-validation reference" (a host's document, the host not named) | EVIDENCE |
| "CIS Benchmarks" | EVIDENCE |
| "OpenSCAP" | EVIDENCE |
| "Allstar" | EVIDENCE |
| "Semgrep" | EVIDENCE |
| "Checkov" | EVIDENCE |
| "work items for `README.md`, `HANDOFF.md`, `CLAUDE.md` and this map" | STATE |

Out of scope:

| Instance | Class |
|---|---|
| "Forbidden by `CLAUDE.md`." | RULE |
| The footer under the section: "_Generated by [Claude Code](https://claude.ai/code)_" | MACHINERY |

## 4. The names and patterns searched for

**Method one, for the manuals: the whole vocabulary.** Every distinct word of the twelve `manual.html` files after tags, style and script were removed, with `aria-label`, `title` and `alt` text kept: 2,651 words without regard to case. All were read. No name of a product, vendor, host or protocol is among them. Words that are absent, by that reading: git, commit, hook, plugin, MCP, API, JSON, YAML, Markdown, HTTP, URL, email, cron, container, GitHub, Claude, any model or company name.

**Method two, for the front pages:** the same extraction, and every word that is not in the manuals' vocabulary was read (`KERNEL.md` 13, `read.html` 20, `unified.html` 11, `GLOSSARY.md` 270, `SYMPTOMS.md` 3, `log.html` 122, `index.html` with scripts 218).

**Method three, a fixed list, searched in the raw files** (166 entries; matched as whole words; without regard to case except the entries marked *):

Claude, Anthropic, OpenAI, ChatGPT, GPT, Codex*, Copilot*, Cursor*, Gemini*, Google, Microsoft, Amazon, AWS, Azure, Bedrock*, Vertex*, Meta*, Devin, Cognition, Windsurf, Kiro, Replit, Zed*, Warp*, JetBrains, Vercel, Cloudflare, Stripe*, Temporal*, Okta, Manus*, Letta, Mem0, Zep, LangChain, LangGraph, LangSmith, Langfuse, LlamaIndex, Braintrust, Arize, Chroma*, Playwright, OpenTelemetry, GitHub, GitLab, Bitbucket, Git*, Linear*, Jira*, Asana*, Atlassian, Slack*, Notion*, Obsidian, Paperclip, pstack, P-stack, Wayfinder, Pocock, Superpowers*, Beads*, Gas Town, OpenSpec, Spec Kit, BMAD, HumanLayer, Factory*, Karpathy, Willison, skillsaw, SARIF, Conftest, agnix, Semgrep, MCP*, Model Context Protocol, A2A, ACP*, JSON-RPC, JSON, YAML, TOML, XML, HTML, Markdown, CSV, HTTP, REST*, GraphQL, OAuth, OIDC, SAML, JWT, SSH, TLS, SHA-256, API*, CLI*, SDK*, IDE*, LLM*, RAG*, SWE-bench, Python, Node*, npm, JavaScript, TypeScript, Bash*, Docker, Kubernetes, Linux, macOS, Windows*, SQL, Postgres, SQLite, Redis, Kafka, Dolt, AGENTS.md, CLAUDE.md, SKILL.md, MEMORY.md, README, .cursorrules, llms.txt, PreToolUse, PostToolUse, SessionStart, WebFetch, WebSearch, TodoWrite, subagent, hook, plugin, skill, GDPR, HIPAA, CCPA, EU AI Act, NIST, ISO*, OWASP, IETF, RFC, W3C, OASIS, SAE*, FAA, Wikipedia, arXiv, IBM Plex, googleapis, gstatic, claude.ai, github.com, Opus*, Sonnet*, Haiku*, Duet*, Instinct*, Fable*, Expedia, getfatday.

The list was built from this worker's knowledge and from the capitalised words of the sources pages, transcripts and reports. A name that is neither on the list nor a distinct word that this worker knew to be a name was not found.

**Pattern for a product pointed at and not named (3.1 a):** "one / a / two / three / second / third party (or supplier, maker, vendor) that sells / makes / runs"; "one product"; "its maker"; "one supplier"; "one open format"; "one published / public loop / weakness / format / convention"; "press account"; "practitioner article / report"; "one firm / bank / company / laboratory / regulator".

**List for kinds of tool (3.1 b):** version control, repository, branch, merge, lint, lints, browser, terminal, sandbox, pipeline, password, token, tokens, hash, encryption, telemetry, web, mail, pager, script, parser, compile, schema, proxy, command line(s), package, skill, site(s), search service(s), sign-in, exit code(s), workbook.

**Other patterns:** addresses in `href` and `src`; `font-family`; "product", "vendor", "does not name", "names no", "neutral", "agnostic", "any agent system", "host facts", "outside the package", "pattern", "recipe", "cookbook", "playbook", "method".

## 5. Part 2: the sources level, counts only

Each Appendix A (`sources.html`), transcript and research report has no authority (`read.html` Section 2, row 5: "Nothing. They are evidence of how a statement was made."). They are given here as **a count by file and not each instance.** The count is the number of matches of the fixed list of Section 4 in the raw file, link addresses included. It is a floor for names and it includes some plain words ("skill", "HTML").

| Session | `sources.html` | `transcript.md` | `report.md` | `report2.md` |
|---|---|---|---|---|
| k1 (kernel) | 5 | 8 | | |
| s1 | 23 | 285 | | |
| s2 | 56 | 115 | 731 | |
| s3 | 59 | 49 | 198 | |
| s4 | 46 | 49 | 232 | |
| s5 | 0 | 51 | 334 | 329 |
| s6 | 1 | 41 | 422 | |
| s7 | 38 | 5 | 82 | |
| s8 | 72 | 11 | 114 | |
| s9 | 76 | 0 | 79 | |
| s10 | 146 | 18 | 132 | |
| s11 | 73 | 10 | 83 | |
| s12 | 55 | 12 | 55 | 16 |

`s5/sources.html` and `s6/sources.html` hold no link address at all and gave 0 and 1: on this count they describe their sources without names. They were not read to confirm that. `research/drafts/` (not among the ticket's sources): `s7-draft.md` 3 ("skill"), `s10-draft.md` 1 ("API"), `s12b-draft.md` 1 ("Meta"), the other four 0.

## 6. Part 3: what the manuals already say about keeping rules apart from solutions

### 6.1 Statements that the text names no product

| Where | Quotation |
|---|---|
| Section 1 ("Purpose and application") of each of ARA-001 to ARA-012 | "It does not name products." (ARA-001 in full: "It applies to any agent system. It does not name products.") |
| Head of each manual, of both kernel forms, of `read.html`, `unified.html`, `log.html`, `glossary.html`, both symptom-index forms | The mark "VENDOR-NEUTRAL". (`GLOSSARY.md` and `index.html` do not carry the mark.) |
| `GLOSSARY.md`, head | "It is vendor-neutral and names no products." |
| `read.html` Section 1, table | "Transcripts and research reports \| The raw record of each session. They name products. \| Load the history into a new session. They are evidence. They are not the architecture." |
| `read.html` Section 2, row 5 | "Appendix A, transcripts, reports \| Nothing. They are evidence of how a statement was made. Do not take a rule or a term from them." |
| ARA-010 Section 1 (and ARA-011 Section 1) | "Where a statement is a figure of one party that sells a related product, the text says \"one party that sells\"." |

Each of these describes the text. None is a numbered rule, none names a layer or an enforcer, and `read.html` Section 7, the ten rules for a change, has no rule that a manual names no product. The requirement is stated as an instruction only at the sources level, in the transcripts, which have no authority: `s10/transcript.md` line 11, "I need tooling-agnostic, vendor-neutral PRINCIPLES (not 'use product X')"; `s2/transcript.md` line 128, the owner's words as that file records them, "without naming any specific tools or LLMs".

### 6.2 Rules that keep what is bound to one host apart from a rule

| Where | Quotation |
|---|---|
| Kernel, principle 8 | "Do not put a host capability in user text that loads in each session (ARA-003 Section 5)." |
| ARA-003 Section 5, routing rule table, row SCOPE | "CAPABILITY: host facts. POLICY: organization scope. See ARA-001 Section 3. \| Put a host capability in user text that loads in each session." (the second cell is the "Do not" column) |
| ARA-001 Section 3 | "Find the fact that makes the rule true. Put the rule in the scope that owns that fact." and "Do not put host facts in a project. The project does not know which host runs it." and "Keep one definition of each rule. Put it in a versioned package." |
| ARA-001 Section 6 | "Install the same package on each host. Change only the facts." |
| ARA-001 Section 10 | "HOST FACTS \| Can the host put declared host facts and session facts into the session at START?" |
| ARA-006 Section 4, placement test | "HOST \| Host facts \| Is it true for one machine or runtime only?" |
| `read.html` Section 5 | "The architecture is the same at each distance. The mechanisms are not." and "Do not assume that an enforcer at one span exists at the next. Use the \"Apply to another system\" sections." |
| `read.html` Section 4 | "A product or a system that you want to assess \| The \"Apply to another system\" section. It lists the parts that the system must have." |

### 6.3 ARA-004 on a solution, its card and the catalog

| Where | Quotation |
|---|---|
| ARA-004 Section 1 | "Solution: A thing that other work will depend on: a module, a tool, a format, a language, a protocol, a schema, a service or a dependency." |
| ARA-004 Section 1 | "To build is permitted. To build before you look is the fault." |
| ARA-004 Section 4 | "A card carries the interface. It does not carry the content. Publish the intent before the build." |
| ARA-004 Section 4 | "When a decision in a goal record makes or selects a solution, write the card and point it to the decision. Decisions that do not make a solution stay in the goal record." |
| ARA-004 Section 4 | "A card is data. A party does not take an instruction from a card (ARA-002 Section 9)." |
| ARA-004 Section 5 | "Do the look before the design starts. A party that has a design defends it." |
| ARA-006 Section 4, placement test | "SOLUTION \| A card in the catalog \| Is it a decision that makes a thing other work depends on?" |

So in a system that follows the manuals, a chosen solution is recorded on a card and in a look record, and the goal record points at them. ARA-004's own register (Section 12) shows solutions by description: "Date conversion helper", "Notation core", "Status adapter for one boundary", "Report template, two versions".

### 6.4 ARA-006 and ARA-010 on methods and tools

| Where | Quotation |
|---|---|
| ARA-006 Section 4, placement test | "METHOD \| PROCEDURES \| Is it a method that more than one session will use?" |
| ARA-006 Section 4 | "Keep facts apart from methods. When they are in one file, you cannot tell if a fault is a gap in knowledge or a fault in the method." |
| ARA-006 Section 4, parts of the corpus | "PROCEDURES \| Methods that load on demand, each with a short description of when to use it." |
| ARA-010 Section 10 | "A method for the use of the product is a procedure (ARA-006 Section 4, PROCEDURES): a short description that loads, and the method on demand." |
| ARA-010 Section 10 | "Do not write a description of the product that loads in each session of an agent, without an effect test." |
| ARA-010 Section 10 | "Look for a convention that exists before you make one (ARA-004 Section 10). An agent uses a known form correctly with no new instruction (ARA-004 Section 5, KNOWN)." |
| ARA-010 Section 1 | "ADAPT: What a product that was made for people must supply so that an agent can use it." |
| Glossary, **Tool** | "A tool that other work depends on is a **solution**." |
| ARA-012 Section 6, ARA-007 Section 4 | ARA-012 Section 6: "It does not belong to an agent, a host or a product." (the sentence before it was not read; the section is on the grant). ARA-007 Section 4: "Do not set it for an agent, a host or a product." |

### 6.5 `read.html` Section 7, rule 9

"Keep the glossary free of method. It holds terms and definitions. A rule goes into a manual." `HANDOFF.md` gives it correctly as "Keep the glossary free of method." The rule keeps method out of the glossary. It says nothing on a product or a solution.

## 7. Part 4: the words

| Word | Glossary line (`GLOSSARY.md`) | On an "avoid" line? |
|---|---|---|
| solution | "**Solution**: A thing that other work will depend on: a module, a tool, a format, a language, a protocol, a schema, a service or a dependency. _Avoid_: component, library, asset, capability" | No. |
| plan | "**Plan**: The **units** of a **goal**, their order and their acceptance conditions. _Avoid_: roadmap, spec, map" | Yes, as a word for something else: under **Intent**, "_Avoid_: plan, proposal, draft, RFC"; and "plan file" under **Goal record**. |
| pattern | No entry. | No. It is a plain word in the library: the section title "The same pattern at each span"; the kernel, Section 2, "A principle is a pattern of the manuals, not a rule."; ARA-004 Section 3, "5 WORLD \| Public solutions, standards and known patterns."; 39 sentences in the manuals in all. |
| procedure | "**Procedure**: A method in ordered steps that loads on demand, with a short description of when to use it. _Avoid_: skill, playbook, runbook, command" | No. |
| recipe | No entry. The word is not in the vocabulary of the manuals or of any front page. "Cookbook" likewise. | No. The nearest words, "playbook" and "runbook", are on the "avoid" lines of **Procedure** and **Closing plan**. |

Also on "avoid" lines and near his words: "principle" (under **Rule**: "_Avoid_: guideline, policy, guardrail, convention, principle"), which the kernel uses as a label ("Twenty principles") and says is not a term; "product" (under **Platform**: "_Avoid_: agent OS, system, product"), which all twelve manuals use in "It does not name products." and ARA-010 uses as the subject of ADAPT.

**Are the two senses of "solution" the same? No.**

- The kernel's line, "Solution: A thing that other work will depend on", and the glossary's fuller line define a solution by dependence: a thing is a solution when other work will rest on it. It can be a thing that the goal itself builds and that has no name outside the goal ("Date conversion helper"). A named product that nothing depends on is not a solution in this sense.
- The owner's rule, as the ticket records it, uses the word for a named product or tool that stands in a text where a plan or a pattern should stand.
- They meet in one case: a named product or tool that a look found and that other work will depend on. The glossary's word for that, before it is chosen, is **Option** ("A **solution** that a **look** found.").
- The glossary has no word for "a named product, tool or vendor" as such. "Product" is on an "avoid" line.

**"Plan" also differs.** In the glossary a plan is the units of one goal with their order and acceptance conditions. In the owner's words on the map ("The material that we created to prepare for this is the plan"; "the plan itself needs to contain no solutions") it is the handbook and the planning text of the effort. Under **Goal**, "destination" is on the "avoid" line, and under **Plan** and **Goal record**, "map" is; the map's own section titles use both.

## 8. Part 5: does any check or test condition look for a named product?

**No.** Reading only; nothing was run.

`tools/chk.py` (35 lines, read in full) fails on three things and no other:

```
22  if x.err or x.st: bad+=1; print('UNBALANCED',p,x.err[:3],x.st[:3])
23  for m in re.findall(r'<script|\bon\w+\s*=|javascript:|<iframe|<form',t) if 'index.html' not in p else []: (print('ACTIVE',p,m), act.append(p))
31  missing=[s for s in srcs if not os.path.exists(L+'/'+s)]
33  if bad or act or missing:
34      print('CHECK FAILED'); sys.exit(1)
```

Its one text pattern is on line 23 and holds no name. It does not read a link to an outside host, so the font links of `index.html` pass, and `index.html` is skipped by that line in any case.

`tools/vfy.py` (36 lines, read in full) states its whole purpose on line 1: `"""Verify: each row of the symptom index is word for word in its manual; the two forms agree; the two kernel forms agree."""` It compares texts with each other and holds no list of names. `tools/vfy2.py` compares the two forms of the kernel and of the symptom index. `tools/sec.py` prints the text around a pattern that the caller gives. `tools/mkidx.py` was searched only: its two uses of the word are the mark it writes, line 82, `<span>VENDOR-NEUTRAL</span>`, and line 87, `'DOC ARA-000-S · ISSUE %s · %s · VENDOR-NEUTRAL'`. It writes the mark; it does not test it. `.github/workflows/library-check.yml` runs only `python3 tools/chk.py library`.

Test and review conditions that the pages describe:

- `HANDOFF.md`, "How a change is made", step 3: "**Independent review.** A session that did not write it checks consistency, evidence, the rest of the library, terms, front pages and intent." No named product in the list.
- `HANDOFF.md`, "Eight review faults": none of the eight is a named product. The nearest is "a new name that collides with a glossary term or an avoid-word".
- `HANDOFF.md`, "Test record": held-out cases with seeded faults, and a rubric of 16 questions. The cases and the rubric are not in the repository, so what they seed or ask could not be read.
- `read.html` Section 7, rule 10: "Before you publish, search the manuals for each word on the \"avoid\" lines. A result is a fault, or a use that is not a term. Decide which." This is the only written search over the manuals' words. The "avoid" lines hold host words ("skill", "plugin", "hook", "product") and no product name. `HANDOFF.md` says of it, under "Smaller": "no full program pass over every glossary avoid-word".
- The kernel, Section 1, and `read.html` Section 1: the held-out test compares the findings of two readers. It does not test the text for names.

At the sources level, one transcript records a search once: `s6/transcript.md` line 81, "search the copies for employer and product names", of the copies of a research report. Nothing read shows such a search as a standing step.

So his "we're only detecting it now" agrees with what the scripts and pages show: nothing that is written down would have detected a name.

## 9. Part 6: the coordinator's statement, confirmed or corrected

The statement: "this map, `README.md`, `HANDOFF.md` and `CLAUDE.md` name specific tools and products (the planning skills, the tracker, the host), while the manuals' bodies are meant to be vendor-neutral."

| Part of the statement | Verdict | Rows |
|---|---|---|
| The map names the planning skills, the tracker and the host | **Confirmed.** | Section 3.4: the Skills line, the Tracker line, "GitHub proxy", the footer "Claude Code". 22 instances in the four sections the ticket names. |
| `HANDOFF.md` names them | **Confirmed.** | Section 3.3: 17 rows. Tracker and host of the repository: lines 78 to 96. Planning skill: line 94, "label `wayfinder:map`". The session host: line 9, the `claude.ai` address, and line 89, `CLAUDE.md`. |
| `README.md` names them | **Corrected.** | Section 3.3: 0. It names no planning skill, no tracker and no host. It calls the handbook "Tool-neutral". |
| `CLAUDE.md` names them | **Corrected in part.** | Section 3.3: 1, `python3`. Its text names no planning skill, tracker or host. Its file name is one host's. |
| The manuals' bodies are meant to be vendor-neutral | **Confirmed as what they say of themselves**, and no named instance was found in them. | Section 6.1; Section 3.1, twelve rows of 0. With the limits of Section 3.1 (a) to (c). |

## 10. What no manual answers

Each is a question. None is answered here.

1. Is "It does not name products" a rule? If so, which layer holds it and what is its enforcer (ARA-001 Sections 2 and 8)?
2. Does it cover a tool, a vendor, a host, a protocol and a file name of one vendor, or a product only?
3. Which texts does it bind beyond the twelve manuals: the kernel, the other front pages, `index.html`, `README.md`, `HANDOFF.md`, `CLAUDE.md`, a planning text such as the map?
4. Is a product that is pointed at and not named ("one party that sells a model", "one open format for such procedures") inside the rule or outside it?
5. Is a word for a kind of tool ("version control", "repository", "branch", "pipeline") a solution in the owner's sense?
6. Can a worked example, a register row or a procedure name a product if it is marked as an example?
7. Where in this library, if anywhere, does text that names a product belong, other than the sources level? The manuals give places in a reader's system (host facts, a card, a procedure). Does any of them exist for the library itself?
8. Can a procedure (the glossary's word nearest to "recipe") name a product, and is a set of procedures kept apart from the manuals a part of the library or outside it?
9. Does a plan, in the glossary's sense, hold the name of a chosen solution, or only a pointer to its card and look record?
10. What is the one word for "a named product, tool or vendor", given that "solution" means something else and "product" is on an "avoid" line?
11. Is "pattern" to become a term, and how does it stand to "principle", which is on an "avoid" line and is the kernel's label?
12. What can a check look for, when the names to find are not known before? (A fixed list finds only the names on it; a whole-vocabulary reading, as done here, needs a reader.)
13. Does a page of the library that loads from an outside host (`index.html` and its fonts) fall under the rule, and under ARA-011?
14. Do the sources pages, transcripts and reports stay as they are, given `read.html` Section 7, rule 8 ("Do not change a transcript or a research report")?

## 11. Limits

- The manuals were not read whole as prose. The vocabulary method finds every word but not a product that is described in plain words; the phrase pattern of 3.1 (a) is a floor.
- A name is found only if it is on the list or this worker knew the word to be a name on sight.
- `unified.html`, `log.html`, both symptom-index forms, `glossary.html`, `kernel.html` and most of `GLOSSARY.md` were read as vocabulary, not as prose.
- The classes are one session's. No second party checked a row.
- Counts in Section 5 were made by script on raw files and were not checked by hand.
- The map is edited by other sessions; its rows are true of the body at the stated time only.
- The held-out cases, their answer keys and the rubric are not in the repository and were not read.
- Nothing was run on a real system; no check script was run.
