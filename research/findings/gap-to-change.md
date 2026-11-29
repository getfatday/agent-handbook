# How existing standards turn a reported gap into a reviewed change, and mark how much evidence each rule has

Research findings for the map ticket "How do existing standards turn a reported gap into a reviewed change, and mark how much evidence each rule has?" (issue 25 of `getfatday/agent-handbook`). Written 2026-11-28 by one worker session. This file is on a throwaway branch and is not meant to be merged.

**Status of this file.** It is a reading of other projects' documents. Nothing was run, installed or tried. No process below has been used on the handbook. A sentence that is this session's own inference, and not something a source says, is marked SYNTHESIS. Quotation marks around words from a W-source (Section 2) hold words as a model-written extract returned them; this session did not see the page itself and did not check them.

## 1. Answer in brief

**Change processes.** Nine were read (Rust RFCs, Python PEPs, Kubernetes KEPs, TC39, W3C Process, IETF, OWASP ASVS, Sigma rules, CIS Benchmarks). The seven with a written process share five parts:

1. **A small intake that is separate from the change.** An issue, a forum thread or a "Stage 0" idea comes first; the written proposal comes second (R1, P1, K1, T1, A1).
2. **A fixed form for the proposal** that forces the author to write what argues against it: drawbacks, alternatives, rejected ideas, prior art, open questions (R2, P1, K3).
3. **A named decider who is not the author**, and often a second role that checks form only and gives no verdict (PEP editors, KEP editors) (P1, K2, T1).
4. **A status on the proposal, including the refused ones.** Rejected, withdrawn, deferred, postponed and replaced proposals are kept, with the reason (P1, K2, R1).
5. **A written rule for disagreement.** An objection must be answered with reasons; it need not be satisfied; the unresolved one is recorded (T1, W1, I3).

**Evidence marks.** Two families were found, and they measure different things.

- **Medicine grades the body of evidence behind a recommendation** (GRADE: four levels, a start level set by study design, five reasons to go down, three to go up; USPSTF: three certainty levels and an explicit "insufficient" statement). GRADE keeps the strength of the recommendation as a separate value from the certainty of the evidence (G1, U1).
- **Technical standards grade the rule's maturity by what has been done with it**: tests written, two independent implementations, deployment, time in use, no false positive reported (T1, I1, I2, W1, K3, S3).

The "levels" of the two security standards read (ASVS L1 to L3, CIS Level 1 and 2) are not evidence marks. They rank how much a requirement is worth doing first, or how strict a profile is (A2, C2).

SYNTHESIS: the library's two words, SYNTHESIS and ASSEMBLED, say where a principle came from. Every scheme read here marks something else: what was done to test the statement afterwards. None of them would give any library rule a mark above its lowest step today, because nothing has been run. The library already defines a change loop for a corpus (ARA-006) and a grade for an item of evidence (ARA-005); neither is applied to the library's own rules.

## 2. Sources and how each was read

"Opened directly" means this session cloned the project's own repository and read the file text itself. "Part" names what was read. "Model-written extract" means a fetch tool returned a small model's answer about the page; the page text itself was not seen. Direct fetches of `rfc-editor.org`, `gradepro.org`, `uspreventiveservicestaskforce.org`, `cisecurity.org`, `cebm.ox.ac.uk`, `datatracker.ietf.org` and the NCBI interface were refused by the proxy (HTTP 403 on connect), so every W-row is an extract.

| Id | Source (primary) | Commit or date | How read |
|---|---|---|---|
| R1 | Rust RFCs, `README.md`, repo `rust-lang/rfcs` | `34360006` (2026-11-27) | Opened directly, full file |
| R2 | Rust RFCs, `0000-template.md` | same | Opened directly, full file |
| P1 | Python, PEP 1, `peps/pep-0001.rst`, repo `python/peps` | `c2458303` (2026-11-26) | Opened directly: lines 1 to 640 in full; lines 641 to 909 headings and search matches only |
| K1 | Kubernetes, `keps/README.md`, repo `kubernetes/enhancements` | `a94b3030` (2026-11-26) | Opened directly, full file |
| K2 | Kubernetes, KEP-0000, `keps/sig-architecture/0000-kep-process/README.md` | same | Opened directly, part: headings, "KEP Metadata", "KEP Workflow", "KEP Editor Role", "Drawbacks" |
| K3 | Kubernetes, KEP template, `keps/NNNN-kep-template/README.md` and `kep.yaml` | same | Opened directly: `kep.yaml` in full; of the README the headings, "Graduation Criteria", the opening of the production readiness questionnaire, "Drawbacks", "Alternatives" |
| T1 | TC39 process document, `index.html`, repo `tc39/process-document` | `1d498bdf` (2025-01-22) | Opened directly, full text, markup removed by a script |
| W1 | W3C Process, `index.bs`, repo `w3c/process`. The file's own header says `Status: CG-DRAFT`: this is the editors' working draft, not the Process in force | `0230ec7c` (2026-11-26) | Opened directly, part: definitions of consensus and dissent, "Managing Dissent", "Registering Formal Objections", "Classes of Changes" (classes 1 to 3; the text of classes 4 and 5 was not read), "Errata Management", "Candidate Amendments", Working Draft and Candidate Recommendation, Superseded, Obsolete and Rescinded, "Implementation Experience", the opening of "Advancement on the Recommendation Track" |
| A1 | OWASP ASVS, `CONTRIBUTING.md`, repo `OWASP/ASVS` | `d4f51a1c` (2026-11-27) | Opened directly, full file, lines cut at 600 to 700 characters |
| A2 | OWASP ASVS 5.0, `5.0/en/0x03-What-is-the-ASVS.md` | same | Opened directly, part: lines matched by a search for "level" |
| S1 | Sigma specification, `specification/sigma-rules-specification.md`, repo `SigmaHQ/sigma-specification` | `ba9251aa` (2026-06-09) | Opened directly, part: the "Status", "FalsePositives" and "Level" sections |
| S2 | SigmaHQ conventions, `sigmahq/sigmahq-rule-convention.md`, same repo | same | Opened directly, part: "Status" and "False Positives" lines |
| S3 | Sigma rules repo `SigmaHQ/sigma`: `.github/workflows/sigma-rule-promoter.yml`, `tests/promote_rules_status.py`, `Releases.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/ISSUE_TEMPLATE/false_positive_report.yml`, `.github/workflows/goodlog-tests.yml` | `ddf1d4f8` (2026-11-28) | Opened directly. Promoter workflow and script in full; `Releases.md` lines 31 to 46 and search matches; the pull request template in full; field labels of the false positive form; first 60 lines of the goodlog workflow. `CONTRIBUTING.md`: search matches only. No rule file was read |
| I1 | IETF, RFC 2026, "The Internet Standards Process, Revision 3", `rfc-editor.org/rfc/rfc2026.html` | fetched 2026-11-28 | Model-written extract |
| I2 | IETF, RFC 6410, `rfc-editor.org/rfc/rfc6410.txt` | fetched 2026-11-28 | Model-written extract |
| I3 | IETF, RFC 7282, "On Consensus and Humming in the IETF" (the extract reports its category as Informational), `rfc-editor.org/rfc/rfc7282.html` | fetched 2026-11-28 | Model-written extract |
| G1 | GRADE Handbook, `gdt.gradepro.org/app/handbook/handbook.html`. The extract reports a notice on the page that the handbook is being replaced by a "GRADE Book" | fetched 2026-11-28 | Model-written extract, four calls over the page in windows of 100,000 characters; the fourth window was reported cut. The answers covered Sections 1.2, 3.1, 5, 5.1.1, 5.2, 5.3, 5.4, 6.1 to 6.1.4, part of 6.2, 6.3.2, 8, 9 |
| U1 | US Preventive Services Task Force, "Grade Definitions", `uspreventiveservicestaskforce.org/.../grade-definitions` | fetched 2026-11-28 | Model-written extract |
| C1 | CIS, blog "The CIS Benchmarks Community Consensus Process" (the extract gives 2021-07-01), `cisecurity.org/insights/blog/...` | fetched 2026-11-28 | Model-written extract. A blog post by the owner of the process, not a process document |
| C2 | CIS Benchmarks FAQ, `cisecurity.org/cis-benchmarks/cis-benchmarks-faq` | fetched 2026-11-28 | Model-written extract |
| B1 | BMJ 2016;354:i3507, "When and how to update systematic reviews: consensus and checklist", `bmj.com/content/354/bmj.i3507` | fetched 2026-11-28 | Model-written extract; it reported that the checklist and the figure were not in the text it saw |
| L1 | This repository, `HANDOFF.md` | `58f0a03` (`origin/main`) | Opened directly, full file |
| L2 | This repository, `library/front/read.html`, Section 7 | same | Opened directly, Section 7 in full, markup removed by a script |
| L3 | This repository, `library/front/KERNEL.md` | same | Opened directly, Sections 0 to 5 and most of 6; Section 7 and Appendix K not read |
| L4 | This repository, `library/front/GLOSSARY.md` | same | Opened directly, part: lines 451 to 500 and 543 to 640 |
| L5 | This repository, ARA-006 `library/sessions/s6/manual.html` | same | Opened directly, part: Sections 2, 3, 5 ("Parts of a candidate") and 7 |
| L6 | This repository, ARA-005 `library/sessions/s5/manual.html` | same | Opened directly, part: Section 4 |

## 3. Change processes, one by one

Each entry gives intake, who reviews, what a change must carry, and how disagreement is recorded.

### 3.1 Rust RFCs (R1, R2: opened directly)

- **Intake.** Only "substantial" changes need an RFC; bug fixes and rewording that does not change meaning go by ordinary pull request. Before writing, the author is told to seek feedback on a chat server or forum. Issues filed on the RFC repository "are not actively looked at by the teams".
- **Review.** The pull request is labelled with a sub-team and assigned to one member. A member proposes a "final comment period" with a disposition (merge, close or postpone). All members of the sub-team must sign off before it starts. It lasts ten calendar days and is advertised.
- **Must carry.** The template's sections: Summary, Motivation, Guide-level explanation, Reference-level explanation, Drawbacks, Rationale and alternatives, Prior art, Unresolved questions, Future possibilities.
- **Disagreement.** Entering the final comment period "does not require consensus amongst all participants". For long threads a summary comment sets out "major tradeoffs/points of disagreement". Off-thread discussion is summarised back on the pull request. Authors are told not to squash or rebase commits once visible. If the reasoning is not clear from the thread, the sub-team adds a comment with the rationale.
- **After acceptance.** An accepted RFC should not be substantially changed; a larger change is a new RFC with a note on the old one. The file takes the pull request's number.

### 3.2 Python PEPs (P1: opened directly)

- **Intake.** An idea is first put to a public forum to see if it has "any chance of acceptance". A PEP needs a champion and a sponsor from a named list of roles.
- **Review, two kinds.** PEP editors check form: sound and complete, title accurate, language and markup correct. They "do not consider whether they seem likely to be accepted". The Steering Council, or a PEP-Delegate it approves, decides on content. A delegate can be declined for "a potential conflict of interest (e.g. working for the same organisation as the PEP submitter)".
- **Must carry.** Fifteen listed parts, among them Motivation, Rationale, Backwards Compatibility, Reference Implementation, Rejected Ideas, Open Issues and an optional Change History.
- **Disagreement.** The author is responsible for "documenting dissenting opinions". The Rationale "should provide evidence of consensus within the community and discuss important objections". Rejected Ideas are recorded with reasons, in part to stop the same idea returning.
- **Status.** Draft, Active, Accepted, Provisional, Deferred, Rejected, Withdrawn, Final, Superseded. A decided PEP gets a Resolution header that links the post that decided it. Of a rejected PEP the text says "It is still important to have a record of this fact." Provisional means accepted while "additional user feedback is needed"; such a PEP can still be rejected after release. A decided PEP is "a historical document rather than a living specification".

### 3.3 Kubernetes KEPs (K1, K2, K3: opened directly, parts)

- **Intake.** "Socialize an idea with a sponsoring SIG", then open a tracking issue; the KEP is numbered by that issue.
- **Review.** Metadata names reviewers and approvers; both "should be a distinct set from authors". Approvers decide the move to `implementable`. A KEP editor "should generally not pass judgement" beyond editorial corrections. A production readiness review by a separate approver team is required before `implementable`.
- **Must carry.** Summary, Motivation with Goals and Non-Goals, Proposal, Risks and Mitigations, Test Plan, Graduation Criteria, Drawbacks, Alternatives, Implementation History. Some answers are repeated in `kep.yaml` "to enable automation to verify the presence of the review".
- **Status.** `provisional`, `implementable`, `implemented`, `deferred`, `rejected`, `withdrawn`, `replaced`, with `replaces` and `superseded-by` fields. A rejected KEP "is kept around as a historical document".
- **The process states its own cost.** KEP-0000's Drawbacks section says review capacity is "already at a premium" and the process may add "an unreasonable bottleneck".

### 3.4 TC39 (T1: opened directly, full text)

- **Intake.** Ideas in any form are Stage 0, with no entrance criteria.
- **Review.** The committee must approve each stage. Designated reviewers "should not be authors of the spec text" and "must be chosen by the committee, not by the proposal's champion". They and the editors sign off before Stage 2.7.
- **Disagreement.** Where consensus is not reached "the committee must record a good description of why a proposal did not advance", at least in the meeting notes and in an issue on the proposal's repository. There is no rejected state. A proposal can move back a stage, with a rationale and committee consensus. Conditional advancement is time-limited and tracked by an issue.
- The stages are also a maturity mark: see Section 4.3.

### 3.5 W3C Process (W1: opened directly, parts; an editors' draft)

- **Classes of change.** Five: (1) no change to text content, (2) changes that do not affect how the document is interpreted, (3) other changes that add no feature, (4) new features, (5) registry changes. "If there is any doubt or disagreement as to whether a change functionally affects interpretation, that change does not fall into this class" (class 2).
- **Intake.** Working Groups "must keep a public record of errors that are reported by readers and implementers", compiled at least quarterly. An erratum can carry a "candidate amendment": a non-normative annotation, marked as such, placed in the published document before the change is formally adopted.
- **Disagreement.** Dissent is defined as at least one sustained objection. The Chair may record a decision over dissent; "Groups should favor proposals that create the weakest objections". Any individual may register a Formal Objection, which must summarise the issue, the decision appealed and the rationale. It receives a formal response, its record is made available, and its resolution is recorded at the same visibility. A request to advance a document "must provide public documentation of any Formal Objections" and must formally address all issues raised since the last stage.
- **Retirement.** Superseded, Obsolete and Rescinded are distinct statuses; an Obsolete Recommendation can be restored.

### 3.6 IETF (I1, I2, I3: model-written extracts only)

- As extracted from RFC 2026: a Last Call of at least two weeks (four when the action does not come from a Working Group), a decision by the IESG, and an appeal path from Working Group to IESG to IAB, with a two-month limit. A superseded specification moves to Historic.
- As extracted from RFC 7282 (Informational): rough consensus is reached when all issues are "addressed, but not necessarily accommodated"; "It's the existence of the unaddressed open issue, not the number of people, which is determinative"; a finding of rough consensus needs "a reasoned explanation to the person(s) raising the issue". The extract says the document sets no formal recording requirement.

### 3.7 OWASP ASVS (A1: opened directly)

The closest case read to a numbered rule set under the library's Section 7.

- **Intake.** Issue first: "Make sure there is a related issue before opening a pull request." Discussion stays in the issue. A pull request waits for an "Awaiting PR" label or a go-ahead from a project lead.
- **Numbering.** A minor release may add, remove, split or merge requirements, but "overall numbering and the section structure will stay the same". Only a major release renumbers. The 4.0.3 to 5.0.0 renumbering left issue discussions pointing at old numbers; the project keeps mapping files so a reader can find what a number meant at a given date.
- **Change tags on the rule itself.** Each changed requirement carries a tag until the next release: `[P:WEAKENED]`, `[P:DELETED]`, `[P:WORDING]`, `[I:ADDED]`, `[I:STRENGTHENED]`, `[I:TRANSFORMED]`, `[I:MERGED_TO x.y.z]`, `[I:SPLIT_FROM x.y.z]`, `[M:MOVED_FROM x.y.z]` and others. At release the tags are moved to a release-notes file.
- **Not found in this file:** who the project leads are, how they decide, or any rule for a disagreement that agreement in the issue does not settle.

### 3.8 Sigma rules (S1, S2, S3: opened directly, parts)

- **Intake.** Two forms: a rule proposal and a "False Positive Report" (label `False-Positive`; required fields are the rule's UUID, an example event log and a description). The pull request template asks for one changelog line per changed file with a prefix (`new:`, `update:`, `fix:`, `remove:`, `chore:`), and an example log event for a false positive fix.
- **Checks.** Workflows run the rules against baseline logs of clean systems and list matches other than those in a file of known false positives.
- **Not read:** how reviewers are assigned and who merges.

### 3.9 CIS Benchmarks (C1, C2: model-written extracts of a blog post and an FAQ)

As extracted: drafts are discussed in tickets and threads on CIS WorkBench "until a consensus has been reached"; there is a draft review and a final review of about two weeks; a problem is reported by ticket after joining the benchmark's community. The extract found no description of how a dispute is settled or who decides when consensus fails. No process document was found in a public repository.

## 4. Evidence and maturity marks

### 4.1 GRADE (G1: model-written extract)

As extracted:

- Four levels for a body of evidence: High, Moderate, Low, Very Low. High is "We are very confident that the true effect lies close to that of the estimate of the effect."
- The start level depends on study design: randomized trials start high, observational studies start low.
- Five reasons to rate down, each by one or two levels: risk of bias, inconsistency, indirectness, imprecision, publication bias. Three reasons to rate up: large effect, dose-response gradient, plausible residual confounding.
- Across outcomes, "the lowest quality of evidence for any of the critical outcomes determines the overall quality".
- The strength of a recommendation is a second value with two steps, strong and weak (also called conditional). It is not set by the evidence level alone: Section 1.2 is quoted as saying "strong recommendations can result from low or even very low confidence". Section 6.3.2 is quoted as saying this happens "rarely", that GRADE "discourages" it, and that there are "five paradigmatic situations" (not obtained).
- Two further outcomes exist: a recommendation to use something "only in research" under three conditions, and no recommendation, for which panels "should specify the reason".
- **Not obtained:** the full text of Sections 6.1 and 6.2, and any rule for re-rating when new evidence arrives.

### 4.2 USPSTF (U1: model-written extract)

As extracted: letter grades A, B, C and D combine certainty with the size of net benefit. A separate "I statement" says the evidence "is insufficient to assess the balance of benefits and harms". Three certainty levels are each defined partly by what later evidence could do. High: the conclusion is "unlikely to be strongly affected by the results of future studies". Moderate: "As more information becomes available, the magnitude or direction of the observed effect could change". Low: "More information may allow estimation of effects".

### 4.3 Maturity by what was done with the rule

- **TC39 stages (T1, opened directly).** Stage 2.7 needs complete specification text and reviewer sign-off. Stage 3 needs "sufficient testing". Stage 4 needs "Two compatible implementations which pass the Test262 acceptance tests" and "Significant in-the-field experience with shipping implementations". At Stage 2.7 no change is requested "aside from those elicited through testing, implementation, or usage experience".
- **IETF (I1, I2, extracts).** RFC 2026: Proposed Standard needs neither implementation nor operational experience; Draft Standard needs "at least two independent and interoperable implementations from different code bases"; minimum times at each level. RFC 6410 reduced three levels to two and dropped the formal interoperability report; the reasons extracted are that most documents stayed at Proposed Standard and rarely advanced, and that the top two levels measured the same thing.
- **W3C (W1, opened directly, an editors' draft).** A Candidate Recommendation is published to gather implementation experience. In judging "adequate implementation experience" the Team considers, among other things: "are there implementations created by people other than the authors of the specification?", "are implementations publicly deployed?", "are there reports of difficulties or problems with implementation?".
- **Kubernetes (K3, opened directly).** A KEP names a stage: alpha, beta or stable. The template's example criteria for GA are "N examples of real-world usage", "N installs", "Allowing time for feedback". Its note: "GA criteria must not include any functional, security, monitoring, or testing requirements. Those must be beta requirements." It also says at least two releases generally pass between beta and GA, because back-to-back releases leave "no opportunity for user feedback".
- **Sigma (S1, S2, S3, opened directly).** A per-rule `status` field: `experimental`, `test`, `stable`, `deprecated`, `unsupported`. "All newly created rules must start with a status of `experimental`". `Releases.md` says `testing` or `stable` "means the rule is at least of an age of half a year and no false positives were reported on it", and that experimental rules "will eventually be promoted" after a grace period. The script that does this promotes any experimental rule whose last modification is 300 or more days old; it reads only the dates, not the reports. Every one of the 56 lines of the workflow that would run it monthly begins with `#`: at this commit the workflow is switched off. A deprecated rule points to its replacement through a `related` field. `level` (informational to critical) is a separate field for how serious a match is.

SYNTHESIS: Sigma is the only rule set read that marks field maturity on each rule, and its mark rises on silence (time with no report), not on a positive record. Whether any false positive report reached a rule cannot be told from a date. This is the denominator problem the field-evidence research (issue 24) already named: no report is not the same as use without a fault. `Releases.md` ("half a year") and the script (300 days) also give different periods.

### 4.4 Levels that are not evidence marks

- **ASVS (A2, opened directly, part).** "Levels are defined by priority-based evaluation of each requirement based on experience implementing and testing security requirements. The main focus is on comparing risk reduction with the effort to implement the requirement."
- **CIS (C2, extract).** Level 1 is "a base recommendation that can be implemented fairly promptly"; Level 2 is "defense in depth".

## 5. Set beside the library's current steps

The library's steps, from `HANDOFF.md` "How a change is made" (L1): (1) blind research, (2) merge, (3) independent review, (4) fixes, (5) mechanical checks, (6) kernel and symptom index, (7) held-out test, then commit and publish. `HANDOFF.md` describes them as the order in which "a new manual has been made". Section 7 of `read.html` (L2) holds ten rules as counted from the text with markup removed: glossary first; one word for one thing; test a term at its edges; a D number for each difference, resolved in the same change; add a rule at the end of its list; do not change a section number; raise the issue number and add a log row; do not change a transcript or a research report; keep method out of the glossary; search for avoid-words before publishing.

Everything in the two right-hand columns is SYNTHESIS: it is this session's comparison, not a statement of any source.

### 5.1 By process

| Process | Where it would add | Where it would conflict |
|---|---|---|
| Rust RFC (3.1) | Before step 1: an intake and a threshold that sends small changes (rewording, "bug fixes") past the full process. At step 2: a fixed form with Drawbacks, Alternatives, Prior art, Unresolved questions. Between steps 4 and 6: a timed final comment with a stated disposition. | Step 1: an RFC is written by a party that knows the thing it changes, and its Prior art section looks outward; blind research withholds the library on purpose. Steps 3 and 4: the sub-team that decides is a standing group of people; the library has one owner who merges. Step 7: an RFC is accepted on argument, with no test. |
| Python PEP (3.2) | Step 3: a split between a form check that gives no verdict and a content decision by a named party, with a conflict-of-interest ground for declining the decider. After step 4: statuses Rejected, Withdrawn, Deferred, Superseded and a Resolution link; the log (D and N rows) records changes that were made, and nothing read in Section 7 records a proposal that was refused. Provisional status is a mark for "accepted, feedback still needed". | Step 6 and Section 7: a decided PEP is frozen as history and the living text lives elsewhere; the library's manuals are the living text and are changed in place with a raised issue number. Step 7: none. |
| Kubernetes KEP (3.3) | Step 3: reviewers and approvers named in metadata and distinct from authors. Step 5: answers repeated in a machine-read file so a check can confirm the review happened. Step 7 and after: graduation criteria written before the work, with the rule that the last stage is earned by use and time, not by more tests. | Steps 1 to 7 as a whole: the process names its own load on review capacity as a risk; the library has one owner. The stage ladder assumes releases and users that send reports; the library has neither yet. |
| TC39 (3.4) | Step 3: reviewers chosen by the deciding body and not by the author. Step 7: the test suite is written before acceptance (Stage 2.7) and acceptance needs two independent implementations that pass it. A proposal that did not advance gets a recorded reason; a proposal can move back a stage. | Step 7: Test262 is public and shared; the library's held-out cases are deliberately outside the repository, and `HANDOFF.md` says their writers had read the manuals. Step 2: a TC39 change is an edit set against the current standard, integrated by editors only at Stage 4; the library merges first and reviews after. |
| W3C (3.5) | Before step 1: classes of change that set how much process a change needs, with the rule that doubt moves a change to the heavier class. Step 4: a public record of reported errors, and a marked, non-binding annotation in the published text while a correction waits. Steps 3 and 4: a sustained objection gets a formal answer and travels with the request to advance. Retirement: Obsolete and Rescinded as statuses that leave the text and its number in place. | Section 7 rule on D numbers says to apply the resolution to the earlier manual "in the same change" and not to leave it for a later pass; a candidate amendment is exactly a correction left visible and unapplied. Step 6: W3C advances a document only with implementation experience; the kernel is rebuilt at every pass with none. |
| IETF (3.6, extracts) | Steps 3 and 4: a rule for closing a review over an objection (answered with reasons, not necessarily satisfied) and an appeal path. A two-step ladder in which the second step is earned by deployment. | The RFC 6410 extract reports that most documents never left the first level; a ladder whose upper step is rarely reached marks little. One owner: there is no body to appeal to. |
| OWASP ASVS (3.7) | Before step 1: issue first, agreement in the issue, then the change. Section 7: tags on the changed rule that name the kind of change (WEAKENED, STRENGTHENED, SPLIT_FROM, MERGED_TO), which is close to what a D number records; mapping files for old numbers. | Section 7 "add a rule at the end" and "do not change a section number": ASVS removes, splits and merges requirements inside a section in a minor release and renumbers in a major one. It reports the cost of having renumbered. The library's rule is the stricter one. |
| Sigma (3.8, 4.3) | Before step 1: a report form with required fields, including the rule's identifier and the evidence. Step 5: checks that run each rule against known-clean data. Per rule: a status field, and a replacement pointer on a deprecated rule. | The promotion rule (time with no change) would raise a library rule's mark while nobody was using it. It conflicts with the map's stated measure, rules gaining field evidence, and with principle 3 of the kernel (a claim is not evidence). |
| CIS (3.9, extracts) | Little that can be stated: tickets and threads per benchmark, two review rounds. | Not enough was read to say. |
| GRADE (4.1, extract) | A per-rule mark with fixed levels, a start level set by the kind of source, and named reasons to go down or up. Two values per rule in place of one: how sure, and how strongly recommended. An explicit "only in research" outcome and an explicit "no recommendation, with the reason". | The scale assumes several studies of one question; the library's sources are single write-ups and a session's reasoning, so every rule would start at the bottom and the down-rating reasons would have nothing to act on. ARA-005 already defines a grade A to E for an item of evidence (L6); a second scale under the word "grade" would collide with a glossary term. |
| USPSTF (4.2, extract) | An "insufficient evidence" statement as a published outcome beside the grades; certainty levels defined by what later evidence could change. | The same as GRADE: it presumes studies. |

### 5.2 By step

| Library step | What the sources do at the same point | Add or conflict |
|---|---|---|
| Before step 1 (no intake step is listed in `HANDOFF.md`) | Issue, forum thread, Stage 0, error record, false positive form. A threshold or class decides how much process follows (R1, K1, W1). | Adds. No source read starts from research; all start from a report or an idea. ARA-006 Section 2 (L5) already has a change test with four questions for a signal; `HANDOFF.md` does not show it being used for the library itself. |
| 1 Blind research | No source has it. Prior art and alternatives are written by an author who knows the current text (R2, P1, K3). | Conflict in order, not in aim. Blindness guards against copying the library; the sources guard against ignoring what exists. GRADE's separation of evidence review from recommendation is the nearest idea found, and it was read only as an extract. |
| 2 Merge | The proposal is a separate document; the governed text changes only after the decision (P1, T1, R1). | Conflict. The library merges, then reviews. The sources review, then merge. |
| 3 Independent review | Reviewers distinct from authors (K2), chosen by the decider and not by the author (T1), a form check with no verdict split from the content decision (P1), a ground for declining a decider with a conflict of interest (P1). | Adds. `HANDOFF.md` records that writer, reviewer and grader are the same model. |
| 4 Fixes | Changes made as new visible commits, not rewritten history (R1). Each objection answered; the unresolved ones recorded and carried forward (W1, T1, I3). Rejected ideas kept with reasons (P1). | Adds. Nothing read in Section 7 or `HANDOFF.md` says where a refused fix or a reviewer's standing objection is recorded. |
| 5 Mechanical checks | Markup check on submission (P1); metadata checks (K1 lists them as wanted, K3 mirrors answers for automation); rules run against clean baselines (S3). | Adds. Same direction as the `HANDOFF.md` list of faults that should become scripts. |
| 6 Kernel and symptom index | No source keeps a condensed second form of the standard that must match the first. The nearest is integration by editors at Stage 4 (T1). | Neither. No source informs this step. |
| 7 Held-out test | Tests are a condition of acceptance (T1), then independent implementations, then field use (T1, I1, W1, K3). Field use is a separate, later stage that tests cannot stand in for (K3). | Adds a stage after step 7 that the library does not have. Conflicts on openness: the sources' tests are public. |
| After step 7 | Per-rule or per-document status that moves both ways: Provisional, experimental, deprecated, Obsolete, Rescinded, Historic, back a stage (P1, S1, W1, I1, T1). | Adds. SYNTHESIS and ASSEMBLED do not move. The retirement statuses leave the number in place, which fits "never renumber". |

### 5.3 What the library already holds

Observed in the files (L4, L5, L6), not inferred:

- ARA-006 defines a candidate with eight parts (signals, class, part, change, draft case, state, made by, expires), five states (DRAFT, PROVED, PROMOTED, EXPIRED, REJECTED), "A REJECTED candidate stays", and eight proof steps that end with review by a person.
- ARA-005 defines a basis (MEASURED, INFERRED, GUESS), a grade A to E calculated from an item's fields with rules to go down and up, and a support value (REPRODUCED, CONSISTENT, CONTESTED, NOT JUDGED). Its own caution reads: "This grade set is an assembly. No source gives it. It is not tested."
- The kernel (L3) says of SYNTHESIS and ASSEMBLED: "None is tested. None rests on independent studies that agree", and that for seven principles the word is a default.

SYNTHESIS: the ticket says the library has two words for evidence. It has those two for the origin of a principle, and three further scales for claims and items. The parts of an ARA-006 candidate and the fields of a Rust RFC or a KEP overlap heavily (pointers to the signal, the proposed change, a state, an expiry, a recorded rejection). What the outside processes have and ARA-006 does not, as far as it was read: a section for alternatives and drawbacks, a rule for an unresolved objection, a decider chosen apart from the author, and a class that lets a small change skip steps. Whether the library should be governed by its own ARA-006 is a decision for the owner; this file only records that the question exists.

## 6. Looked for and not found

- **A standard that tags each rule with a grade of the evidence behind that rule, outside medicine.** None of the nine technical sources does. Their marks are on a document, a proposal or a detection rule, and they record implementation and use, not the strength of the argument for the rule.
- **A rule for moving a mark down when evidence arrives.** Found only as status changes (deprecated, Obsolete, Rescinded, back a stage, Provisional to Rejected). No source read states a threshold of contrary reports that lowers a mark. In the GRADE and USPSTF extracts no re-rating procedure was returned.
- **A positive field-evidence count per rule.** Not found. Sigma's promotion is by elapsed time; Kubernetes offers "N examples of real-world usage" only as an example criterion that each proposal fills in.
- **A process with blind research as a step.** Not found in any source.
- **A process built for one owner and agent sessions.** Not found. Every process read assumes a standing group of people who review.
- **An agent rule set with a change process or evidence marks.** Not searched for. This ticket did not look at agent rule sets at all.
- **A CIS process document in a public repository.** Not found; only a blog post and an FAQ were reached, as extracts.
- **How a Sigma rule moves from `test` to `stable`.** Not found in the files read.

## 7. Not read, or could not be verified

- Every W-row of Section 2 (IETF, GRADE, USPSTF, CIS, BMJ) is a model-written extract. The quoted words were not checked against the pages. The GRADE answers covered only the sections listed.
- Not obtained at all: Oxford CEBM Levels of Evidence (no fetch was permitted), the Cochrane Handbook, the USPSTF procedure manual, RFC 8789, RFC 5657, NIST publications, the "GRADE Book" that the handbook's notice points to.
- W1 is the editors' draft of the W3C Process at one commit. The Process in force may differ. The Council procedure, Advisory Committee review and the text of change classes 4 and 5 were not read.
- PEP 1 lines 641 to 909 (changing existing PEPs, transfer of ownership, editor workflow) were read as headings and search matches only. PEP 411 (Provisional) and PEP 13 (governance) were not read.
- Rust: the sub-team guideline files, the stabilization process and the tool that runs the final comment period were not read. Whether practice follows the README was not checked.
- Kubernetes: the feature-gate and API-versioning documents that define alpha, beta and stable, the conformance-test document and the production readiness KEP were not read; only the template's summary of them.
- Sigma: no rule file, no issue and no pull request was read. That the promotion workflow is commented out says nothing about whether promotions are made by hand.
- ASVS: the requirement chapters were not read; no tagged requirement was seen in use.
- No tracker was queried. How often any of these processes is followed, how long it takes, and how many proposals are refused are all unknown to this file.
- Not looked at: ISO or IEC directives, NIST comment processes, MITRE ATT&CK and CWE contribution processes, MISRA, architecture decision records, Semgrep or other linters' rule metadata, OpenSSF criteria.
- From this repository: ARA-006 Sections 8 to 20, ARA-005 outside Section 4, ARA-001 Section 8 and kernel Appendix K were not read. Statements about what ARA-006 lacks rest on Sections 2, 3, 5 and 7 only.

## 8. What `HANDOFF.md` states that these findings bear on

One statement does not match the file it points to, and two are thinner than the files they summarise:

- `HANDOFF.md` (and `CLAUDE.md` rule 3) give "an N number for every term decision" as one of the binding rules of `read.html` Section 7. In the text of `read.html` with markup removed, a search for "N number", "N-" followed by a digit, and "term decision" finds nothing, in Section 7 or anywhere on the page. Section 7 names D numbers only. The N rule may live in `log.html` or the glossary, which were not searched; as a statement about Section 7 it was not confirmed.
- "How a change is made ... In short" carries five of the ten Section 7 rules (glossary first, add at the ends, never renumber, a D number for each difference, raise issue numbers and add log rows). It leaves out: one word for one thing, test a term at its edges, do not change a transcript or a research report, keep method out of the glossary, search for avoid-words before publishing.
- The eight-step list is introduced as how "a new manual has been made". It is not written as the path for a correction or a reported gap, and no intake step is in it.

One point seen in passing, already recorded on the map by the ticket on GitHub mechanisms: the worktree made from `origin/main` at `58f0a03` has no `.github` directory, while `HANDOFF.md` says the check "runs on every pull request and on `main`".

## 9. New questions

1. Should the library's own rules go through ARA-006 as written (signal, candidate, proof, promotion by a person), with only the missing parts taken from outside, or is the library a different kind of corpus?
2. What is the unit that carries a maturity mark: a principle of the kernel, a numbered rule of a manual, or a manual?
3. What event moves a mark up? Time with no report (Sigma) is ruled out by "success is rules gaining field evidence"; the alternative is a positive record, and the field-evidence research found that strictly private return gives no count of runs.
4. Does a change class (W3C classes 1 to 4, Rust's "substantial") let small corrections skip blind research and the held-out test, and who assigns the class when the session that wants the change is the one classifying it?
5. Where is a refused change recorded? The resolution log holds D and N rows for changes made; ARA-006 keeps a REJECTED candidate; nothing read says the library has a staging place.
6. Can blind research and "review before merge" both hold: research blind, then a proposal document reviewed before any manual is edited?
7. Are a rule's source (SYNTHESIS, ASSEMBLED) and its field mark two values, as GRADE keeps certainty and strength apart, and what are the field mark's words given that "grade" is already a glossary term?
