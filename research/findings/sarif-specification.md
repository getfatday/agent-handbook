# What the SARIF specification says about redaction, suppression, result kinds, tool properties and terms of use

Research for the ticket "What does the SARIF specification say about redaction, suppression, result kinds and its terms of use?" (issue 58, map issue 20). Written 2026-11-28 by one worker session.

**Status of this file.** Reading only. No SARIF file was produced, validated or consumed by this session, and no SARIF tool was installed or run. Everything below says what the text states, not how any tool behaves. This file is on a throwaway branch and is not part of the library.

## The answer in brief

1. **Redaction.** Seven properties are redaction-aware, all describing the tool's run or the version-control revision, none describing a finding. Redaction is marked by putting a token string in place of the sensitive text and listing the tokens in `run.redactionTokens`. A result's message, its code snippet, its file locations and a suppression's justification are not redactable.
2. **Suppression.** A suppression is "a request to suppress a result". It records `kind` (required: `inSource` or `external`), and optionally `status` (`accepted`, `underReview`, `rejected`), `justification` (free text from a user), `location` and `guid`. It has no author and no date.
3. **`kind` and `level`.** Six kinds and four levels, each defined in one sentence (tables in section 3). A level other than `none` is allowed only when kind is `fail`.
4. **A tool's own properties.** Every object may carry a `properties` property bag; that is the general extension point. The schema closes every other object against unknown properties.
5. **Terms.** The specification carries an OASIS copyright notice that permits copying and works that explain or help implement it, and forbids modifying the document. Patents fall under the "RF on RAND Terms Mode" of the OASIS IPR Policy. That policy was not read, so what the mode obliges is not stated here.
6. **The owner's verdict on the rule.** Confirmed: 2.1.0 has no field whose defined meaning is "the rule is wrong". The verdict can be carried without breaking the format, in a `properties` bag or a custom taxonomy. The 2.2 draft adds an enumerated suppression reason, `ToolNoise`, which is the nearest standard field, and it is still a statement about one result.

## How sources were read

No claim in this file rests on a model-written extract. Two web pages were requested through the session's fetch tool and one by `curl`; all were refused before any content came back (see "Not read"). Everything cited was opened directly from a shallow clone of the specification's own repository, `github.com/oasis-tcs/sarif-spec`, commit `1742a253eb654bf8a4ed7c60eaef7412b2c23553` (2026-10-15), cloned 2026-11-28.

| Id | Source | How read |
|---|---|---|
| S1 | `sarif-2.1/prose/sarif-v2.1.0-committee-specification.htm` | Converted to plain text by a short script this session wrote (tags removed, nothing summarised). Read **in part**: the title block and Notices; sections 1.1, 1.5, 3.5.2, 3.8, 3.14.28, 3.19.5, 3.20.2, 3.20.15 to 3.20.20, 3.23.3 to 3.23.6, 3.27.9, 3.27.10, 3.27.23 to 3.27.29, 3.35, 3.50, 3.51, 3.58.6 and 5 displayed whole; the opening paragraphs of 3.19.3, 3.19.33, 3.27.8 and 3.49.15; and every line of the whole document that matched searches for `redact`, `sensitive`, `false positive`, `feedback`, `dispute`, `disposition`, `triage`, `deprecat`, `polic`, `custom`, `additional propert`. The rest of the 7,615 text lines was not read. |
| S2 | `sarif-2.1/schema/sarif-schema-2.1.0.json` | Parsed with `jq`; the definitions named below were printed. Not read as a whole. |
| S3 | `LICENSE.md` (whole) and `README.md` (first 80 lines) at the repository root | Opened directly. |
| S4 | `sarif-2.2/prose/share/sarif-v2.2-draft.md` and `sarif-2.2/schema/sarif.json` | **In part**: the title block (first 60 lines), the first 28 lines of section 4.2, sections 5.35.1 to 5.35.3 and 5.35.7, the first paragraphs of Annex A, and lines matching `redactable`. The schema was searched for one word only. |
| S5 | `sarif-2.1/register/iana/sarif-media-type.txt` | First 60 lines. |

### Which edition this is

S1 is headed "Committee Specification (2.1.0)", dated "07 July 2019"; the last row of its revision history is revision 32, 2019/07/07. Its status paragraph still reads "This Working Draft (WD) has been produced by one or more TC Members". It is the edition kept in the committee's repository, **not** the published OASIS Standard and **not** the later errata. S4's title block names what 2.2 supersedes as "Version 2.1.0 Plus Errata 01 ... 28 August 2023. OASIS Standard incorporating Approved Errata". Neither of those later 2.1.0 editions could be opened. So: every 2.1.0 statement below is true of the July 2019 committee specification; whether the errata changed any of the cited sections is not known to this session. One indirect check: for the suppression `status` property and the list of redactable properties, the 2.2 draft (which descends from the errata edition) reads the same as S1 in the lines compared.

The repository holds two copies of the 2.1.0 schema that differ (`diff` reported 165 differing lines; the first of them are the JSON Schema draft named, an added `$id`, and spelling fixes in descriptions). S2 is the copy under `schema/`. The differences were not read through.

## 1. Redaction

**The rule (S1 §3.5.2 "Redactable strings", read whole).** "Certain string-valued properties in this specification ... might contain sensitive information that a SARIF producer or a SARIF post-processor might choose to redact. We describe these properties as 'redactable.' The description of every redactable property will state that it is redactable." And: a producer or post-processor that redacts "SHALL replace the sensitive information with a string whose value is an element of theRun.redactionTokens (§3.14.28)".

**How it is marked (S1 §3.14.28, read whole; the section heading is misspelled "redactionsToken", the property is `redactionTokens`).**
- If any redactable property in the run has been redacted, the run "SHALL contain a property named redactionTokens whose value is an array of zero or more unique ... strings any of which can be used to replace redacted text. If no text in theRun has been redacted, redactionTokens SHALL be absent."
- A single token "SHOULD be the string "[REDACTED]""; further tokens "SHOULD be of the form "[REDACTED-n]"". Other "readily identifiable strings" are allowed.
- "NOTE 2: Redaction tokens have no special meaning in properties not specified as 'redactable.'"
- So the mark is the token inside the value plus the token list on the run. There is no flag per property, and nothing read records who redacted or what kind of thing was removed.

**Which properties are redactable.** A search of the whole of S1 for `redact` found these seven and no others:

| Property | Section | Requirement level of the property itself |
|---|---|---|
| `invocation.commandLine` | §3.20.2 | MAY |
| `invocation.machine` | §3.20.15 | MAY |
| `invocation.account` | §3.20.16 | MAY |
| `invocation.environmentVariables` (names and values; "A distinct redaction token ... SHALL be used for each redacted property name") | §3.20.20 | MAY |
| `versionControlDetails.revisionId` | §3.23.4 | SHOULD |
| `versionControlDetails.branch` | §3.23.5 | MAY |
| `versionControlDetails.revisionTag` | §3.23.6 | MAY |

**What follows for a returned record.** By the same search, the following are not described as redactable: `result.message`, code snippets, artifact URIs, `versionControlDetails.repositoryUri` (§3.23.3, a SHALL property when the object is present), and `suppression.justification`. Under NOTE 2 a token placed in any of them has no defined meaning. The specification's other devices for keeping detail out, as far as read, are: leaving optional properties out (all seven above are optional), and `uriBaseId`, which "avoids the persistence of absolute path names in the log file" (S1 §3.4.4 note). S5, the media-type registration, says of machine-revealing properties that "The specification allows such properties to be omitted or 'redacted'", and warns that SARIF files "can embed the contents of the programming artifacts ... that were analyzed". Nothing read offers a way to scrub free text.

The earlier research called SARIF's tokens "the only scrub-after device read". That stands, with this limit added: the device covers run and revision metadata only, not the finding.

## 2. Suppression

**What it is (S1 §3.35.1, §3.27.23, read whole).** "A suppression object describes a request to suppress a result"; `result.suppressions` is an array of them, "each of which describes a request to 'suppress' a result (that is, to exclude it from result lists, bug counts, etc.)". NOTE 1 gives the purpose: "compliance scenarios, where teams must show an auditor that they have looked at all results that corporate policy requires, and either fixed them or explicitly decided not to fix them."

**What it records (S1 §3.35.2 to §3.35.6, read whole; S2 `definitions.suppression` agrees on names, enumerations and that only `kind` is required).**

| Property | Required | Values and meaning, as written |
|---|---|---|
| `kind` | SHALL | `"inSource"`: "The result is suppressed by a syntactic construct offered by the programming language." `"external"`: "The result is suppressed in an external, persistent store." |
| `status` | MAY | `"accepted"`: "The suppression is accepted." `"underReview"`: "The engineering team is discussing the result to decide if they will suppress it." `"rejected"`: "The engineering team decided not to suppress the result." |
| `justification` | MAY | "a user-supplied string that explains why the result was suppressed". The section warns it "might contain undesirable content. Therefore, SARIF consumers SHOULD exercise appropriate caution when displaying, sharing, or publishing this information." |
| `location` | MAY | Where the suppression is kept: a source construct, a "sidecar file" ("might even be another SARIF file"), or "the URI of a query" on a database. |
| `guid` | MAY | An identifier, for example to link to a result management system. |
| `properties` | MAY | The property bag (section 4 below). |

**Rules on the array (S1 §3.27.23).** Absent or null means "suppression information is not available"; an empty array means not suppressed; "The suppressions values for all result objects in theRun SHALL be either all null or all non-null." With a non-empty array a consumer "SHALL examine the status properties".

**Looked for and not found in the sections read.**
- A default for `status` when it is absent, and a rule saying which mix of statuses makes a result count as suppressed. §3.35.3 and S2 give neither.
- Any property for who made or approved the suppression, or when. The six properties above are the whole object in S2.
- Any enumerated reason. In 2.1.0 the reason is free text only.

**The 2.2 draft (S4, a "Committee Specification Draft 01" dated 09 October 2026, not a standard).** Its change list says: "`suppression` object: added `"justificationType"` property". Section 5.35.7 gives five values: `FixDeferred`, `NotForRelease`, `RiskAccepted`, `ToolNoise`, `VulnerabilityNotFeasible`. Of `ToolNoise` it says it "filters a result because it comprises a false positive. The primary responder to this class of suppression is a tool vendor". A search of the 2.2 schema file in the same commit for `justificationType` found nothing, so at this commit the property is in the draft's prose and not in its schema.

## 3. `kind` and `level`

**`result.kind` (S1 §3.27.9, read whole).** Optional; "If kind is absent, it SHALL default to "fail"."

| Value | Meaning, as written |
|---|---|
| `pass` | "The rule specified by ruleId ..., ruleIndex ..., and/or rule ... was evaluated, and no problem was found." |
| `open` | "The specified rule was evaluated, and the tool concluded that there was insufficient information to decide whether a problem exists." NOTE 1 ties it to proof-based tools that can neither prove nor disprove a violation. |
| `informational` | "The specified rule was evaluated and produced a purely informational result that does not indicate the presence of a problem." |
| `notApplicable` | "The rule specified by ruleId was not evaluated, because it does not apply to the analysis target." |
| `review` | "The result requires review by a human user to decide if it represents a problem." NOTE 2: for "tools that are unable to check for certain conditions, but that wish to bring to the user's attention the possibility that there might be a problem". |
| `fail` | "The result represents a problem whose severity is specified by the level property". |

**`result.level` (S1 §3.27.10, read whole).**

| Value | Meaning, as written |
|---|---|
| `warning` | "The rule specified by ruleId was evaluated and a problem was found." |
| `error` | "... a serious problem was found." |
| `note` | "... a minor problem or an opportunity to improve the code was found." |
| `none` | "The concept of 'severity' does not apply to this result because the kind property ... has a value other than "fail"." |

**How the two bind.** "If level has any value other than "none" and kind is present, then kind SHALL have the value "fail"" (§3.27.9). "If kind ... has any value other than "fail", then if level is absent, it SHALL default to "none", and if it is present, it SHALL have the value "none"" (§3.27.10). When kind is `fail` and level is absent, level comes from the rule's configuration override for that invocation, then the rule's `defaultConfiguration.level`, then `"warning"`. S2 states only `"default": "warning"` for `result.level`; the conditional default is in the prose alone.

**Related, read whole.** `result.rank` (§3.27.25) "is only meaningful if kind ... has the value "fail"". `reportingConfiguration.level` (§3.50.3) uses the same four strings and defaults to `"warning"`. `notification.level` (§3.58.6) reuses the strings with different meanings (about the tool's own run, not a finding): `error` is "A serious problem was found. The condition encountered by the tool resulted in the analysis being halted or caused the results to be incorrect or incomplete", and `none` is "a trace notification".

**Bearing on this map (the session's reading, not the specification's words).** Earlier research found that a repository alone decides 7 of 20 kernel questions. The specification gives three standard outcomes other than pass and fail for the remainder: `notApplicable` (not evaluated, does not apply), `open` (evaluated, not enough information) and `review` (a person must decide). Which of them fits "needs a host record" was not decided here and is not said by the text.

## 4. Where a tool may add its own properties

**The general rule (S1 §3.8.1, read whole).** "In addition to those properties that are explicitly documented, every object defined in this specification MAY contain a property named properties whose value is a property bag. This allows SARIF producers to include information about each object that is not explicitly specified in the SARIF format." In a bag: names are "hierarchical strings"; their components "SHOULD be camelCase strings"; values "MAY be of any JSON type".

**What the schema enforces (S2).** The root object and 51 of the 52 definitions have `"additionalProperties": false`. The one exception is `propertyBag`, with `"additionalProperties": true`. Every definition other than `propertyBag` has a `properties` property. So a tool-made property anywhere outside a bag fails schema validation. A sentence in the prose forbidding such properties outright was searched for (`additional propert`, `not explicitly specified`, `unknown propert`) and not found; the prohibition as read is the schema's.

**Other places the text gives a tool its own names or values (sections read as listed under S1).**
- `tags` inside any property bag (§3.8.2.1), with the advice that "taxonomies SHOULD be used rather than tags when labeling a result or a rule", "Even when defining a custom classification system used within an engineering team".
- A **custom taxonomy** (§3.19.3): "A tool can also define its own classification". §3.19.33 NOTE covers "a party other than the tool vendor" defining "a custom taxonomy to categorize the rules defined by a specific tool". A result is placed in taxa by `result.taxa` (§3.27.8); a rule is related to taxa by `reportingDescriptor.relationships` (§3.49.15, first paragraph only; §3.53 on the relationship kinds was not read).
- `reportingConfiguration.parameters`, a property bag for "configuration information that is specific to that descriptor" (§3.50.5).
- A **policy** (§3.19.5): a component in `run.policies` whose rules "MAY alter rule properties such as level ..., and MAY enable or disable rules", for a rule set defined by another component.

## 5. Terms of use

**The specification's own notice (S1 Notices, read whole).** "Copyright © OASIS Open 2019. All Rights Reserved." Then: "This document and translations of it may be copied and furnished to others, and derivative works that comment on or otherwise explain it or assist in its implementation may be prepared, copied, published, and distributed, in whole or in part, without restriction of any kind, provided that the above copyright notice and this section are included on all such copies and derivative works. However, this document itself may not be modified in any way ... except as needed for the purpose of developing any document or deliverable produced by an OASIS Technical Committee ... or as required to translate it". "The limited permissions granted above are perpetual and will not be revoked". The document is provided "AS IS" with all warranties disclaimed, including "ANY WARRANTY THAT THE USE OF THE INFORMATION HEREIN WILL NOT INFRINGE ANY OWNERSHIP RIGHTS".

**Patents (S1 §1.1, read whole).** The work "is being developed under the RF on RAND Terms Mode of the OASIS IPR Policy", and for "whether any patents have been disclosed that may be essential to implementing this specification, and any offers of patent licensing terms" the reader is sent to the committee's IPR page. S4 Annex A.2 repeats both the copyright wording and the mode for the 2.2 draft.

**The repository (S3).** `LICENSE.md`: content "is governed by the OASIS policies, including the Intellectual Property Rights (IPR) Policy ... and the Technical Committee's choice of IPR Mode (viz, RF on RAND Terms Mode)". The README distinguishes this kind of repository from OASIS Open Repositories "used for development of open source licensed content", and says its content is "visible and freely available for all to use, subject to applicable OASIS policies". So the repository carries no open-source licence such as MIT or Apache; the schema files are under the same OASIS terms as the prose.

**Trademarks (S1 §1.5, read whole).** Six marks of other parties are listed. "SARIF" is not among them.

**What this does and does not establish.** Read directly: writing and reading files in the format, and publishing a document that explains or helps implement the specification, are within the copyright notice; the specification text and, by the repository's licence file, its schemas are not offered under an open-source licence and the document may not be modified. **Not established:** what "RF on RAND Terms Mode" obliges of patent holders and offers to implementers who are not OASIS members, and whether any patent has been declared against SARIF. Both live in the OASIS IPR Policy and the committee's IPR page, neither of which could be opened. No statement read asks an implementer for a fee, a registration or a signed licence; that is an absence in the parts read, not a finding that none exists. This is a reading of the text, not legal advice.

## 6. Can the owner's verdict on the rule be carried?

**The earlier finding.** The research on existing audits wrote that SARIF "has no field for 'the owner rejected this finding as a wrong rule' ...; that would go in `properties`", from the schema alone.

**Confirmed for 2.1.0, from the prose.** In the sections read, every standard field that records a person's decision is about one result or about how a rule is configured, and none means "this rule is wrong":
- A suppression is a request to exclude a result (§3.35.1). Its `status` values describe the fate of the suppression request, not of the rule; `"rejected"` means the team "decided not to suppress the result" (§3.35.3), which is the opposite of an owner rejecting a finding.
- "false positive" is a defined term: "result which an end user decides does not actually represent a problem" (S1 §1.2). It is again about a result. The term is used in §3.27.11 and in an example under §3.49.4; no property carries it.
- `reportingConfiguration.enabled` (§3.50.2) says "whether the condition ... was checked for during the scan"; an override or a policy can turn a rule off or change its level (§3.51, §3.19.5). These record the treatment, with no reason.
- Whole-document searches for `false positive`, `feedback`, `dispute`, `disposition` and `triage` found no other candidate.

**It can be carried without breaking the format. Three routes, in order of how much standard meaning they have. None was tried.**

1. **A property bag** (§3.8.1): on the result, on the suppression, or on the rule's `reportingDescriptor`. Valid against the schema by construction. No consumer will understand it without being told; the meaning is whatever the handbook defines.
2. **A custom taxonomy** (§3.19.3, §3.19.33 NOTE, §3.27.8): a component, which a party other than the tool author may define, with taxa such as an "owner disputes the rule" category, referenced from `result.taxa`. This is the route the specification itself recommends over tags for a team's own classification, and it gives each category an id and a description. Whether a taxon can be attached to a rule in someone else's component without a result was not established, since §3.53 was not read.
3. **A suppression with free-text `justification`** (§3.35), kind `external`. Standard fields, but it asserts something the owner may not mean: that the result should leave lists and counts. NOTE 2 of §3.35.1 says environments typically "do not expose suppressed results to the user". For a record whose purpose is to count such verdicts as field evidence, that default works against it. It also binds the whole run: suppressions must be all null or all non-null.

**A correction to add to the earlier finding.** The 2.2 draft's `justificationType: ToolNoise` (section 2 above) is a standard, enumerated way to say "false positive, and the tool vendor should respond". It is the nearest thing to the verdict in any SARIF text read. Three limits: it is a committee draft dated 09 October 2026, not 2.1.0; it was not found in the draft's schema at this commit; and it is still attached to one result's suppression, not to the rule.

**Not answered by the specification.** Who is entitled to record the verdict, and how a reader tells the owner's entry from the audited session's: a suppression has no author field (section 2), and a property bag has none unless one is defined.

## Looked for and not found

- A redactable property on `result`, `message`, `region`, `artifactLocation` or `suppression` (search of all of S1 for `redact`).
- A default for `suppression.status`, and a rule mapping statuses to "suppressed".
- An author or time on a suppression.
- A field meaning "the rule is wrong" or "the owner disputes the rule" in 2.1.0.
- A prose sentence forbidding properties outside property bags (the schema forbids them).
- An open-source licence on the specification or its schemas.
- "SARIF" in the specification's own trademark list.

## Not read, or not verified

- **The published OASIS Standard for 2.1.0 and "2.1.0 Plus Errata 01" (28 August 2023).** `https://docs.oasis-open.org/sarif/sarif/v2.1.0/os/sarif-v2.1.0-os.html` and `https://docs.oasis-open.org/sarif/sarif/v2.1.0/errata01/os/sarif-v2.1.0-errata01-os-complete.html`: `curl` got a 403 from the session's proxy, and the fetch tool's permission request went unanswered. Whether the errata changed any section cited here is unknown.
- **The OASIS IPR Policy** (`https://www.oasis-open.org/policies-guidelines/ipr/`) and **the SARIF committee's IPR declarations page** (`https://www.oasis-open.org/committees/sarif/ipr.php`): refused the same way, or not attempted after the first refusals. A web search limited to `oasis-open.org` returned page titles only, no text.
- Most of S1: only the sections listed under "How sources were read" were read. In particular §3.53 (relationship kinds), §3.48 (result provenance), §3.15 and §4 beyond its first lines (external property files), and Appendices B to K.
- The `.docx` and `.pdf` copies of the 2.1.0 specification in the repository, and whether they match the `.htm`.
- The differences between the two 2.1.0 schema copies beyond the first few.
- Most of the 2.2 draft (11,338 lines; parts listed under S4), and the 2.2 schema beyond one search.
- How any consumer (GitHub code scanning, a viewer, a linter) treats `kind`, `suppressions`, redaction tokens or property bags. The specification was the subject; no implementation was read for this ticket.
