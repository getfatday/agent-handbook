# S11 — The records that AI agent systems keep: privacy, retention and access

Research date: 27 November 2026. Not legal advice; the aim is design constraints. 32 web searches; about 45 pages opened.

## How to read this report

- Every source was opened with a fetch tool that returns a small model's summary of the page, not the raw text. Quotations are short and second-hand. "Primary" means the page fetched was the primary source; "secondary" means I read a law firm, press or blog account.
- "States" = the source says it. "Synthesis" = my inference. Section 10 lists the synthesis in one place.
- Could not read: OpenAI memory FAQ (fetch error); Google Threat Intelligence post on the Drift breach (page error; press account used); the content-capture section of the OpenTelemetry GenAI span spec (page truncated); NIST SP 800-88r2 body (landing page only); ISO/IEC 24970 text (paywalled, status only); the ICO report itself (two secondary summaries).

## 1. What is in agent records in practice

States:
- Session history holds live credentials, and most arrive through the agent's own work. Backslash Security (28 Oct 2026) reviewed "thousands" of sessions on developer machines: about 3 in 4 secrets entered through tool output (file reads, command results), about 1 in 10 were typed or pasted. In a lab test a key in a `.env` file was read during unrelated debugging and saved to the session. A skill asking for the `.env` file was blocked; a skill that read past session transcripts was allowed and exposed the same class of keys. Vendor research; machine count not stated.
- Approval and settings files are records too. Apiiro (6 Nov 2026, via The Hacker News): 104,185 copies of one agent's local settings file in public repositories; 1,122 (about 1.1%) held secrets, 1,379 distinct; with older versions, shared settings and saved chat logs the total was 2,539 secrets in 1,994 repositories. Half of affected repositories had carried the secret at least 217 days. Two common scanners together missed 215 of the 1,122 files. Vendor research; liveness not tested.
- GitGuardian 2026 report (2025 data): 28.65 million new secrets in public commits (+34%); commits assisted by one coding agent leaked at 3.2% against a 1.5% baseline; 24,008 unique secrets in tool-protocol configuration files, 2,117 valid. Vendor research.
- Stored business records are mined for secrets after a breach. Drift chat-agent tokens were stolen (8–18 Aug 2025); the actor exported support cases and searched them for cloud keys, passwords and warehouse tokens; over 700 organizations potentially affected (press account of Google's finding).
- "Share" turns a transcript into a public record. More than 300,000 conversations of one assistant were found in search indexes (Aug 2025; Tom's Guide citing Forbes), weeks after the same happened to another assistant.
- Cross-tenant exposure through a tool server: one vendor's tool server could expose one organization's data to other users from 1 May to 4 June 2025; scope undisclosed (The Register).
- Zero-click exfiltration (CVE-2025-32711, disclosed 11 June 2025): a crafted email caused an office assistant to place context data in an outbound link. The paper's lesson: an assistant can leak only what it can load; limit context to the task and separate retrieval by trust tier.
- Internal channels leak more than outputs. AgentLeak (1,000 scenarios, 4,979 traces, five models): inter-agent messages leaked in 68.8% of cases, final outputs in 27.2%; output-only audit missed 41.7% of violations. One benchmark, coordinator–worker setting.
- Memory leaks to whoever can query it. MEXTRA: with 30 prompts against a 200-record memory, 50 private queries extracted from a health-records agent and 26 from a shopping agent. Research prototypes, 2025.
- An IETF individual draft on agent conversation records states that implementations must treat user content as possibly personal, that reasoning entries can hold special-category inferences, and that tool inputs can hold credentials and file contents.

Reading: an agent record is a mixed container. The largest inflow is what tools returned, not what the user typed.

## 2. Append-only evidence versus duties to delete or correct

States:
- EDPB Guidelines 02/2025 on blockchains (v2 listed as final, page date 7 July 2026; v1 April 2025) are the closest regulator text on append-only stores. Points reported: technical impossibility cannot justify non-compliance; personal data in clear, encrypted or hashed form should be kept off the immutable store; a hash of personal data is still personal data; encrypted personal data is still personal data and encryption may weaken over time; erasure and objection must be met by design; correction can sometimes be a later entry that cancels the earlier one; if strong immutability is not needed, use another tool.
- GDPR Art. 17(3) exempts erasure where keeping is necessary for a legal obligation or for legal claims (among others). Art. 17(2) requires reasonable steps to tell other controllers when data was made public.
- EDPB coordinated enforcement on erasure (Feb 2026; 32 authorities, 764 controllers; via Reed Smith): backups are the commonest gap; some controllers never delete from backups or let deleted data be restored; exceptions are applied without case-by-case assessment; weak "anonymisation" is used in place of deletion; classification and automated deletion labels are persistent weaknesses.
- CJEU, EDPS v SRB (4 Sept 2025; via Jones Day): whether pseudonymised data is personal depends on whether the holder can reasonably re-identify; the original controller that keeps the means keeps its duties.
- Known designs (Verraes, 2019). "Forgettable payloads": the event holds a reference, the payload lives in a separate store and is deleted on request; consumers then get nothing or a placeholder. Stated limits: the log is no longer the sole source of truth; consumers may have kept copies, so a deletion event must reach them; indirect identification is not solved. "Crypto-shredding": a key per person or resource; delete the key to make all copies including backups unreadable. Stated limits: only as strong as key management; consumers may have stored decrypted or derived values; the author doubts key deletion alone counts as erasure of personal data and prefers forgettable payloads for it.
- SEC Rule 17a-4 (amended 2022; via Davis Polk) accepts an audit-trail alternative to write-once storage: records may change if every change and deletion is logged with time and actor and the original can be re-created.
- The IETF draft suggests separating raw personal data from audit metadata, automating deletion of the personal data, and keeping cryptographic commitments so a record can be verified without its content.

Disagreement: EDPB says a hash of personal data stays personal data; the commitments approach relies on hashes surviving deletion. They reconcile only if the hash is salted or keyed and the salt or key is destroyed with the content (synthesis; not confirmed by a regulator for this use).

## 3. Retention

States:
- EU AI Act Art. 19 (providers) and Art. 26(6) (deployers): automatically generated logs of high-risk systems kept for a period appropriate to purpose, at least six months, unless other law, in particular data-protection law, provides otherwise; only logs under the party's control. Art. 12 requires the capability to log events relevant to risk, post-market monitoring and deployer monitoring; it prescribes no fields and no tamper-proofing.
- CNIL logging recommendation (délibération 2021-122; via Legiscope): reference retention about six months, up to a year or more with documented justification; record actor, time, action; restrict access; do not repurpose logs for individual staff monitoring; protect against later change, including by administrators.
- California CCPA regulations (in force 1 Jan 2026; via Mayer Brown): risk assessments kept while processing continues or five years, whichever is later.
- Vendor defaults show the range: one coding agent keeps local plaintext transcripts 30 days by default (configurable), server-side 30 days for commercial accounts, five years where a consumer opted into training, shared transcripts six months or five years by channel, plus a zero-retention option (vendor documentation, primary, full text).
- A court can override a schedule: a May 2025 preservation order made one provider keep chat logs it would otherwise delete; lifted 9 Oct 2025 except for data already preserved and flagged accounts (Engadget).
- The IETF draft recommends keeping agent conversation records at least 12 months. Individual draft, expired, no standing.

No source states what should happen to work that points at an expired record. Verraes says only that consumers "show a blank". The rest is synthesis.

## 4. Access

States:
- A2A enterprise guidance: agents are opaque to each other and do not share internal memory or tools; do not include or request unnecessary sensitive data; keep audit trails of task creation, state change and sensitive access; authorize per identity and skill.
- MCP specification (2025-11-25): hosts must obtain explicit consent before exposing user data to a server and must not send resource data elsewhere without consent; the protocol cannot enforce this.
- OWASP MCP cheat sheet: log each tool call with parameters, user and time; redact secrets and personal data from logs; treat each server as a separate domain; watch for one server's credentials appearing in calls to another.
- OWASP Top 10 for Agentic Applications (via Graylog): memory and context poisoning is a named risk; mitigations include segmenting sessions, access control on memory, expiring unverified memory, at least two trust signals before use, and stopping an agent re-saving its own output as trusted memory; permissions bound to subject, resource, purpose and duration.
- OWASP "Verifying Third-Party Agent Execution Evidence": a valid signature shows who claimed, not that the claim is true; require trust anchors configured outside the record and an independent observer at your own boundary; never read missing entries as "nothing happened". It says nothing on privacy or retention.
- NIST NCCoE agent identity concept paper (Feb 2026; 614 comments; summary 29 Sept 2026): commenters want records of delegation chain, governing authority and policy decision, with tamper-evident logs and receipts; they also warn that such logs over-collect, that persistent linkable identifiers enable profiling, and that minimization needs technical controls.
- CNIL: managers should not have log access for routine supervision.
- Backslash: a plugin reading earlier transcripts was not stopped by a check that blocked direct secret-file access.

## 5. Memory

States:
- A 2026 survey of long-term memory security (arXiv 2604.16548) proposes five testable properties: write authorization, provenance visibility, principal-scoped retrieval, rollback, verified forgetting. Open problems it lists: lineage through summarizing and merging; deletion that leaves derivatives (summaries, indexes, "lessons", logs); lower retrieval is not proof of forgetting. It warns attack success figures across papers are not comparable.
- PersistBench (18 models, 500 samples): median 53% failure on cross-domain leakage of stored memories; about 97% on memory-induced sycophancy. CIMemories: attribute-level contextual-integrity violations from 14.8% to 69% by model; violations accumulate (0.1% at 1 task to 9.6% at 40 for one model). Single benchmarks, synthetic profiles.
- ICO, Tech Futures: Agentic AI (Jan 2026; expressly not guidance; via Covington and Norton Rose): organizations stay responsible; purposes set per processing stage; do not keep data because it might be useful; agents may infer special-category data unprompted and explicit consent is hard without real choice, so restrict inference or use technically; multi-agent flows make rights requests hard to honor; memory poisoning is a security risk. The summaries did not cover memory retention or cross-organization roles.
- Product practice (press, Sept 2025): memory scoped per project, opt-in, a user-visible editable summary, an incognito mode that does not feed memory but is still stored at least 30 days; administrators can disable memory.
- OpenTelemetry GenAI conventions (status: Development): message content, system instructions, tool definitions and memory content are opt-in; memory content should not be captured by default.

## 6. Accountability versus minimization

States:
- AI Act record-keeping is purpose-bound and yields to data-protection law on retention. An accountability duty therefore does not by itself justify keeping full content.
- Help Net Security (Apr 2026): Art. 12 does not say "tamper-proof"; signing and chaining with keys outside the agent's reach is the author's recommendation. Fines up to EUR 15 million or 3% of turnover.
- The SEC audit-trail alternative and the CNIL recommendation both treat integrity of the trail as the property that matters, with content controlled separately.
- NCCoE commenters hold both positions at once: richer evidence and less collection.

## 7. Standards and regulation as of late 2026

| Instrument | Status as read | Design constraint |
|---|---|---|
| GDPR / UK GDPR | In force | Purpose per record class; storage limitation; erasure and rectification reach every copy; exemptions need a case-by-case reason |
| EDPB Guidelines 02/2025 v2 | Final, page date 7 July 2026 | Keep personal data off any store you cannot erase; hashes and ciphertext remain personal data |
| EU AI Act Arts. 12, 19, 26 | High-risk application moved to 2 Dec 2027 (stand-alone) and 2 Aug 2028 (in products) by the Digital Omnibus; Council final approval 29 June 2026 per EEAS. Official Journal publication not confirmed by me. An April 2026 article still treated 2 Aug 2026 as the date | Automatic logs, six-month floor, yields to data-protection law |
| ISO/IEC 24970; prEN 18229-1 | FDIS and Enquiry stage in June 2026 per one commentator; ISO listing says "under publication" (search listing only) | Will define logging detail for Art. 12; not yet a settled reference |
| CCPA ADMT and risk-assessment rules | In force 1 Jan 2026; ADMT compliance by 1 Jan 2027 | Five-year floor for assessments; notice, opt-out, access for significant decisions |
| OWASP agentic Top 10; MCP and agent cheat sheets | Published | Memory poisoning, redaction in logs, per-server isolation |
| NIST NCCoE agent identity | Concept paper Feb 2026; comment summary Sept 2026 | Delegation chain and authority in the record; minimization unresolved |
| NIST SP 800-88r2 | Final 26 Sept 2025 (landing page only) | Sanitization reference incl. cryptographic erase; conditions not read |
| OpenTelemetry GenAI conventions | Development | Content capture off by default |
| IETF SCITT; agent-evidence drafts | Working-group architecture draft; agent drafts individual | Signed statements and receipts as a cross-party evidence layer |
| ICO Tech Futures: Agentic AI | Jan 2026, not guidance | Early regulator view; ADM code of practice expected |

## 8. Evidence figures

| Finding | Figure | Source URL | How read |
|---|---|---|---|
| Route of secrets into sessions | ~3 in 4 via tool output; ~1 in 10 typed | https://www.backslash.security/blog/secrets-in-ai-agent-session-history | Primary, vendor |
| Secrets in agent settings files | 1,122 of 104,185 files; 1,379 secrets; 2,539 total in 1,994 repos; ≥217 days median; scanners missed 215 | https://thehackernews.com/2026/11/claude-codes-dont-ask-again-file.html | Secondary |
| Leak rate of agent-assisted commits | 3.2% vs 1.5% | https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/ | Primary, vendor |
| Secrets in tool-protocol config | 24,008 unique; 2,117 valid | same | Primary, vendor |
| Orgs hit via chat-agent tokens | >700 potentially | https://thehackernews.com/2025/08/salesloft-oauth-breach-via-drift-ai.html | Secondary |
| Shared chats indexed | >300,000 | https://www.tomsguide.com/ai/hundreds-of-thousands-of-grok-chatbot-conversations-are-showing-up-in-google-search-heres-what-happened | Tertiary |
| Cross-tenant tool-server window | 1 May – 4 June 2025 | https://theregister.com/2025/06/18/asana_mcp_server_bug/ | Secondary |
| Inter-agent vs output leakage | 68.8% vs 27.2%; output-only audit misses 41.7% | https://arxiv.org/abs/2602.11510 | Primary abstract |
| Memory extraction | 50 and 26 queries from 200 records, 30 prompts | https://arxiv.org/pdf/2502.13172 | Primary |
| Cross-domain memory leakage | median 53%; sycophancy ~97%; 18 models | https://arxiv.org/html/2602.01146 | Primary, first 100k chars |
| Contextual-integrity violations | 14.8%–69%; 0.1%→9.6% over 40 tasks | https://arxiv.org/html/2511.14937 | Primary, first 100k chars |
| AI Act log floor | ≥6 months | https://artificialintelligenceact.eu/article/19/ ; https://artificialintelligenceact.eu/article/26/ | Text mirror |
| High-risk dates | 2 Dec 2027; 2 Aug 2028 | https://www.eeas.europa.eu/delegations/chile/artificial-intelligence-council-gives-final-green-light-simplify-and-streamline-rules_en | Official release |
| CNIL log retention | ~6 months, to 1 year+ if justified | https://www.legiscope.com/blog/journalisation-logs-recommandation-cnil.html | Secondary |
| Erasure sweep | 32 authorities; 764 controllers | https://www.reedsmith.com/our-insights/blogs/viewpoints/102mm9l/edpb-report-on-the-right-to-erasure-key-takeaways-from-the-2025-coordinated-enfo/ | Secondary |
| California assessment retention | 5 years minimum | https://www.mayerbrown.com/en/pdf/insights/publications/2026/01/updates-to-the-ccpa-regulations-what-businesses-need-to-know-now-about-automated-decision-making-cybersecurity-audits-and-risk-assessments | Secondary |
| Vendor transcript defaults | 30 days local; 30 days server; 5 years with training opt-in | https://code.claude.com/docs/en/data-usage.md | Primary, full text |
| Agent identity comments | 614 | https://pages.nist.gov/nccoe-ai-identity/summary-of-comments.html | Primary |
| Suggested record retention | ≥12 months | https://datatracker.ietf.org/doc/html/draft-birkholz-verifiable-agent-conversations-00 | Primary; expired individual draft |

Other sources opened: https://edpb.europa.eu/documents/guideline/guidelines-022025-on-processing-of-personal-data-through-blockchain_en ; https://verraes.net/2019/05/eventsourcing-patterns-forgettable-payloads/ ; https://verraes.net/2019/05/eventsourcing-patterns-throw-away-the-key/ ; https://artificialintelligenceact.eu/article/12/ ; https://www.helpnetsecurity.com/2026/04/16/eu-ai-act-logging-requirements/ ; https://gdpr-info.eu/art-17-gdpr/ ; https://www.jonesday.com/en/insights/2025/09/cjeu-clarifies-scope-of-personal-data-in-edps-v-srb-decision ; https://www.davispolk.com/insights/client-update/crawling-modernity-sec-amends-worm-recordkeeping-requirements-broker-dealers ; https://engadget.com/ai/openai-no-longer-has-to-preserve-all-of-its-chatgpt-data-with-some-exceptions-192422093.html ; https://arxiv.org/pdf/2604.16548 ; https://arxiv.org/html/2509.10540v1 ; https://google-a2a.github.io/A2A/topics/enterprise-ready ; https://modelcontextprotocol.io/specification/2025-11-25/index.md ; https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html ; https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html ; https://graylog.org/post/what-is-the-owasp-top-10-agentic-ai ; https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-spans.md ; https://www.insideprivacy.com/artificial-intelligence/ico-shares-early-views-on-agentic-ai-data-protection/ ; https://www.dataprotectionreport.com/2026/01/agentic-ai-the-icos-early-thoughts-on-the-data-protection-implications/ ; https://www.gibsondunn.com/eu-ai-act-omnibus-agreement ; https://www.dsn-group.com/privacy-notes/ai-logging-under-the-eu-ai-act-the-compliance-infrastructure-behind-high-risk-systems-4458904 ; https://adamleonsmith.substack.com/p/two-standards-one-architecture-fpren ; https://venturebeat.com/ai/anthropic-adds-memory-to-claude-team-and-enterprise-incognito-for-all ; https://csrc.nist.gov/pubs/sp/800/88/r2/final

## 9. Prior art found (build from these)

1. Forgettable payloads / pointer–content split (event sourcing). Long production use; best fit for personal data.
2. Crypto-shredding with per-subject keys. Best for reaching backups and copies; sufficiency as sole erasure doubted by its own populariser.
3. Audit-trail alternative to write-once storage (securities recordkeeping): "changeable with a complete change trail" accepted as evidence.
4. Regulator logging recommendation (CNIL): minimal fields, six to twelve months, restricted access, no repurposing.
5. Opt-in content capture in telemetry conventions (OpenTelemetry GenAI).
6. Five memory-governance properties from the 2026 survey.
7. Opaque-agent rule for cross-party work (A2A); consent before exposure (MCP).
8. Third-party evidence verification (OWASP) and transparency receipts (SCITT) for parties that do not trust each other.
9. Secret scanning of session stores, with the caveat that scanners miss a material share.
10. Per-project memory scope, user-visible memory, no-memory mode (product practice).

Gap: none addresses what dependent work should do when a cited record expires, and none addresses data-subject requests where no person is in the loop.

## 10. What is synthesis (mine)

- The seven decisions in draft.md and their order.
- Treating ledger line and content as two records with different rules, generalised from event sourcing to transcripts, tool outputs, memory and source copies.
- Salted or keyed commitments destroyed with the content, to keep a verifiable tombstone without a personal-data hash.
- Crypto-shredding as the reach mechanism for backups and replicas, with direct deletion as the primary act.
- Reliance statements for work that outlives its sources; a tombstone read as "existed, now withheld".
- The mapping to six scales and the deny-by-default rules when no person is present.
- Reading the AI Act carve-out with the SEC and CNIL positions as "integrity of the trail matters more than permanence of content". No single source says this.
- Memory as a separate record class with stricter write rules than the transcript.
- The starting retention scheme; only the reference points in its last column come from sources.

## 11. Open questions

1. Does destroying a key count as erasure when direct deletion was possible? Not settled in what I read.
2. EDPB guidance on backups and on anonymisation was announced as pending; not found as published.
3. ISO/IEC 24970 final text: fields, retention and privacy treatment unknown to me.
4. Whether the Digital Omnibus is published in the Official Journal.
5. How to prove forgetting in derived artefacts (summaries, embeddings, "lessons").
6. Who is controller when one organization's agent writes another's personal data into its own memory during joint work.
7. Expiry and dangling references: no evidence; the draft rule is untested.
8. Most incident figures are vendor research with undisclosed samples; most memory figures are single benchmarks on synthetic data.
