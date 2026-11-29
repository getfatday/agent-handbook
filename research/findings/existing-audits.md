# Existing audits this audit could be built from

Research for the ticket "What existing audits of repositories or agent setups could this audit be built from?" (issue 23, map issue 20). Written 2026-11-28 by one worker session.

**Status of this file.** Reading only. No tool named here was installed or run by this session, so nothing below says a tool works; it says what the tool's own repository states. This file is on a throwaway branch and is not part of the library.

## How sources were read

Three reading modes are used below, and every claim carries one:

- **[clone]** the tool's own repository, shallow-cloned on 2026-11-28 and opened directly with shell tools. The commit is given once per tool. "in full" means the whole file was displayed; "in part" means a line range or a keyword search, and the claim is limited to what that showed.
- **[npm]** registry metadata returned by `npm view`.
- **[local]** a file of this repository at `origin/main` commit `58f0a03`.

No claim in this file rests on a model-written extract of a web page. Two pages were requested that way and both were refused by the session's permission layer before any content came back (see "Not read").

## 1. The "correct" skill pattern

### Where it is published

- `pstack/skills/correct/SKILL.md` in `github.com/cursor/plugins`, commit `b7b93c36be9bcc36a74db438e0fd385d660bc559` (2026-11-26). Read in full [clone].
- The same file in the mirror `github.com/backnotprop/pstack`, commit `942df8d2113ac7fb8197b0a648956b9e4165943a` (2026-11-28). `diff` of the two files reported no difference [clone]. The mirror's README calls itself a "Mirror of cursor/plugins/pstack" (first 30 lines read) [clone].
- Licence: `pstack/LICENSE` begins "MIT License / Copyright (c) 2026 Lauren Tan" (first 5 lines read) [clone]. The `cursor/plugins` README table lists the plugin's author as Lauren Tan [clone, in part].

### The text

The skill's front matter description, quoted whole:

> "Find the mistakes agents keep repeating in this repo and make each one impossible. Try architecture first, then types, then a lint whose error names the fix, then a test, and write docs last. Prove each check fails on a real past mistake. Repeat this each time the operator corrects you. Use for /correct."

The four levels, quoted whole from the section "Fix each class at the highest level that works":

> 1. **Eliminate it with architecture.** Give each piece of state one owner and each task one supported way. Hide internals so the wrong import fails. Replace hand-synced lists with one source of truth. Delete old ways and dead code an agent would copy.
> 2. **Enforce it with types so the bad state can't be written.** If bad code still compiles, add a lint or CI check whose error names the file, type, or function to use instead. If the pattern is already common, fail only when a change adds more.
> 3. **Test the behavior.** Fix or delete any test that still passes when the behavior it checks breaks, or that fails when only the internals change.
> 4. **Write docs or agent rules last, only for judgment calls.** Nothing fails when an agent skips them.

Other parts of the same file that bear on an audit:

- What it reads: "read recent commits, reverts, review comments, agent instruction files, and comments that explain workarounds. Group the mistakes into classes. A class counts once it has happened twice."
- Proof: "Prove each new check fails on a real past mistake. Run the same command locally and in CI."
- Exceptions: "Exceptions go on the offending line with a reason, an expiry date, and a human's approval."
- The rule table: "keep a table in the agent instruction file that pairs each rule with what enforces it. ... If the rule was already there and nothing enforces it, that's a repeat, so fix it at the highest level in the same change. Drop a rule once its mistake can't happen."
- Output: "**Reply:** each class with its evidence, the level you picked, and why a higher level didn't work."

The plugin's guide, `pstack/docs/guide/09-make-it-yours.md` lines 33 to 50 (read in part) [clone], restates the four levels and adds: "Human review isn't on the list." and "`/correct` changes the repo so a mistake class can't come back."

### Three things `HANDOFF.md` gets loosely

1. **The wording is not the skill's.** `HANDOFF.md` [local] says "design, then static checks, then verification, then prose". The skill's own words are architecture, types (with a lint or CI check), a test of behaviour, docs or agent rules. The words "static checks", "verification" and "prose" match the tier names that `library/sessions/s12/sources.html` [local, searched by keyword] records for a slide in a talk by the same author, which that page says was read through model-written extracts and whose slide was never seen. A search of `pstack/` for "pyramid" and "triangle" returned nothing [clone]. So the HANDOFF line blends two sources of different standing: the skill (opened directly) and the talk (never opened directly by anyone on this project, per the library's own record).
2. **It is not an audit.** It is a procedure that changes the repository it reads: it fixes "the most frequent classes now, one commit each". The map rules a writing audit out of scope.
3. **It does not hold a rule set.** Its input is the repository's own history of corrections; it carries no outside rules to compare a repository against.

What it does give an audit is an ordering of where a rule should be held and one readable artifact: the rule table "that pairs each rule with what enforces it". An audit can read that table, where a repository keeps one, without changing anything. This session did not check how many repositories keep such a table.

## 2. Candidates

For each: what it reads, how a rule becomes a check, the shape of one finding, how false positives are handled, licence. "Rule set" below means the tool's own; none of them carries the handbook's rules.

### 2.1 Linters for agent instruction files and agent setups

**agnix** (`github.com/agent-sh/agnix`, commit `babffbf6840c21be8f895b3afbb1e8c9b591e534`, 2026-11-26) [clone]

- Reads: agent configuration files in a directory. The README (read in full) names `CLAUDE.md`, `SKILL.md`, hooks, MCP configs, `AGENTS.md`, `.cursor/rules`, `.codex/config.toml` and others, for fourteen tool families.
- Rule to check: each rule is a row in `knowledge-base/rules.json` (parsed; 763 rows) with `id`, `name`, `severity`, `category`, an `evidence` object (`source_type`, `source_urls`, `verified_on`, `normative_level`, `tests`), a `fix` object and a `good_example` and `bad_example`. Counted by this session from the file: `source_type` is vendor_docs 618, vendor_code 80, spec 51, community 14; `normative_level` is MUST 374, SHOULD 301, BEST_PRACTICE 88. The file's own description says "CI parity tests enforce sync" between it and `VALIDATION-RULES.md`. The README says the crate `agnix-rules` is "rule metadata generated from `knowledge-base/rules.json`"; the checking logic is Rust in `agnix-core`. The Rust was not read.
- One finding (`docs/CONFIGURATION.md`, read in part): `level`, `rule`, `file`, `line`, `column`, `message`, `suggestion`, and optionally `category`, `rule_severity`, `applies_to_tool`. Output as text, JSON, SARIF 2.1.0 or GitHub annotations.
- False positives: `disabled_rules` in `.agnix.toml`, per-path `[[overrides]]`, inline comments `agnix-disable-next-line RULE-ID` and `agnix-disable RULE-ID`, and a switch `--ignore-inline-suppressions` "to report all diagnostics in CI" (`docs/CONFIGURATION.md`, in part). Measurement: `knowledge-base/EVALUATION.md` (first 60 lines) describes `agnix eval` over a manifest of labelled files, giving per-rule true positives, false positives, false negatives, precision, recall and F1. `docs/REAL-WORLD-TESTING.md` (first 40 lines) describes a run against a manifest it says holds 1,236 repositories. Retired rules are kept in `knowledge-base/removed-rules.json` with `removed_in`, `reason` and `replaced_by`. This session did not open any evaluation result.
- Changes the repository: only with `--fix`, `--fix-safe` or `--fix-unsafe`; the plain run validates (README).
- Own rules from outside: a keyword search of `docs/CONFIGURATION.md`, `SPEC.md` and `CONTRIBUTING.md` for a custom-rule mechanism found only config sharing (`extend`). Not found is not the same as absent.
- Licence: "MIT OR Apache-2.0" (README; `LICENSE-MIT` first lines read, `LICENSE-APACHE` present).

**skillsaw** (`github.com/stbenjam/skillsaw`, commit `d07410ec956b5f1a074943fa7dc44d133b458f1b`, 2026-11-27) [clone]

- Reads: skills, plugins, instruction files, hooks and MCP configuration, parsed into a typed "lint tree" (README read in part: lines 39 to 150; `docs/custom-rules.md` first 120 lines).
- Rule to check: a Python class extending `Rule`, with `rule_id`, `description`, `default_severity()` and `check(context)` returning violations; an optional `fix()`. A project adds its own with `custom-rules:` in `.skillsaw.yaml`, or installs a packaged "rule plugin" (`docs/custom-rules.md`). The docs say "the rule-writing API is identical" for both.
- One finding (`src/skillsaw/rule.py`, class `RuleViolation`, first 22 lines of the class): `rule_id`, `severity`, `message`, `file_path`, `line`, `block`, `source`, `value`, `metric`, `fixable`. Output as "text, JSON, SARIF, HTML, and Code Climate" (README).
- False positives: per-rule configuration and exclusions; inline `<!-- skillsaw-disable RULE -->` and `skillsaw-disable-next-line` (`docs/configuration.md`, by keyword); and a baseline file `.skillsaw-baseline.json` that makes the linter report only new findings, matched by "a fingerprint built from the rule ID, file path, and the content of the source line (not the line number)" (`docs/baseline.md`, first 60 lines). The same page warns that configuring a rule "is usually better than baselining".
- Changes the repository: `skillsaw fix` and `skillsaw baseline` write; `skillsaw` alone lints (README).
- Licence: Apache-2.0 (`LICENSE` first 3 lines read).

**AgentLint** (`github.com/0xmariowu/AgentLint`, commit `7a22cf6d1ccfc225b08e9422887e731db2dc219a`, 2026-05-28) [clone, README headings and about 60 lines]

- Reads `AGENTS.md`, `CLAUDE.md`, CI config, hooks, `.gitignore`; the README says "51 deterministic checks on 6 core dimensions, plus 7 opt-in extended checks" that use AI sub-agents and local session logs. It gives a weighted score out of 100 and marks dimensions that did not run as `n/a`, "never as `0/10`". The README mentions JSONL and SARIF output. Check definitions, finding shape and suppression were not read. Licence: MIT (`LICENSE` first lines).

**skills-ref** (`github.com/agentskills/agentskills`, directory `skills-ref`, commit `83021e2be457a9b6679148719c1f6074f0ad975e`, 2026-11-04) [clone, README first 50 lines]

- The reference library for the Agent Skills format. Its README says: "This library is intended for demonstration purposes only. It is not meant to be used in production." Licence file begins "Apache License" (first lines). Its validator was not read further.

### 2.2 Agent-setup and repository-readiness reviews

**Agent Compatibility** (plugin: `agent-compatibility/` in `github.com/cursor/plugins`, same commit as pstack; CLI: `github.com/ericzakariasson/agent-compatibility`, commit `44451f5a44451127a0f0c0c66736e664093402ac`, 2026-03-20) [clone]

- Reads: the CLI "scans a local repository with deterministic file signals" (CLI README, read in full). The plugin adds three model-run reviews that follow the documented setup, try to start the repository and try to verify a small change (plugin README and `skills/check-agent-compatibility/SKILL.md` in full; two of four agent files in full). The agent files are marked `readonly: true`.
- Rule to check: a `CheckDefinition` object in `src/config/defaultRubric.ts` with `id`, `pillar`, `name`, `weight`, `remediation` (`src/core/types.ts`, in part). The functions that decide each check were not read.
- One finding: `CheckResult` = the definition plus `status` ("pass", "partial", "fail", "not_applicable"), `awardedWeight`, `evidence` (a list of strings) and `confidence` (`src/core/types.ts`). The plugin then reduces everything to one number: "Show only one score ... Do not show how it was computed ... unless the user explicitly asks" (skill file). Formula: `round((deterministic * 0.7) + (workflow * 0.3))`.
- False positives: `not_applicable` checks "are removed from the denominator"; `ignoredPaths` and per-check `weights` in a config file; the README says "The scanner is heuristic ... it is not a full quality verdict". The model-run reviews are told to pick "a specific score such as `81`, `85`, or `92`" from anchor values; no calibration for those numbers was found in the files read.
- Licence: plugin MIT (`LICENSE` first lines, "Copyright (c) 2026 Cursor"). CLI: `"license": "ISC"` in `package.json` and in npm metadata for version 0.1.7 [npm]; no licence file is in the CLI repository's root listing.

**AgentReady** (`github.com/ambient-code/agentready`, commit `3c1e7cb314e5855d768187020527eddf3112fa45`, 2026-11-18) [clone, README lines 1 to 215; `src/agentready/models/finding.py` first 80 lines]

- Reads: a git repository, scored on attributes in 13 categories; the README's example mounts the repository read-only into a container (`-v ...:/repo:ro`).
- Rule to check: an "assessor" (Python, under `src/agentready/assessors/`; not read) per attribute, weighted by four tiers.
- One finding (`Finding` dataclass docstring): `attribute`, `status` ("pass, fail, skipped, error, not_applicable"), `score`, `measured_value`, `threshold`, `evidence`, `remediation` (summary, steps, tools, commands, examples, citations), `error_message`.
- False positives: `excluded_attributes` and `weights` in `.agentready-config.yaml` (README). Nothing per finding was seen.
- The package also has `fixers` and its PyPI summary (seen in a search result title only) says "Assess and bootstrap"; the `assess` command is the reading part.
- Licence: MIT (`LICENSE` first lines, "Copyright (c) 2025 Jeremy Eder / Red Hat, Inc.").

### 2.3 Supply-chain and repository scorecards

**OpenSSF Scorecard** (`github.com/ossf/scorecard`, commit `4c48271472229429091d1e65621856a377c13982`, 2026-11-27) [clone]

- Reads: a repository through a client; the probe definition read lists clients `github`, `gitlab`, `localdir` (`probes/hasLicenseFile/def.yml`, in full).
- Rule to check: a "probe", which `probes/README.md` (first 60 lines) defines as "an individual heuristic" whose name "should be phrased in a way that can be answered by 'true' or 'false'". A probe is three files: `def.yml` (id, lifecycle, short, motivation, implementation, outcome, remediation with effort and text, ecosystem), `impl.go`, `impl_test.go`. Checks are built from probes.
- One finding (`finding/finding.go`, first 140 lines): `probe`, `outcome`, `message`, optional `location` (path, type, lineStart, lineEnd, snippet), optional `remediation`, optional `values`. Outcomes: `True`, `False`, `NotAvailable`, `Error`, `NotSupported`, `NotApplicable`.
- False positives: the README's non-goals say "The checks themselves are heuristics; there are false positives and false negatives." (lines 95 to 106). A maintainer can add a `scorecard.yml` with annotations, each a check name plus one of five fixed reasons: `test-data`, `remediated`, `not-applicable`, `not-supported`, `not-detected` (`config/README.md`, first 80 lines). That page says annotations "add context to display alongside Scorecard check results"; whether they change a score was not checked.
- Licence: Apache-2.0 (`LICENSE` first lines).

**Repolinter** (`github.com/todogroup/repolinter`, commit `1fcbb2d66fbcfa7cb601a6bf8a553dabcef4f8c7`, 2026-02-06) [clone, README lines 1 to 180 and by keyword; `rulesets/default.json` first 60 lines]

- The README opens: "The Repolinter project has been archived."
- Reads: a local directory or a cloned repository.
- Rule to check: a JSON or YAML ruleset; each rule has a `level` (error, warning, off), a `rule` with a `type` drawn from a fixed list (file-existence, file-contents, file-not-contents, directory-existence, git-grep-commits, json-schema-passes and others, per the `rules/` listing) and `options`, an optional `where` condition on "axioms" (detected language, licence, packager), optional `policyInfo` and `policyUrl`, and an optional `fix`. Rulesets can `extend` another by URL.
- One finding: per rule, a status line such as "✔ license-file-exists: Found file (LICENSE)"; formats default, JSON, Markdown. The JSON shape was not read beyond its first characters.
- False positives: `level: off`, `where` conditions, `--allowPaths`.
- Changes the repository: "By default Repolinter will automatically execute fixes as specified by the ruleset"; `--dryRun` disables that.
- Licence: Apache-2.0 (`LICENSE` first lines).

**zizmor** (`github.com/zizmorcore/zizmor`, commit `ba9d040f6d5491fbf34e61bb6360633506645d6b`, 2026-11-28) [clone, `docs/usage.md` in part]

- Reads: GitHub Actions workflows, action definitions, Dependabot configs, local or remote.
- Rule to check: an "audit" written in Rust, one file each under `crates/zizmor/src/audit/` (listing read; code not read).
- One finding (JSON v1 example in `docs/usage.md`): `ident`, `desc`, `url`, `determinations` {`confidence`, `severity`, `persona`}, `locations` (each with a symbolic route into the file, an annotation and a span), `ignored`, `fixes`. Also plain, SARIF and GitHub annotation output.
- False positives: three handles. "Personas" (regular, pedantic, auditor) set how much is reported; the docs say the auditor persona's results "are always subject to false positives". `--min-severity` and `--min-confidence` filter. Ignoring is by inline comment `# zizmor: ignore[rule]` with an optional trailing explanation, or by `zizmor.yml` entries of the form `file.yml:line:col`. An ignored finding stays in JSON with `"ignored"` set. The docs say results that are false positives "should be reported".
- Licence: MIT (`LICENSE` first lines).

### 2.4 Compliance and policy engines, and a result format

**Conftest** (`github.com/open-policy-agent/conftest`, commit `117b7ab9b75c2827409812970d08c39350dac08e`, 2026-11-27) [clone, README first 70 lines; `docs/exceptions.md` first 40 lines; `docs/options.md` and `docs/index.md` in part]

- Reads: structured configuration files. The list in `docs/index.md` (lines 84 to 112) is CODEOWNERS, CUE, CycloneDX, Dockerfile, EDN, .env, HCL, HOCON, ignore files, INI, Jenkins Pipeline, JSON, Jsonnet, nginx, properties, SPDX, TextProto, TOML, VCL, XML, YAML. Markdown is not in that list.
- Rule to check: a Rego rule named `deny`, `violation` or `warn` in a policy file kept apart from the tool; policies can be shared (`docs/sharing.md` exists; not read).
- One finding: per input file, counts and lists of `failures` and `warnings`, each with `msg` and optional `metadata` (JSON example in `docs/options.md`).
- False positives: an `exception` rule, also in Rego, exempts matching inputs from named rules; "Exceptions are reported as a separate tally in Conftest's output, so you can detect when exceptions are being made."
- Licence: Apache-2.0. The `LICENSE` file (first 12 lines read) says "Licensed under the Apache License, Version 2.0", "Copyright (C) 2019 Gareth Rushgrove".

**Chef InSpec** (`github.com/inspec/inspec`, commit `7b50aee73608696004ffab641d232e6d3ba0f026`) [clone, sparse; `docs-chef-io/content/inspec/waivers.md` first 75 lines; `profiles/controls.md` in part; `Chef-EULA` first 25 lines]

- Reads: a system, through "resources" (for example `sshd_config`); it was built for machines, not repositories. Whether its file resources would serve for reading a repository was not examined.
- Rule to check: a `control` block with an id, `impact` (a number or a word), `title`, `desc`, `tag`, `ref` to the outside standard, and one or more `describe` tests. Controls are grouped into "profiles" kept apart from the tool.
- One finding: per control, pass, fail or skip. Reporter output was not read.
- False positives: a waiver file. Per control: `control_id` (required), `justification` (required), `expiration_date` (optional), `run` (optional; if true "the control will run and be reported, but failures in the control won't make the overall run fail"). One example justification in the docs: "This might be a bug in the test."
- Licence: the `Chef-EULA` file says packaged distributions from RubyGems "are made available pursuant to the Progress Chef EULA", while "Source code obtained from the Chef GitHub repository is made available under Apache-2.0".

**SARIF 2.1.0** (`github.com/oasis-tcs/sarif-spec`, commit `1742a253eb654bf8a4ed7c60eaef7412b2c23553`; `sarif-2.1/schema/sarif-schema-2.1.0.json` parsed) [clone]

- Not an audit; a format for a finding. A `result` requires only `message`; it may carry `ruleId`, `kind` (notApplicable, pass, fail, review, open, informational), `level` (none, note, warning, error), `locations`, `fingerprints`, `partialFingerprints`, `baselineState` (new, unchanged, updated, absent), `suppressions`, `fixes`, `properties`. A `suppression` requires `kind` (inSource, external) and may carry `status` (accepted, underReview, rejected) and `justification`.
- agnix, skillsaw and zizmor each say they emit SARIF (their docs, as cited above); AgentLint's README mentions it.
- Licence: `LICENSE.md` says the content is "governed by the OASIS policies, including the Intellectual Property Rights (IPR) Policy" (first 12 lines). Which IPR mode applies was not read.

### 2.5 Security scanners for agent components (inform only)

**Snyk Agent Scan** (`github.com/snyk/agent-scan`, commit `647bc879e0533318d5d527fdb8aceee743abccac`) [clone, README first 60 lines]. It scans installed agents, MCP servers and skills for prompt injection and malware. Two statements in its README matter here. Its output "is experimental and may change without notice between releases. We do not recommend building production workflows that depend on specific CLI output fields". And: "Scanning MCP configurations can execute commands or make outbound network requests." Licence file begins "Apache License".

**Cisco Skill Scanner** (`github.com/cisco-ai-defense/skill-scanner`, commit `c558c421157c546ec417cf23778ce81a3a8f35fd`) [clone, README first 40 lines and headings]. Pattern rules (YAML and YARA-X), dataflow analysis, an optional model as judge. Its README says: "No findings ≠ no risk." and names presets "with recall, false-positive rate and F1 published for each"; those figures were not opened. Licence file begins "Apache License".

**Claude Code Security Review** (`github.com/anthropics/claude-code-security-review`, commit `0c6a49f1fa56a1d472575da86a94dbc1edb78eda`, 2026-02-11) [clone, README by keyword; `claudecode/prompts.py` by keyword]. A model-run review of a pull request's diff. One finding in its prompt's example: `file`, `line`, `severity`, `exploit_scenario`, `recommendation`, `confidence` (a number). False positives are handled by a second filtering step (`findings_filter.py`, not read) with a fixed list of excluded classes and an option for project-specific filtering instructions. Licence: MIT (first lines).

## 3. Built from as it is, or inform only

"Built from as it is" is taken to mean: the audit could run the thing, or adopt its format unchanged, with the handbook's rules supplied from outside it, and without the thing writing to the repository it reads. This is this session's judgment (a synthesis from the readings above), not a tested result. Nothing was run.

### Could be built from as they are

| Candidate | As what | Why | What stands in the way |
|---|---|---|---|
| skillsaw | The engine that reads agent files and runs the handbook's rules as custom rules or a rule plugin | It is the only candidate read here that both parses agent setups and documents a way to add rules from outside; its plain run does not write; baseline and inline suppression exist; SARIF out; Apache-2.0 | Its rules look at files line by line. Most kernel ASK lines ask whether a record of a run or a mechanism exists; whether a `Rule` can express that was not tested. Its own built-in rules would run too unless turned off |
| SARIF 2.1.0 | The shape of one finding and of a suppression | A standard with a schema; already has `kind` values beyond pass and fail (`notApplicable`, `review`, `open`) and a suppression with `status` and `justification`; three of the linters above already emit it | Its IPR terms were not read. It has no field for "the owner rejected this finding as a wrong rule", which the README's measure of success needs; that would go in `properties` |
| Conftest | The engine for rules about structured files only (settings, hook and MCP configuration in JSON, YAML, TOML) | Policies live outside the tool; exceptions are counted in the output; it writes nothing in the commands read | It does not read Markdown, where most agent instructions are. Rego is one more language |
| agnix | A sub-check run unchanged: "are this repository's agent files valid for the tools that load them" | 763 rules each with a source URL and a date; a precision and recall harness; plain run does not write; MIT or Apache-2.0 | No way to add outside rules was found. Its rules are about tool formats, not about the handbook's rules, so it answers a narrower question than the audit asks |
| Agent Compatibility CLI | A sub-check run unchanged, for the deterministic file signals only | Reads a local repository, has `not_applicable`, evidence strings, JSON out | One score is its product, and the README says it is not a verdict. No licence file in its repository; ISC by package metadata only. Last commit March 2026 |

### Only inform

| Candidate | What to take | Why not build from it |
|---|---|---|
| pstack `correct` | The order in which a rule should be held; "prove each check fails on a real past mistake"; the rule table as something an audit can read; exceptions with reason, expiry and approver | It changes the repository and carries no rule set (Section 1) |
| OpenSSF Scorecard | The probe: one true-or-false question per rule, with a definition file separate from code; six outcomes including `NotAvailable` and `NotApplicable`; a closed list of five reasons a maintainer can give against a finding | Probes are Go compiled into the tool and are about supply-chain practice |
| Repolinter | A ruleset as data with a small fixed set of check types; conditions that switch a rule on by what the repository is | Archived; applies fixes by default |
| zizmor | Confidence and severity as separate fields; personas as a named noise setting; an ignored finding stays in the output | Audits are Rust inside the tool and are about CI workflows. (It could be run unchanged on a repository's workflows, but that is a different rule set from the handbook's) |
| Chef InSpec | The control: id, impact, a reference to the outside rule, tests; the waiver with required justification and optional expiry | Built for machines; packaged distributions are under a commercial EULA |
| AgentReady | A finding with `measured_value`, `threshold`, `evidence` and cited remediation | Rules are Python assessors inside the tool; scoring by tier is its product |
| AgentLint | Marking what did not run as `n/a` and never as zero | Read too thinly here to judge more |
| skills-ref | Nothing beyond the format it validates | Its own README says not for production |
| Snyk Agent Scan, Cisco Skill Scanner, Claude Code Security Review | Warnings for the auditing session itself: a scanner that starts what it scans can run untrusted commands; "no findings" is not "no risk"; a model-run review needs a second filtering step | Their rule sets are threats, not the handbook's rules; one says its output must not be depended on |

### What no candidate has

Looked for across everything read, and not found in any of it:

- A rule set about where a rule is held, who checks whose work, records, standing or grants. Every candidate's rules are about file formats, repository hygiene, supply chain or threats.
- A finding that records the owner's verdict on the rule itself (accepted, or rejected because the rule is wrong), as distinct from suppressing the finding. Scorecard's five annotation reasons and SARIF's suppression `status` come nearest.
- A check that a named enforcer was "seen to fail". pstack states it as a step for a person or agent to do; no tool read here verifies it.

## 4. Not read, not found, not done

- **Refused before any content returned:** `https://docs.factory.ai/web/agent-readiness/overview` (redirects to `docs.factory.com/agent-readiness/overview`), Factory's Agent Readiness; and `https://code.claude.com/docs/en/plugins-reference`, for `claude plugin validate`. Nothing is claimed about either. skillsaw has a page comparing itself to `claude plugin validate` (`docs/claude-validate.md`); it was not read, and would be a secondary account.
- **The talk behind the pyramid** ("All Code Is Slop (Except Mine)", per `library/sessions/s12/transcript.md` [local]) was not sought again.
- **Named in the ticket's classes but not opened:** CIS Benchmarks, OpenSCAP and XCCDF, OpenSSF Allstar, Semgrep, Checkov, MegaLinter, Vale, markdownlint, pre-commit.
- **Seen only as web-search result titles, not opened:** `89jobrien/agentlint`, `agentlint/agentlint`, `instruction-lint` (PyPI), `EShener/agent-ready`, `agent-readiness` and `agent-readiness-scorecard` (PyPI), `ariscan`, `borkweb/skills` agents-md-lint. The two searches were for linters of agent instruction files and for "agent readiness" audits; candidates outside those two phrasings will have been missed.
- **Not reachable:** the owner's own review skill (listed in this session as a "Karpathy agent review" that audits an agent system or repository). Its repository is not enabled for this session, so it was not read. It is an existing agent-setup review and belongs in this comparison.
- **Other `cursor/plugins` entries** that review something (`thermos`, `create-plugin`, `cursor-team-kit`) were not opened.
- **Not done:** no tool was installed or run, on this repository or any other. No tool's source code for its checks was read, except type and data definitions as cited. No licence file was read past its first lines, and no licence was checked for fit with this repository, which has no licence yet (`HANDOFF.md` open item). Activity, maintenance and adoption of each project were not assessed beyond the date of the last commit. "Tested" in the ticket's sense rests only on what each repository says about its own tests.
