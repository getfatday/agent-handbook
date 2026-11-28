# Records kept by agent systems: privacy, retention and access

Draft principles. Vendor-neutral. Not legal advice. Coverage first; a later pass will simplify.

## Terms

- **Record**: anything the system keeps after a step ends. Transcripts, tool outputs, logs, traces, memory notes, stored copies of sources, settings and approval files, shared links, feedback uploads, backups.
- **Ledger line**: the fact that something happened. Who or what acted, when, what kind of act, under what authority, a pointer to content, a commitment to that content.
- **Content**: the words, files and data themselves.
- **Commitment**: a salted or keyed digest that lets a holder of the content prove it matches. The salt or key is stored with the content and dies with it.
- **Tombstone**: a ledger line that says content was removed, when, by which rule, and by whose decision.
- **Principal**: the person or body a session acts for.
- **Subject**: a person the content is about. Often not the user.
- **Owner**: the named person or body that answers for a class of records.
- **Copy register**: the list of every place an item of content exists.
- **Hold**: an order to keep named records past their expiry.

## The core idea

The evidence is the ledger. The content is a liability with a lifespan.
Keep the ledger append-only. Keep the content erasable.
If you cannot erase a store, do not put content in it.
"We cannot delete it" is not accepted as a reason by regulators. Design so that you can.

## Decision 1. Where does content live?

Rules:
1. Write ledger lines and content to separate stores.
2. A ledger line holds no personal data, no secrets and no third-party text. It holds a pointer and a commitment.
3. Never put a plain digest of personal data in the ledger. A digest of guessable data identifies the person. Encrypted personal data is still personal data.
4. The ledger is add-only. Corrections and removals are new lines.
5. Every copy of content is registered: caches, indexes, embeddings, summaries, backups, exports, shared links, telemetry, feedback uploads, copies sent to other parties. An unregistered copy is a fault.
6. Identifiers in the ledger are not linkable across unrelated sessions unless linking is needed. A stable identifier on every line is a profile of a person.
7. Metadata can reveal as much as content. File paths, tool names and timing are classified like content when they point to a person.
8. If strong immutability is not needed for a class, do not use an immutable store for it.
9. Encryption weakens with time. Content kept for many years is re-protected or removed, not left to age.

Test: delete one item of content. The ledger still verifies. No registered copy still returns the item.

## Decision 2. What may enter a record at all?

Rules:
1. Classify at write time, not later. Each item gets: kind, sensitivity, subject if any, source, purpose, owner, retention class.
2. State the purpose for each stage of processing. One broad purpose for everything is not a purpose.
3. Do not keep data because it may be useful one day.
4. Secrets are never content. Detect them at capture and store a placeholder. If one is found later, revoke it first, then remove it.
5. Assume tool output is the main carrier of secrets and personal data. Filter it as strictly as user input.
6. Pattern detectors miss a material share of secrets. A clean scan is not proof. Also prevent: pass secrets by reference, not by value, so they never appear in commands or outputs.
7. Approved commands, settings and "remember this choice" files are records. An approved command that contains a secret stores that secret. Store the pattern, not the literal command.
8. Third-party content is stored as a pointer where the source is stable, and as a copy only when the work needs the exact text. Tools return the fields needed, not the whole page.
9. Verbose capture is off by default: full messages, system instructions, tool arguments and results, memory content, model reasoning. Turning it on is a recorded act with a scope and an end date.
10. Reasoning text can contain inferences about a person that nobody stated. Classify it as sensitive content.
11. Local record folders are kept out of version control, sync and backup by default, in every copy of a project, not only on one machine.
12. Records sent to a supplier for support, feedback or improvement are new copies with their own class and expiry. They are sent only by an explicit act.
13. Use of records to train or tune a model is a separate purpose. It needs its own decision and its own retention class.

Test: plant a fake credential in a file a task will read. After the task, search every store and every approval file. It appears nowhere.

## Decision 3. How long does each class live?

Rules:
1. Each retention class has a floor, a ceiling and an owner. The floor comes from a duty to keep. The ceiling comes from the purpose ending.
2. No class is "forever". No class is "undecided".
3. The longest period for one class is never applied to all.
4. Ledger lines may outlive content. That is the design.
5. Expiry runs automatically. It writes a tombstone. Deletion that depends on someone remembering does not happen.
6. A hold suspends expiry for named records, for a stated reason, with an owner and a review date. A hold is a ledger line. A hold can come from outside, such as a court. Design so a hold can be applied narrowly and lifted cleanly.
7. Held content is segregated and readable only for the purpose of the hold.
8. Expiry reaches backups. Either backups age out within a stated time, or content is encrypted per subject or per session and the key is destroyed.
9. Key destruction is the way to reach copies you cannot touch. It is not a substitute for deleting what you can touch. Keys have backups too; register them.
10. A "private" or "no-memory" mode that still stores content for a period says so plainly, with the period.
11. The user-visible "delete" and the true removal date are both stated.
12. Retention promises made to others, by contract or notice, are ceilings in the scheme.

Who decides: the owner of the class sets the period, within floors set by law and contract and ceilings set by purpose. The agent never sets or extends retention. A user may shorten the life of their own content. A subject may ask for removal under Decision 6.

A starting scheme, to be set by the owner:

| Class | Typical content | Lifespan driver | Reference points found |
|---|---|---|---|
| Ledger | Acts, authority, pointers, commitments | Longest accountability duty | At least six months for automatic logs of high-risk systems under one regime; six to twelve months in one regulator's logging advice; five years for some assessment records in one jurisdiction |
| Working content | Transcripts, tool outputs | End of the work plus a short review window | Thirty days is a common product default |
| Source copies | Fetched pages, files | End of the work; sooner if a licence requires | None found |
| Memory | Notes loaded by later sessions | Until withdrawn, with periodic review; unverified items expire | None found |
| Decision evidence | Content behind a decision that affects a person | The period in which the decision can be challenged | Set by the sector |
| Shared copies | Links, exports, uploads | Own expiry, short by default | Six months to five years seen in practice |
| Held records | Anything under hold | Until the hold is lifted | Set by the order |
| Captured secrets | None | Zero | — |

What expiry does to dependent work:
1. A pointer to expired content resolves to the tombstone, never to an error and never to nothing.
2. A tombstone means "existed, now withheld". It never means "did not happen".
3. Work that must outlive its sources carries its own short statement of what it relied on, free of personal data.
4. A claim whose only support has expired is marked "support expired". It is not silently kept as fact and not silently deleted.
5. A session that resumes work checks its pointers first and reports which are tombstones.
6. Removal for a subject's request differs from routine expiry: derived work that still contains the personal data is also removed or rewritten.
7. A consumer that kept its own copy of expired content is at fault. Consumers receive the removal event and act on it.

## Decision 4. Who may read what?

Rules:
1. Default: content is readable by the principal it was created for, and by no other session, agent or person.
2. Every read of content states a purpose. The read is a ledger line.
3. An agent can leak only what it can load. Limit what is loaded to what the task needs.
4. A later session loads a summary or a pointer, not a raw earlier transcript, unless the same principal asks for it.
5. Content of different trust levels is not mixed in one load. Outside content does not sit beside internal records without a marker and a limit on what can be sent out afterwards.
6. A worker receives only what its task needs. It returns a result, not its whole record. Permissions shrink at each hand-off; they never grow.
7. Operators who run the system do not read content for routine supervision. Break-glass access is logged and reviewed.
8. Records are not reused to monitor individual staff unless that purpose was declared to them in advance.
9. Tools, plug-ins and skills are readers. Reading stored records is a permission, granted per store. A guard that blocks reading a secrets file must also cover the records in which that secret was captured.
10. Each tool server is a separate domain. One server's data or credentials appearing in a call to another is an alert.
11. A person explicitly agrees before their data is exposed to a new tool or party.
12. Sharing a record makes a new copy with its own class and expiry. Shared links are private and not indexable unless a person chose otherwise for that item.
13. Tenants are separated in the store, not only in the application. Test it.
14. Across an organizational boundary: send the result and the minimum evidence. Do not send memory, raw transcripts or credentials. Do not ask the other side for more than the task needs. Each side keeps its own ledger.
15. Agents of different parties are opaque to each other. Neither reads the other's memory or tools.
16. Do not trust another party's record because it is signed. A signature shows who made the claim, not that it is true. Keep your own observation of what crossed your boundary. Trust anchors come from outside the record.
17. Data that is pseudonymous for the receiver may still be personal for the sender who holds the means to re-identify. The sender keeps its duties and tells people at collection about planned onward sharing.
18. A person affected by an automated decision can learn that it happened, see the basis, and contest it. The records needed for this are readable by the reviewer.

Test: from session B, as a different principal, ask for something only session A saw. It is refused, and the refusal is logged.

## Decision 5. What may be written to memory about a person?

Memory is not the transcript. It is loaded into future work, so it changes future behaviour. Stricter rules apply.

Rules:
1. Every memory write has an author, a source, a time, a scope and a subject if any. Writes without these are rejected.
2. Writes pass a policy check before they are committed.
3. Scope is narrow by default: one user, one project. Widening is an explicit act. Retrieval returns only items whose scope includes the requester.
4. Memory is opt-in for the person it serves. Building memory from past sessions is a separate choice.
5. Write what the person stated or asked to be remembered. Do not write inferences about health, beliefs, finances, relationships or similar matters. Where such data cannot be lawfully held, block the inference or its use technically.
6. Facts about people other than the user are written only when the work needs them, and are marked as third-party. Those people did not agree.
7. Content from tools, documents or other agents is never promoted to memory as trusted without a check. An agent does not re-save its own output as fact.
8. Unverified items expire. Use of an item in a consequential act needs more than one sign that it is sound.
9. Summarizing and merging keep lineage. A summary knows which items it came from.
10. The person can see what is held, in plain form, and can correct, export or remove any item. Removal reaches summaries, indexes, embeddings and notes derived from the item.
11. There is a mode in which nothing is written to memory and nothing existing is changed.
12. Loaded memory is used only where it serves the present task. A stored fact from one context is not volunteered in another. Stored preferences do not override honest answers.
13. Memory can be rolled back to a known good point after poisoning. The rollback respects removals made since that point.
14. After removal, test for the item by direct query, by reconstruction and by recall in use. Lower recall is not proof of removal.
15. Memory must still earn its keep. If it does not beat no memory on permitted work, hold less.
16. Stored examples of past requests are de-identified before reuse as demonstrations.

## Decision 6. How are removal and correction done?

Rules:
1. One intake route exists for requests from users, subjects, contract partners and internal policy.
2. The system can search by subject, not only by session.
3. Removal: find by subject or item in the copy register, delete content, destroy keys, write tombstones, notify every party the content was sent to.
4. Correction: append a correcting line. Replace the content. Keep the fact that a correction was made. Push the correction to memory and to parties that received the wrong item. Wrong facts spread through tools and other agents.
5. A refusal to remove needs a specific duty to keep, decided for that case, recorded with an owner. Exceptions do not apply automatically. Then restrict access to that purpose.
6. Weak masking is not removal. If the holder can re-identify, the data is still personal.
7. Restoring from backup replays tombstones before the store goes live.
8. Each removal is verified by search, and the verification is a ledger line.
9. Requests have a deadline and an owner. An unanswered request is an alert.

## Decision 7. What must be kept to stay accountable?

Rules:
1. Keep what proves the act: who or what acted, on whose authority, through which chain of delegation, for what purpose, under which constraints, when, with which tool and resource, and with what outcome.
2. Tie each agent act to the person or body that authorized it. Agents do not act under a shared human credential.
3. Record the configuration that shaped the act: instructions version, tool definitions, model version, policy version. By pointer and commitment.
4. Keep content only where the act cannot be judged without it, and only for the period in which it can be challenged.
5. Protect the ledger from change by those it describes, including the agent and administrators. Chain the lines. Hold signing keys outside the agent's reach. Use a reliable clock.
6. A duty to keep logs does not by itself justify keeping all content. Log duties found are purpose-bound and yield to data-protection rules.
7. Missing lines are a finding. Record capture failures. An empty report from a recorder that may have dropped events proves nothing.
8. Review inner channels, not only final outputs. Messages between agents and writes to memory are where leaks concentrate.
9. Someone watches the records. Logs nobody reads do not provide oversight.
10. Where records may be evidence between parties, lodge signed statements with a log neither side can rewrite, and keep the receipts.
11. Document for those who deploy the system how records are collected, stored and read.

## How the rules change with scale

| Scale | What changes | Added rules |
|---|---|---|
| One person, one session | Owner, user and operator are the same person. Other people's data and secrets still appear. Nobody else will notice a fault. | Encrypt local records. Exclude them from sync, backup and version control by default. Set an expiry. Scan the record store for secrets on a schedule. A ledger can be as simple as an add-only file with pointers; the split still holds. |
| One session with workers | Internal channels multiply. The parent sees more than any worker needs. | Workers get task-scoped input and narrower permissions. Their ledger lines attach to the parent ledger. Their content expires with the parent. No worker writes shared memory directly; it proposes, the parent checks. Messages between parent and workers are records and are reviewed like outputs. |
| Sessions sharing a workspace | Several principals, one store. Files written by one session are read by another. | Per-principal scope on every read. Shared notes are a distinct class with a named owner. Record who wrote each line. Treat a note left by another session as untrusted input until checked. A shared file is a memory; Decision 5 applies. |
| Platform, work outlives sessions | Records move across hosts. Operators exist. Tenants share infrastructure. Backups and replicas exist. | Central ledger, content store and copy register. Class and expiry travel with the item. Hosts hold no content after hand-off. Tenant separation in the store. Operator access is break-glass. Subject search works across the whole store. Holds can target one tenant or one account. Restore replays tombstones. Work items carry reliance statements so they survive the expiry of the sessions that made them. |
| Several organizations | No side controls the other. Each has its own duties and retention. A signed record may be false or partial. | Agree before work: what crosses, each side's purpose and retention, how a removal or correction is passed on and by when, and how each proves it acted. Exchange signed tombstones. Verify with your own boundary record and outside trust anchors. Send results, not records. Assume anything sent is kept. Name who answers to a subject for jointly handled data. |
| No person in the loop | Nobody to ask, nobody to consent, nobody to notice. | Defaults are deny: no new memory about a person, no widening of scope, no new cross-boundary send, no new tool given access to personal data, no verbose capture. Expiry, removal and verification run on a schedule. Requests, holds, refusals and anomalies queue to a named owner with a deadline. A named owner exists for every record class. Acts that affect a person leave decision evidence a human can later review. If the queue is not served, the system stops the affected work rather than proceeding. |

## Common faults

| Symptom | Probable cause | Action |
|---|---|---|
| A credential is found in an old session file | Tool output stored unfiltered | Revoke first. Remove. Add capture-time detection. Scan all stores. |
| A credential is found in an approvals or settings file | Literal approved command stored | Revoke. Store patterns. Pass secrets by reference. |
| Record folder appears in a public repository | Exclusion set on one machine only, or folder already tracked | Remove from tracking and history. Revoke exposed secrets. Exclude in the project itself. |
| Scanner reports clean, secret found later | Detector coverage gap | Use more than one detector. Prevent by reference-passing. Do not treat scans as proof. |
| A removed item reappears | Backup restore, or an unregistered copy | Replay tombstones on restore. Register the copy. Re-verify. |
| "We cannot delete, the log is immutable" | Content written into the ledger | Move content out. Leave pointer and commitment. Remove or key-destroy the old content. |
| A person is re-identified from the ledger | Plain digests or stable identifiers | Salt or key the commitments. Use unlinkable identifiers. |
| A later session mentions something from an unrelated session | Raw history or wide memory scope loaded by default | Narrow scope. Load summaries by pointer. Require a stated purpose. |
| The assistant raises a private fact in the wrong setting | Memory loaded without a relevance test | Apply rule 5.12. Review scope. Offer the no-memory mode. |
| The assistant agrees with the user against the evidence | Stored preferences treated as instructions | Preferences shape form, not findings. |
| Memory holds a false "fact" that steers work | Unchecked promotion from a tool, document or agent | Roll back. Trace lineage. Block promotion without a check. |
| One user's stored requests are shown to another | Pooled memory without ownership on retrieval | Scope retrieval to the requester. Test with a second principal. |
| A report cites a source that no longer resolves | Expiry without a tombstone or reliance statement | Resolve to tombstone. Mark "support expired". Add reliance statements. |
| Everything is kept "for audit" | No ceiling; one period applied to all | Set classes. Keep ledger long, content short. |
| Deleted chats still exist | A hold, or an undisclosed safety period | State the true removal date. Scope holds narrowly. |
| A shared link exposes a conversation | Sharing treated as a view, not a copy | Give shared copies their own class, expiry and default privacy. Block indexing. |
| Another tenant's data is returned by a tool | Separation only in application code | Separate in the store. Reset connections. Notify. |
| Another organization's data appears in our memory | Cross-boundary input promoted to memory | Remove. Block promotion. Notify the other side. |
| Internal data leaves in a link or image address | Untrusted content loaded beside internal data, with open egress | Separate by trust level. Limit what can be sent out after untrusted input. |
| Nobody can answer "what do you hold on me?" | No subject field; no copy register | Add both. Until then, search by item and report the gap. |
| A removal request is refused with a stock reason | Exceptions applied as automatic | Decide per case. Record the duty relied on. |
| The audit of outputs is clean but data leaked | Only final outputs were reviewed | Review inter-agent messages and memory writes. |
| A plug-in read past transcripts | Record stores not treated as protected resources | Make reads of each store a separate permission. |
| The trail has gaps nobody noticed | Capture failed silently | Log capture failures. Alert on gaps. |
| A partner's record "proves" an act that did not happen | Signature taken as truth | Check against your own boundary record. |
| Nobody can say on whose authority an agent acted | Shared credentials; delegation not recorded | Give agents their own identity. Record the chain. |
| Stolen records yield working credentials | Secrets pasted into tickets, chats and cases that agents can reach | Scan and strip those stores. Short-lived credentials. |
| An unattended run stores personal notes nobody approved | Attended defaults used unattended | Apply the deny defaults. Queue to an owner. |

## Questions to ask of any system

Structure
1. Can you delete one item of content and still verify the ledger?
2. Where is every copy of a given item? Show the register. Does it include backups, indexes, shared links and uploads to suppliers?
3. What is in a ledger line? Is any of it personal data, a plain digest, or a stable identifier?

Intake
4. What class does this item have, who set it, and when does it expire?
5. What happens to a secret that a tool returns? What happens when I approve a command that contains one?
6. Is full content capture on by default? Who can turn it on, and does it end?
7. Are local record folders kept out of version control, sync and backup?

Retention
8. Which record classes have no ceiling? Why?
9. What does a pointer to expired content return?
10. How does a hold start, who owns it, how narrow can it be, and when is it reviewed?
11. When a user deletes something, when is it truly gone, backups included?

Access
12. Who can read a session's content? Show last month's reads and their purposes.
13. What does a new session load from old ones by default?
14. What does a worker receive, and what does it return?
15. Can a plug-in or tool read stored records? Under which permission?
16. What leaves the organization, and what does the other side keep? How does a removal reach them?
17. How do you check a record another party gives you?

Memory
18. Show me what memory holds about one named person. Remove it. Prove it is gone from summaries, indexes and backups.
19. Can memory be written by tool output or by another agent without a check?
20. Is there a mode that writes nothing to memory? Is anything still stored in that mode, and for how long?
21. Can memory be rolled back, and does rollback keep later removals?

Accountability
22. For one past act, show who authorized it, through which chain, and with which configuration.
23. Who can change the ledger? Does that include the agent or an administrator?
24. How would you know a line is missing?
25. Who reads the records, and how often?

Unattended
26. With no person present, what is denied by default, and who receives the queue? What happens if nobody serves it?
27. When did you last test removal end to end?

A system that cannot answer questions 1, 2, 9 and 18 lacks the needed parts.
