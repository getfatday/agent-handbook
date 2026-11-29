# How existing open rule sets and tools get results back from real use, private by default

Research findings for the map ticket "How do existing open rule sets and tools get results back from real use, private by default?" (issue 24 of `getfatday/agent-handbook`). Written 2026-11-28 by one worker session. This file is on a throwaway branch and is not meant to be merged.

**Status of this file.** It is a reading of other projects' documents. Nothing here was run, except one counting query against this repository's own tracker (Section 3.1). No mechanism below has been tried for the handbook. Where a sentence is this session's own inference and not something a source says, it is marked SYNTHESIS.

## 1. Answer in brief

Eleven mechanisms were read. They fall into four families, by who moves the record and when.

1. **The person carries the record by hand** (issue form, discussion form, private vulnerability report, a tool-printed block pasted into a form). Nothing leaves the machine until the person pastes and submits. The consent step is the act of submitting. A maintainer can count records by label or field, but cannot count how many people ran the tool and sent nothing.
2. **The tool keeps a local record and uploads only after an explicit switch** (Go telemetry; Scorecard `publish_results`). Private by default in the strict sense. Go's own documents report the cost: about 100 people opted in after launch, the sample was skewed, and it took prompting inside an editor to reach about 1,800 weekly participants.
3. **The tool sends unless told not to, or sends when a condition is met** (Homebrew analytics; Semgrep metrics when registry rules are used). These get volume and per-rule counts, but they are not private by default. Semgrep is the closest existing case of a rule set counting findings per rule from real use.
4. **Organisations hand over batches on request** (OWASP Top 10 data call; MITRE ATT&CK Sightings; SWE-bench entries by pull request; wpt.fyi registered uploaders). The record is an aggregate or a curated entry. The sources themselves state the limits: optional fields mostly empty, data limited to what tools can test, contributors few.

Two things sit beside the families, not in them: **SARIF** is a file format for a result, not a way of returning it, and **signed attestations** (in-toto, Sigstore, GitHub artifact attestations) prove where a record came from, not that what it says is true.

SYNTHESIS: no mechanism read gives both "nothing leaves unless the person chooses" and "the maintainer can compute a return rate". Every strictly private design read here loses the denominator (how many ran the tool) by construction. The sources that do have a denominator get it by collecting something by default.

## 2. Sources and how each was read

"Opened directly" means this session fetched the raw file from the project's own repository and read the text itself. "Part" means only the named sections or the lines matched by a search were read. No source in this file was read through a model-written extract: all seven attempts to fetch rendered web pages that way were refused by this session's permission system (listed in Section 6).

| Id | Source (primary) | Commit or date | How read |
|---|---|---|---|
| S1 | GitHub Docs, `content/communities/.../syntax-for-issue-forms.md`, repo `github/docs` | `6dd875c2` | Opened directly, full file |
| S2 | GitHub Docs, `.../syntax-for-githubs-form-schema.md` | `main`, fetched 2026-11-28 | Opened directly, part: headings and the lines on `type`, `required`, `render`, `checkboxes` |
| S3 | GitHub Docs, `data/reusables/community/issue-forms-sample.md` | `6dd875c2` | Opened directly, part: second half of the sample form |
| S4 | Next.js bug report form, `.github/ISSUE_TEMPLATE/1.bug_report.yml`, repo `vercel/next.js` | `fd0e5c28` (canary) | Opened directly, full file |
| S5 | GitHub Docs, `content/discussions/.../about-discussions.md` and `.../syntax-for-discussion-category-forms.md` | `main`, fetched 2026-11-28 | Opened directly, part: first 40 and first 60 lines |
| S6 | GitHub Docs, `content/code-security/how-tos/report-and-fix-vulnerabilities/report-privately.md` and its two reusables | `6dd875c2` | Opened directly, first 60 lines of the page, both reusables in full |
| S7 | SARIF 2.1.0 JSON schema, `sarif-2.1/schema/sarif-schema-2.1.0.json`, repo `oasis-tcs/sarif-spec` | `1742a253` | Opened directly, part: the property descriptions and enumerations of 17 named properties, extracted by a script. The specification prose was not read |
| S8 | GitHub Docs, `content/code-security/reference/code-scanning/sarif-files/sarif-support.md` and reusable `sarif-limits.md` | `6dd875c2` | Opened directly, part: lines matched by a search for fingerprints, limits and required properties; limits table in full |
| S9 | Go telemetry documentation, `_content/doc/telemetry.md`, repo `golang/website` | `f9824da7` | Opened directly, full file |
| S10 | Go blog, "Telemetry in Go 1.23 and beyond" (2024-09-03), `_content/blog/gotelemetry.md`, repo `golang/website` | `f9824da7` | Opened directly, part: lines 66 to 160 and lines matched by a search |
| S11 | `golang/telemetry` README | `1402bdb2` | Opened directly, first 60 lines |
| S12 | Homebrew, `docs/Analytics.md`, repo `Homebrew/brew` (page says last reviewed 2026-07-18) | `f6daa524` | Opened directly, full file |
| S13 | Semgrep, `metrics.md`, repo `semgrep/semgrep` | `c4dbe9ee` (develop) | Opened directly, part: about the first 215 lines, with long table lines cut at 600 or 700 characters |
| S14 | OpenSSF Scorecard Action README, repo `ossf/scorecard-action` | `df56f2da` | Opened directly, part: breaking changes, view results, inputs, publishing results, workflow restrictions |
| S15 | OpenSSF Scorecard README, repo `ossf/scorecard` | `4c482714` | Opened directly, part: lines 136 to 182 (public data, REST API, badges) |
| S16 | SWE-bench experiments README, repo `SWE-bench/experiments` | `40f164d5` | Opened directly, full file |
| S17 | OWASP Top 10 2021 introduction, `2021/docs/en/A00_2021_Introduction.md`, repo `OWASP/Top10` | `3a31f353` | Opened directly, part: lines matched by a search for data, survey, contribution and incidence, each cut at 700 characters |
| S18 | OWASP Top 10 2017, `2017/datacall/submissions/README.md` and `2017/en/0xd0-about-data.md` | `3a31f353` | Opened directly: README in full; first 2,500 characters of the second |
| S19 | MITRE Center for Threat-Informed Defense, Sightings Ecosystem: `README.md`, `docs/data-model.rst`, `docs/lessons-learned.rst`, `docs/get-involved.rst`, `docs/data-contributors.rst` | `0451f7e7` | Opened directly: README and lessons learned in full; data model first 120 lines; the other two first 40 to 60 lines |
| S20 | in-toto Attestation Framework, `spec/README.md`, repo `in-toto/attestation` | `50bf0171` | Opened directly, first 80 lines |
| S21 | GitHub Docs, `content/actions/concepts/security/artifact-attestations.md` | `main`, fetched 2026-11-28 | Opened directly, lines 10 to 60 |
| S22 | wpt.fyi API README, `api/README.md`, repo `web-platform-tests/wpt.fyi` | `b4eb1e20` | Opened directly, part: the `/api/results/upload` section only |

All repository links are of the form `https://github.com/<repo>/blob/<commit>/<path>`. GitHub Docs files contain template tags; a few sentences are held in "reusable" files that were not all opened, and this is noted where it matters.

## 3. The mechanisms

Each entry gives: what the record holds; the consent step; how personal or proprietary detail is kept out; how records are counted; what a maintainer can and cannot count; failure modes the source itself reports.

### 3.1 Issue forms (GitHub)

- **Record.** A YAML file under `.github/ISSUE_TEMPLATE` defines typed inputs (`input`, `textarea`, `dropdown`, `checkboxes`, `markdown`, and `upload` on some versions), each of which can be marked required. On submission the answers "are converted to markdown and added to the body of an issue", and the form can set labels, assignees, a title and an issue type (S1, S2).
- **Consent step.** The person fills the form and submits. The documented sample form ends with a required checkbox ("I agree to follow this project's Code of Conduct") (S3). A required checkbox is the only consent device the schema offers; the docs do not describe it as consent to publication.
- **Keeping detail out.** Nothing in S1 to S3 filters content. A `textarea` with `render` set turns the text into a code block and, per S2, "will not expand for file attachments". What is kept out is whatever the form does not ask for and the person does not paste. On a public repository the issue is public; S1 says contributors can edit their issues afterwards. Not found in the parts read: any statement on edit history or on removing a submitted detail.
- **Counting.** The form's `labels` key attaches labels automatically (S1). Tested by this session: the REST call `GET /repos/getfatday/agent-handbook/issues?labels=wayfinder:research&state=all` returned 14, so a label is countable by one query. This was run once, against this repository only.
- **A maintainer can count:** submitted records, per label, per dropdown value if he parses the body, per period. **He cannot count:** people who ran the tool and did not submit; whether two issues come from the same setup unless the form asks; anything the form leaves as free text without parsing.
- **Failure modes in the sources.** S4 (a large project's live form) spends most of its length defending against low-quality reports: it tells people to search and upvote first, states that skipping a field "will result in the issue being closed", and states that "issue descriptions from external contributors must be written and created by a human". That is primary evidence that an open form on a public tracker draws duplicates, incomplete reports and machine-written reports. No return-rate figure was found in any source read.

### 3.2 A tool-printed block pasted into a form

- **Record.** S4 has a required `textarea` labelled "Provide environment information" that says: "Please run `next info` in the root directory of your project and paste the results", rendered as a code block. The placeholder shows what the block holds: operating system, binary versions, package versions, one config value.
- **Consent step.** Two acts by the person: running the command locally, then pasting its output. The tool sends nothing (as far as the form shows; the `next info` implementation was not read).
- **Keeping detail out.** By the tool's choice of what to print. The person sees the whole block before it leaves.
- **Counting.** As for issue forms. The block has a fixed shape, so its fields can be parsed.
- **A maintainer can count:** version and platform spread among people who reported. **He cannot count:** the same among people who did not.
- SYNTHESIS: this is the plainest existing pattern for "the audit writes a record file; the person reads it and chooses to send it". Its privacy rests on the printed block being short enough to read.

### 3.3 Discussion category forms and polls (GitHub)

- **Record.** The same form schema as issue forms, placed in `.github/DISCUSSION_TEMPLATE/`; answers become the body of a discussion; labels can be attached (S5). Discussions can also hold polls: the page lists "Gauge community opinion using polls" (S5).
- **Consent step.** Submitting. An administrator must first enable Discussions (S5).
- **Keeping detail out.** As for issue forms.
- **A maintainer can count:** discussions per category or label; poll votes. **He cannot count:** anything about who voted that the poll does not ask. The poll documentation itself was not read, so nothing is claimed about whether votes are attributable or changeable.
- **Failure modes.** None stated in the parts read.

### 3.4 Private vulnerability reporting (GitHub)

Included because it is the one tracker channel read that is private by default.

- **Record.** A form: "By default, you must provide a summary, details, proof of concept, and impact statement. Maintainers can customize the form and require other information." There is an optional box "I used AI assistance to find or write up this report" (S6).
- **Consent step.** The reporter clicks "Submit report". The maintainer must have enabled the feature, and it is offered for public repositories (S6).
- **Keeping detail out.** The report goes to the maintainers, not the public. The reporter is not anonymous to them: GitHub "automatically adds the reporter of the vulnerability as a collaborator and as a credited user on the proposed advisory" (S6).
- **Counting.** The page read does not describe a count or an export. An API reusable exists (`private-vulnerability-api.md`) and was not opened.
- **A maintainer can count:** reports received, by hand at least. **He cannot count (from what was read):** anything publicly citable until an advisory is published.
- **Failure modes in the source.** Spam is treated as expected: "To protect maintainers from spam and abuse" GitHub caps reports at 25 per reporter per 24 hours, 5 per reporter per repository, and by default 10 per repository per 24 hours from all reporters (S6).
- SYNTHESIS: the channel is built for vulnerabilities. Using it for general field records would be a use its documents do not describe.

### 3.5 SARIF as the record format

- **Record.** A SARIF log holds one or more runs; a run must name its tool; a result must carry a message. A result can carry `ruleId`, `kind` (`notApplicable`, `pass`, `fail`, `review`, `open`, `informational`), `level` (`none`, `note`, `warning`, `error`), `baselineState` (`new`, `unchanged`, `updated`, `absent`), `suppressions`, `fingerprints`, `partialFingerprints`, `locations`, and more (S7). So a per-rule outcome, including a pass, has a standard slot.
- **Consent step.** None: it is a file format. Where the file goes is the surrounding tool's business.
- **Keeping detail out.** The schema has `run.redactionTokens`, "An array of strings used to replace sensitive information in a redaction-aware property", and `run.originalUriBaseIds`, which lets file locations be written relative to a named base instead of as absolute paths (S7). The schema also has slots that would carry personal detail if filled: `invocation.account` ("The account under which the invocation occurred") and `invocation.machine` (S7). Which properties are redaction-aware is in the specification prose, which was not read.
- **Counting.** GitHub code scanning matches results across runs by `partialFingerprints` "so they only appear once", needs the same `ruleId` across analyses, and creates duplicate alerts if file paths differ between runs (S8). Upload limits: 10 MB gzip-compressed per file, 20 runs per file, 25,000 results per run with only the top 5,000 kept, 25,000 rules per run (S8).
- **A maintainer of a rule set can count:** nothing, from SARIF alone. Results uploaded to code scanning land in the scanned repository's own alerts, not with the rule author (S8 describes alerts "added to the repository"). **If SARIF files were sent back to him** he could count results per `ruleId`, per `kind` and per `level`, and de-duplicate by fingerprint within one repository. **He could not** match the same finding across different repositories, since S8 ties fingerprints to file paths.
- **Failure modes in the source.** Duplicate alerts when fingerprints are missing or paths change; files rejected over the limits (S8).
- Not found in the parts read: whether SARIF upload to code scanning is available on private repositories without a paid licence. S14 says, of the Scorecard Action, that private repositories need GitHub Advanced Security.

### 3.6 Local record, opt-in upload (Go telemetry)

The strictest private-by-default design read.

- **Record.** Named counters ("lightweight counts of named events") and stack counters, written to local files; once a week they are summed into a JSON report grouped by program name, program version, Go version, OS and architecture. Stack counters "don't include any information about user inputs, such as the names or contents of a user's source code" (S9).
- **Consent step.** Three modes. `local` is the default: data is "collected and stored on the local computer, but never uploaded". `on` must be set by the person (`go telemetry on`) or by answering "Yes" to a prompt in the editor. `off` stops local collection too (S9).
- **Keeping detail out.** Only counters listed in a public upload config may be uploaded; a counter enters that config only through a public proposal that a Go team member approves, and "new charts can't carry sensitive user information". The upload config is expressed as the charts the team wants to draw, "based on the principle that we should only collect data that we want to see". A copy of each uploaded report is kept locally, and `gotelemetry view` shows local data (S9).
- **Counting.** Uploaded reports are merged daily and published as charts and merged summaries at telemetry.go.dev; "Once enough users opt in ... the upload process will randomly skip uploading for a fraction of reports" (S9). The site itself was not read.
- **A maintainer can count:** weekly reports received; event counts per approved counter, split by version and platform. **He cannot count:** the population that did not opt in; anything about a single person over time (the blog says of the first bug found from a stack, "we had no idea who had reported the stack", S10); any counter not approved in advance.
- **Failure modes in the source.** Low return and skew, stated plainly. The design was first meant to be on by default; after "a lengthy public discussion" it "was ultimately changed to require explicit user consent for remote uploading" (S10). After launch "around 100 users enabled uploading" and "100 participants isn't enough to measure the types of things we want to measure" (S10). Self-selected opt-in "lead[s] to a skewed sample. For example, we received almost no data for `GOOS=windows` from early adopters" (S10). An editor prompt shown to 5% of VS Code Go users raised the sample to "around 1800 weekly participants" and "introduced a noticeable skew toward VS Code users" (S10). The documentation gives the target as "approximately 16,000 participants" and names the standing "campaign cost" of opt-in: people must be asked again and again, and must opt in again on each new computer (S9).
- The library is "intended for use only in tools maintained by the Go team" with "no compatibility guarantees" (S11). So the design can be copied; the code is not offered for reuse.

### 3.7 Collected unless switched off, or when a condition is met (Homebrew, Semgrep)

Read as the contrast case: these are not private by default.

**Homebrew (S12).**
- **Record.** Install and build-error events with package and tap name, selected options, CI and developer-mode flags, architecture, OS version, Homebrew version; command events with option names "after option values have been removed". "The analytics payload does not contain a user identifier or an IP-address field."
- **Consent step.** Opt-out: "Homebrew displays a notice before analytics are enabled so a user can opt out before sending an event"; `brew analytics off` or an environment variable.
- **Keeping detail out.** Only "non-private GitHub tap names"; a non-default prefix is reported only as `custom-prefix`; a config variable's name and state are recorded but "not ... the variable's value"; build errors carry no logs.
- **Counting.** Events are kept 365 days; public aggregate reports and JSON are published.
- **A maintainer can count:** operations per package, platform and version. **He cannot count:** people. The page says install counts "measure operations rather than unique users".
- **Failure modes in the source.** "Low usage alone does not establish that removing a command or package is safe"; "Analytics must not replace technical evidence or maintainer judgement."

**Semgrep (S13).** The nearest case to a rule set learning from use.
- **Record.** Among other things: "Rule hashes with findings: Map of rule hashes to number of findings", total findings, number of ignored findings, error classes, timing per rule, a random per-machine user id, a one-way hash of the project URL, and the client IP address.
- **Consent step.** Default mode `auto`: "metrics are sent whenever rules are pulled from the Semgrep Registry or the user is logged in"; no metrics with only local rule files. `--metrics off` stops them. The page notes that some integrators "turn on metrics for every run".
- **Keeping detail out.** Source code and private rules "never leave your environment". File names, commit data and finding messages are not sent as metrics. Identifiers are hashed, and the page states the limit of that itself: "data are anonymous only when the source values are unknown".
- **A maintainer can count:** findings per rule, ignored findings in total, distinct machines per rule set, slow rules. Stated use: "Understand which rules are providing value to the user; diagnose high false-positive rates". **He cannot count (from what was read):** whether a given finding was right; ignored findings per rule (the field read is a total). **Not available at all** for anyone who runs with local rules only or with metrics off.
- **Failure modes.** None reported in the part read. SYNTHESIS: the sample is every registry user who did not switch it off, which is a different bias from opt-in but still a bias (people and firms that switch it off are missing).

### 3.8 Opt-in publication tied to a workflow identity (OpenSSF Scorecard)

- **Record.** The result of the Scorecard checks for one repository, as JSON, SARIF or an in-toto statement (S14).
- **Consent step.** The repository owner sets `publish_results: true` in the workflow (the input is listed as "recommended"; its default value was not read) and grants the job `id-token: write` (S14). Without that, the Action still runs and results stay in the repository's own code scanning alerts.
- **Keeping detail out.** Publication is for public repositories' own scores. The Action is "free for all public repositories"; private repositories need GitHub Advanced Security or the command line (S14). Not found in the parts read: an explicit statement that results from a private repository are refused by the API.
- **Counting and authenticity.** The published result is accepted only with GitHub's OIDC token, "which verifies the authenticity of the result when publishing it", and only if the workflow obeys restrictions (no top-level env vars, no workflow-level write permissions, only approved actions in the job, hosted Ubuntu runner), "to ensure the integrity of our API dataset" (S14). Results are served from a public REST API; the project also scans "more than 1.3 million repositories every week" itself, and a published result "replaces the results of the team's weekly scans" (S14, S15).
- **A maintainer can count:** scores per check across all public repositories it scans, because it scans them itself; and repositories that publish. **He cannot count:** private repositories at all; and the population is fixed by its own crawl, not by who chose to report.
- **Failure modes in the source.** Publishing fails quietly by default: "a failed publish is reported as a warning annotation, and the step still succeeds" (S14). The workflow restrictions are called "restrictive" by the project itself (S14). The weekly scan omits three checks "due to the API costs" (S15).
- SYNTHESIS: Scorecard does not depend on results coming back. Its evidence comes from scanning public repositories directly. That route is open to the handbook's audit only for public repositories and only for checks a remote reader can decide.

### 3.9 Result entries submitted by pull request (SWE-bench experiments)

- **Record.** An entry of `metadata.yaml`, a README, a logo and a `results/` folder (resolved instance ids and breakdowns), pointing to the submitter's own public repository that holds predictions, per-instance logs and reasoning traces (S16).
- **Consent step.** The submitter builds the entry, publishes their own repository, and opens a pull request; `publish` and `register` both have `--dry-run`, "which prints exactly what they would do and touches no network" (S16).
- **Keeping detail out.** Not designed for privacy. Artifacts "must be public". The compromise for proprietary systems is that code need not be released but reasoning traces must be (S16).
- **Counting and checking.** One merged folder per submission. `swebench submit verify` "re-grades every instance from its recorded test output"; a "verified" mark is given when the maintainers rerun the model on a random subset (S16).
- **A maintainer can count:** entries, per split, per date; resolved instances per entry. **He cannot count:** runs that were never submitted (only results someone chose to show arrive).
- **Failure modes in the source.** "the top-performing submissions ... typically have not open sourced their code nor been verified" (S16). From 2025-11-18 two boards accept only submissions with a publication and an academic or research-lab author, to keep the board from being "a product validation platform" (S16). That is the maintainers narrowing who may submit because of who was submitting.

### 3.10 Data calls to organisations (OWASP Top 10; ATT&CK Sightings)

**OWASP Top 10.**
- **Record.** Per contributor and year: the number of applications tested and the number with at least one instance of each CWE (S17). In 2017 a spreadsheet template (S18).
- **Consent step.** An organisation answers a public call. In 2017 the routes were a pull request with the spreadsheet, an email, or a Google form (S18).
- **Keeping detail out.** By aggregation: counts of applications, not applications. The 2021 page thanks named organisations "along with some anonymous donors" (S17), so anonymous contribution was possible; how was not read.
- **Counting.** Incidence rate: "what percentage of the application population had at least one instance". Chosen over frequency because tool output "will drown" human findings (S17).
- **A maintainer can count:** share of tested applications with a weakness; share of applications tested for it; number of contributors (2017: "40+ submissions", 23 usable, about 114,000 applications, S18; 2021: "over 500,000 applications", S17). **He cannot count:** weaknesses nobody tests for; unique applications with certainty (2017 acknowledges "the likelihood of some repeat applications", S18).
- **Failure modes in the source.** Asking for a fixed list of 30 CWEs meant "organizations would primarily focus on just those 30" (S17): the form shaped the answers. "The results in the data are primarily limited to what we can test for in an automated fashion" (S17). Data "is looking into the past" (S17). For these reasons two of ten categories come from a community survey, not the data (S17). In 2017, 17 or more of 40+ submissions could not be used because they were in the older counting style (S18).

**MITRE ATT&CK Sightings Ecosystem.**
- **Record.** One JSON object per sighting: version, a UUID, start time, technique ids, detection type (`human_validated` or `raw`), detection source, and optionally software name, hash, two-digit sector code, country or region, platform, privilege level (S19).
- **Consent step.** An organisation emails to become a contributor, then uses an upload tool (S19). Contributors named on the page read are security vendors.
- **Keeping detail out.** By coarsening and by dropping fields. Sector is cut to two digits. Version 2 removed `size` because "when combined with data from other fields, [it] could reveal victim information despite our anonymizing attempts", and removed attribution (S19).
- **Counting.** Sightings per technique, per sector, per platform, over time; the full data set is published as a CSV (S19).
- **A maintainer can count:** how often a technique was seen by these contributors. **He cannot count:** prevalence in general (the contributors are "a select group"); much by the optional fields.
- **Failure modes in the source.** Optional fields "were reported in only a small sub-set of our data"; required fields often held "nondescript answers, such as none and unknown", so some analysis "tended to cover only a third of our data" (S19). Contributors used old versions of the technique list, which cost heavy normalisation; the fix proposed is to refuse old versions (S19). The project names the trade directly: "a tricky balance between encouraging maximum contribution and creating a data model that is more restrictive" (S19).

### 3.11 Signed submissions (in-toto, Sigstore, GitHub artifact attestations)

- **Record.** An in-toto attestation is "authenticated metadata about one or more software artifacts" in layers: a predicate (free-form, typed), a statement binding it to a subject, an envelope that "handles authentication" (S20). Scorecard can emit its results in this form (S14).
- **Consent step.** None of its own. One privacy point: for public repositories GitHub writes the signature bundle to "an immutable transparency log that is publicly readable"; for private repositories it uses an instance with no transparency log (S21). SYNTHESIS: a signed record from a public repository leaves a public trace of having been made.
- **What it adds.** Who or what produced a record. GitHub's page warns that attestations "are not a guarantee that an artifact is secure" and "Generating attestations alone doesn't provide any security benefit, the attestations must be verified" (S21).
- **A maintainer can count:** records with a valid signature from a known identity; so he can drop forged or duplicate submitters. **He cannot count:** truth. A signature says the record came from that workflow, not that the audit was run honestly or on a real setup.
- Not read: the DCO text (developercertificate.org was blocked), Sigstore's own documentation, the in-toto statement and envelope layer files.

### 3.12 Registered uploaders with credentials (wpt.fyi)

- **Record.** A test report uploaded to create a test run (S22). Its fields were not read.
- **Consent step and spam control.** The upload endpoint needs HTTP basic auth, and a person must "file an issue ... to register as a 'test runner'" (S22). So the gate is a human-approved list of senders.
- **A maintainer can count:** runs per registered runner. **He cannot count:** results from anyone not registered. Only this one section was read; no failure modes were read.

## 4. What a maintainer can and cannot count, side by side

| Mechanism | Can count | Cannot count |
|---|---|---|
| Issue form | Records by label, field, period | Who ran and did not report; duplicates from one setup unless asked |
| Pasted tool block | Version and platform spread among reporters | The same among non-reporters |
| Discussion form, poll | Posts per category; votes | Anything the poll does not ask (poll docs not read) |
| Private vulnerability report | Reports received | Anything public until published; export not read |
| SARIF file | Per rule id, kind, level, if files are returned | Nothing unless returned; same finding across repositories |
| Go telemetry (opt-in upload) | Approved counters by version and platform, weekly | Non-opted-in population; any person over time; unapproved counters |
| Homebrew analytics (opt-out) | Operations per package and platform | Unique users |
| Semgrep metrics (conditional) | Findings per rule hash; ignored total; machines per rule set | Whether a finding was right; local-rule or metrics-off users |
| Scorecard publish | Check scores for public repositories; publishers | Private repositories |
| SWE-bench pull request | Entries; resolved instances per entry | Unsubmitted runs |
| OWASP data call | Incidence and coverage per weakness; contributors | Untested weaknesses; unique applications with certainty |
| ATT&CK Sightings | Sightings per technique from contributors | General prevalence; most optional-field analysis |
| Signed attestation | Records from a verified identity | Whether the record is true |
| wpt.fyi upload | Runs per registered runner | Unregistered results |

## 5. Patterns across the sources (SYNTHESIS throughout)

These are this session's reading across the sources. No source states them in these words, and none was tested.

1. **Private by default costs the denominator.** Every design where nothing leaves without a chosen act (3.1 to 3.4, 3.6, 3.9) yields a count of records and no count of runs. A "share of users who hit this rule" figure is only available in the designs that collect by default or by crawl (3.7, 3.8).
2. **Opt-in return is small and skewed, by the best-documented case.** Go's figures (about 100, then about 1,800 after prompting, against a stated target of about 16,000) are for a tool with a very large user base. The return rate itself is not given in the parts read, since the base is not stated there. For a handbook with few users, a statistical reading of opt-in records is not supported by anything read; records would be cases, not a sample.
3. **What is asked shapes what comes back.** OWASP's fixed list of 30 produced answers about those 30. Sightings' optional fields came back empty. A feedback record's required fields are, in effect, the only data.
4. **Detail is kept out by not collecting it, not by scrubbing it.** The designs read use an approved-list of fields (Go), coarsening (Sightings sector to two digits, Homebrew `custom-prefix`), names without values (Homebrew config variables), and hashing with its limit stated (Semgrep). SARIF's redaction tokens are the only scrub-after device read, and its use was not read. No source read claims to remove proprietary detail from free text.
5. **Spam is met by gates on the sender.** Rate limits (GitHub private reports), a human-approved sender list (wpt.fyi), workflow identity (Scorecard), eligibility rules (SWE-bench), and "must be written by a human" (Next.js). Each gate also lowers return.
6. **A reviewable local record before sending is an existing pattern in three forms:** the pasted block (3.2), the local weekly report with a viewer (3.6), and the dry run (3.9).
7. **Counting needs a stable rule identifier in the record.** SARIF `ruleId`, Semgrep rule hashes, ATT&CK technique ids and CWE numbers all serve this. Sightings shows the cost when the identifier set changes version under the contributors.

## 6. Looked for and not found; not read

**Looked for and not found, in the sources read:**
- A stated return rate (records returned over runs) for any hand-carried mechanism.
- Any mechanism that removes proprietary detail from free text after the fact.
- A mechanism that is both strictly private by default and yields a count of runs.
- A statement in GitHub's issue form documents treating the required checkbox as consent to publication.
- Whether private repositories can publish to the Scorecard API, and whether SARIF upload to code scanning is free for private repositories.

**Not searched for at all.** No web search was run. In particular this session did not look for an existing agent rule set (for example a shared instruction-file collection) that collects results from use, so nothing is claimed about whether one exists. That gap matters for the ticket's phrase "open rule sets": the rule sets read here (Semgrep registry rules, Scorecard checks, OWASP Top 10, ATT&CK) are security rule sets.

**Blocked, so not read** (each fetch was refused by this session's permission system or proxy, and was not retried):
- `https://research.swtch.com/telemetry-opt-in` (Russ Cox on the opt-in decision and "campaign cost"). Its content is known here only as S9 and S10 describe it.
- `https://popcon.debian.org/FAQ` and the popularity-contest README on salsa.debian.org. Debian popularity-contest is therefore not covered at all.
- `https://semgrep.dev/docs/metrics` (the repository's `metrics.md` was read instead, S13).
- `https://docs.github.com/...` rendered pages for private vulnerability reporting and SARIF support (the source files in `github/docs` were read instead, S6 and S8).
- `https://center-for-threat-informed-defense.github.io/sightings_ecosystem/` (the repository's `docs/` sources were read instead, S19).
- `https://github.com/OWASP/Top10/tree/master/2021/Data` (the file there is one line: "Folder to store documentation related to the data collection efforts").
- `https://docs.oasis-open.org/sarif/sarif/v2.1.0/os/sarif-v2.1.0-os.html` (the SARIF specification prose; only the JSON schema was read).
- `https://developercertificate.org/`.

**Also not read:** telemetry.go.dev (the charts, the upload config, the privacy policy); the Homebrew `analytics.rb` and `analytics.sh` that S12 calls authoritative; the Scorecard web app code that enforces the workflow rules, and `action.yaml`; the `next info` implementation; GitHub's poll documentation, issue search documentation and the private vulnerability reporting API reusable; the OWASP 2021 data call announcement and the 2025 edition's method pages; the Sightings upload tool; SWE-bench's `checklist.md`; any crash reporter (Apport, reportbug), any survey programme, any benchmark upload service other than those named. Parts of sources marked "part" in Section 2 were not read beyond what is listed there.

**Limits of this file.** One session, one pass, no second reader. Quotations were copied from the fetched text; the commit ids in Section 2 are the heads of each repository's default branch at the time of reading, taken minutes after the raw files were fetched for the files fetched from `raw.githubusercontent.com`, so a file could in principle differ from that commit. The mechanisms were chosen by this session from the ticket's own list; the choice is not a survey.
