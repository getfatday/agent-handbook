# Grading risk and closing the door: a pattern for actions taken by AI agents without a person in the loop

Status: draft. Vendor-neutral. No product, company or author names.
Built from how mature fields (software delivery, security, trading, payments, communications, aviation, medicine, process safety, decision theory, research on trust in automation) actually grade actions and bound loss.

Each rule carries a mark:
- [S] sourced: stated by a standard, rule, incident report or study read in this research pass.
- [A] assembled: joined from two or more sourced parts; the join is ours.
- [Y] synthesis: our own reasoning. No field states it in this form.

This is a design pattern. It is not legal, financial or medical advice.

---

## 0. The pattern in one page

1. Do not ask "can this be undone?". Ask "what is left over if it goes wrong, how large can that be, how fast would we know, and how fast can we close it?" [A]
2. The phrase "one-way door" in its original use means a decision that is both consequential and irreversible or nearly so. The same source says most decisions are not like that, and that using the heavy process on light decisions causes slowness and too little experiment. A blanket rule that sends every "irreversible" act to a person is the fault the original text warns about. [S]
3. Every act leaves one or more of five kinds of residue: lost state, disclosed information, another party's reliance, spent time or money, changed belief. Each kind has its own closing move. None is closed by "undo". [A]
4. Safeguards form an ordered stack. Removing the hazard and hard limits come first. Automatic checks and stops come next. A person's approval is a late and weak layer. Correction and compensation come last. [S for the order within each field; A for the general form]
5. Loss is accepted before the act, in a stated amount, by a named owner, for a stated period. When the amount is spent, the actor stops or shrinks without a new decision. [S]
6. Authority grows with a record of the same kind of act and is cut fast after a failure. A clean record can justify freedom only for failures that would have shown up in that record. For rare and severe failures, a record proves little; only bounds do. [A]
7. Every act that puts something out has a plan to close the door: trigger, owner, time limit, what it restores, what it cannot restore, and when it was last tested. An untested plan is counted as no plan. [A]
8. A person is reached for when the residue is large, unbounded, borne by someone who did not agree, and not closable in time; or when the act is new and no limit exists yet. In all other cases the person's attention is better spent on setting limits and reading the record. [Y]

---

## 1. Dimensions

Built from what the fields measure. For each: what it is, how it is measured, and whether the candidate was confirmed, split or rejected.

### 1.1 Worst-case size — confirmed [S]
- What: the largest loss the act can cause, not the expected one.
- How measured: severity classes (process safety grades the consequence, then sets the needed risk reduction in powers of ten); money thresholds (trading rules require orders to be blocked above pre-set credit or capital thresholds); incident severity scales; counts of people or records affected.
- Note: mean-based measures fail here. A value-at-risk number was changed by a new model in one documented case and the reported risk fell sharply while the real position grew to a loss of over six billion. Grade by worst case and by position size, not only by a model's estimate. [S]

### 1.2 Bounded in advance — confirmed, and separate from size [S]
- What: whether a hard cap exists outside the actor that makes the worst case finite and known.
- How measured: yes or no, and the cap value. Examples: maximum order value, maximum order volume, maximum messages per period, position limits; a canary's share of traffic; a per-claim reimbursement cap; a consumer liability cap.
- A bounded act can be granted with far less ceremony than an unbounded one of the same typical size. [A]

### 1.3 Reversibility — split into three [A]
The fields do not use one "reversible" flag. They use:
- a) Restore time: how long to return to the prior state. Measured (time to restore service; the best software teams report under one hour, the weakest one week to one month).
- b) Restore completeness: what the restore cannot bring back. Stated per act (a restore from a six-hour-old copy loses six hours of records).
- c) Sunk share: the part of the cost that cannot be recovered. Investment theory treats irreversibility as exactly this, and shows it creates a real cost of acting now when waiting would bring information. [S]
"Reversible: yes/no" is rejected as a grading variable. [Y]

### 1.4 Time to detect — confirmed [S]
- What: time from the act to someone or something knowing it went wrong.
- How measured: clock time. Trading rules require alerts within five seconds of the event. A mistaken payment of about 894 million was noticed after roughly 15 to 16 hours. Breaches run for months on average (a 2024 industry survey reports a mean lifecycle of 258 days).
- Silent failure is the worst value on this dimension. A backup job failed for an unknown period because its failure emails were themselves rejected. [S]

### 1.5 Exposure window (time to mitigate) — confirmed, and must be compared with time to harm [A]
- What: detect time plus decide time plus the time for the closing move to take effect.
- How measured: clock time, per kind of residue. For a leaked credential, the window ends at revocation.
- Compare with time to harm: a credential placed in a public code repository was used by an attacker within one minute in a controlled test, while a large survey found 90% of exposed credentials still valid five days after the owner was told. The mitigation existed in both cases. It only counted where it was faster than the harm. [S]
- Rule: a mitigation that is slower than the harm is not a mitigation for that harm. [Y]

### 1.6 Rate and repetition — confirmed [S]
- What: whether the act is one act or a stream.
- How measured: acts per unit time; total count before a stop. A regulator's own example: a faulty algorithm with a two-minute detection delay could send about 120,000 orders. A real case: over four million orders in 45 minutes against 212 intended.
- Rule in the sources: rate limits and repeated-execution throttles that disable the actor after a set count, until a named person re-enables it.

### 1.7 Exposed population (blast radius) — added from sources [S]
- What: the share of users, records, counterparties or systems that see the effect.
- How measured: fraction. A 5% canary of a change that fails 20% of requests gives about a 1% overall error rate.
- This is the variable progressive delivery controls. It converts an unbounded act into a bounded one.

### 1.8 Who bears the loss, and did they agree — confirmed [S]
- What: whether the loss falls on the actor's owner, on a party who accepted it by contract, or on a party who did not agree.
- How measured: by an allocation rule, not a number. Payment systems write the allocation down: consumer liability is capped; a merchant bears a chargeback; under one national scheme the sending and receiving firms split a fraud reimbursement equally.
- Rule: loss an owner accepted in advance can be spent by the actor. Loss to a third party cannot be accepted by the actor's owner alone. [A]

### 1.9 Novelty — confirmed [S]
- What: whether this kind of act has been done many times by this actor in this setting.
- How measured: count of prior runs of the same procedure; age of the account or relationship. Service management pre-authorizes a "standard change" only when it is low risk, common and follows a written procedure. Trading rules require predefined limits (instruments, order value and number, positions, venues) when a new algorithm is first deployed. Payment rules give a longer investigation period for accounts in their first 30 days.

### 1.10 Detectability — merged into 1.4, kept as a flag [A]
- The separate question "can failure be observed at all?" is kept as a yes/no flag. Latent faults can lie unseen for years (a code path left in place for seven years before it fired).

### 1.11 Kind of effect — confirmed as a classifier, not a scale [A]
- Incident response standards grade functional impact, data impact and recoverability as separate factors. The fields that deal with state, money, information and belief are different fields with different closing moves. So this dimension selects the mitigation (section 2). It does not rank the act.

### 1.12 Independence of safeguards — added from sources [S]
- What: whether the safeguards that stand between the act and the loss can fail for one shared reason.
- How measured: process safety credits a layer only if it is effective, independent of the cause and of other layers, and auditable. Risk reduction is the product of the layers' failure probabilities only if they are independent.
- A three-person approval in which all three share the same wrong belief is one layer, not three. [S, single case]

### 1.13 Speed of the process against the speed of a person — added from sources [S]
- If failure can unfold faster than a person can respond, the response must be automatic; and if a reliable automatic response is not possible and the cost is unacceptable, the process should not be built. This is stated in the classic paper on automation and repeated in the reasoning for pre-trade controls.

### 1.14 Cost of delay — added from sources [S]
- What: what is lost by not acting or by waiting for approval.
- How measured: lead time, missed value, continued exposure. Large survey research on software teams found approval by an outside body was linked with slower delivery and slower restore, and had no link with fewer failed changes. Critics of strong precaution make the same point: inaction and regulation carry risks of their own, so a rule that counts only the risk of acting is incoherent.
- Waiting has value only when waiting brings information and the option to act does not expire. [S]

### 1.15 Reliability of the actor on this kind of act — added from sources [S]
- How measured: observed success rate on the same task type. A synthesis of 20 studies found automated aids below about 70% reliability were worse than no aid. Trust should be tied to the function, not to the system as a whole.

### Summary table

| Dimension | Unit | Typical source of the number |
|---|---|---|
| Worst-case size | money, people, records, severity class | limit tables, severity scale |
| Bounded in advance | yes/no + cap | enforced limit outside the actor |
| Restore time | minutes to days | measured in drills |
| Restore completeness | list of what is lost | restore test |
| Sunk share | fraction | accounting |
| Time to detect | seconds to months | alert design, measured incidents |
| Exposure window vs time to harm | ratio | drill time vs known attack or spread speed |
| Rate | acts per period, count to stop | throttle setting |
| Exposed population | fraction | staging plan |
| Loss bearer and consent | allocation rule | contract, policy, law |
| Novelty | count of prior same-kind runs | record |
| Observable failure | yes/no | monitoring review |
| Independence of safeguards | shared causes listed | design review |
| Process speed vs human speed | ratio | timing |
| Cost of delay | time, value | measured lead time |
| Actor reliability on this task type | success rate with sample size | record |

---

## 2. Kinds of "cannot be undone" and the closing move for each

| Kind of residue | Why undo fails | Closing moves fields use | What stays open |
|---|---|---|---|
| A. State cannot be restored | data deleted or overwritten; a migration changed its shape | restore from tested copy; roll forward with a fix; keep old and new forms side by side until proven; soft delete with a holding period | whatever was written after the last good copy; anything with no copy |
| B. Information disclosed | a reader or attacker now has it | make the information worthless (rotate, revoke, reissue); contain what it unlocks; notify those affected; monitor for use | information that cannot be changed (a person's private facts, a body measurement, a trade secret); anything already acted on inside the window |
| C. Another party acted on it | they shipped, paid, traded, relied | designed reversal inside a window (dispute, chargeback, recall, clearly-erroneous trade review); contract terms agreed beforehand that require return; compensation | acts outside the window; parties with no duty to return; in one case recipients kept a mistaken payment for two years of litigation |
| D. Time or money spent | sunk | bound beforehand (budget, limit, stage); stop loss; insure; accept as a stated cost | the spent amount itself; lost opportunity |
| E. Belief or trust changed | a first impression formed | fast correction from the same sender, with a coherent replacement account, before repetition; pre-cleared language; embargo or send delay as a designed short window | part of the first impression. Meta-analyses find correction reduces but does not remove the effect; delay and repetition make it worse |
| F. Harm to a person | death or lasting injury | prevention only; then disclosure, care, compensation, root-cause work | the harm |

Notes.
- [S] The windows in row C are designed and numeric: a 30-minute window to ask for review of an erroneous trade; 120 days as the common card dispute window; 60 days to report an error on an account statement; a short send delay of 5 to 30 seconds on some mail systems; message recall that works only inside one organization and only before the message is read.
- [S] Row E: one meta-analysis (8 reports, 6,878 people) found the residual effect of misinformation after a correction was still large. A second (32 studies, 6,527 people) found correction "does not entirely eliminate" the effect, and that correction works better when it is coherent, comes from the original source, and arrives without delay. Research on first impressions finds stated views change quickly while automatic reactions lag; a single highly diagnostic fact, or one that reinterprets the first, can reverse them.
- [A] "Roll forward" is the closing move when restore is impossible or worse than repair. It needs the same plan as rollback: trigger, owner, time limit.
- [Y] What truly has no mitigation: harm to a person; disclosure of information that cannot be made worthless; unique state with no copy; reliance by a party who owes nothing back and is outside any window. For these, only the upper layers of the stack work (remove, substitute, bound, block). These are the true one-way doors. They are a short list.
- [Y] Most acts leave more than one kind. An email with a wrong attachment leaves B and E. A bad release leaves A and E and possibly C. Grade each residue on its own.

---

## 3. The ordered stack of safeguards

### 3.1 The stacks the fields use

Occupational safety, hierarchy of controls [S]. Order: eliminate, substitute, engineering controls, administrative controls, personal protection. Reason given: the upper levels work without significant human action; the lower levels need people to act correctly every time, so they are less reliable.

Process safety, layers of protection [S]. Order: process design, basic control system, alarms with operator action, automatic safety system, physical relief, physical containment, emergency response. A layer counts only if effective, independent and auditable. Typical probability of failure on demand used in teaching material: basic control 0.1; alarm with operator response 0.1; relief device 0.01; manual emergency shutdown 0.4. Automatic safety functions are graded in four integrity levels from 0.1–0.01 down to 0.0001–0.00001. Human error is counted as a cause, not as a layer. The best value a person receives is equal to the weakest automatic layer.

Safety science, the layered-defence model [S]. Each layer has holes that open and move. Loss occurs when holes line up. Holes come from active failures at the sharp end and from latent conditions set long before by designers and managers.

Automated trading rules [S]. Order: test in a separate environment; authorize deployment by a named person; set predefined limits at first deployment; automatic pre-trade blocks (price collars, maximum value, maximum volume, message limits); repeated-execution throttle that disables the strategy; real-time monitoring with alerts within five seconds; kill function that cancels all open orders at once; post-trade reconciliation; annual review signed by senior management. An override of a pre-trade block is allowed for one trade, temporarily, in exceptional cases, verified by the risk function and authorized by a named person. Market-level layers sit outside the firm: pauses and price bands, then review of clearly erroneous trades.

Security incident handling [S]. Order: prevent (least privilege, short-lived access), detect, contain, eradicate, recover. Containment comes before eradication because it stops the spread while the cause is still unknown. Standards say to predefine containment criteria and to let tools contain automatically.

Software delivery [S]. Order: automated tests; staged exposure (canary); automatic comparison against a control group; automatic rollback; error budget as the stop rule; post-incident review. External approval boards are present in many organizations but the large survey evidence found no link to fewer failed changes.

Payments [S]. Order: limits that start low; holds and settlement delay; reserves; dispute and reversal windows; reimbursement with an excess; liability split fixed in advance.

### 3.2 The general form [A]

In order of strength. Reach for a lower layer only when the upper ones cannot carry the risk.

1. Remove. Do not hold the capability. An agent that cannot send externally cannot mis-send.
2. Substitute. Use the form of the act that leaves less residue: draft instead of send; hold instead of pay; staged instead of full; soft delete instead of delete; additive change instead of destructive change.
3. Bound. Hard limits enforced outside the actor: size, rate, scope, population, time, total. The actor cannot raise its own limit.
4. Block automatically before the act. Deterministic checks: recipient on an allow-list, amount under threshold, change touches only declared paths.
5. Stage. Expose a small share first and compare with a control.
6. Detect automatically. An alert with a stated maximum delay, sent by a path that is itself checked.
7. Stop automatically. Kill function, breaker, auto-rollback, throttle that disables and needs a person to re-enable.
8. Person. Approval before, or response after an alert. Count at most one order of magnitude of risk reduction, and only if the person has time, information that shows the amount at stake, independence from the maker, and a low volume of requests. Otherwise count zero.
9. Correct. Roll back, roll forward, rotate, recall, send a correction, ask for review of the transaction.
10. Compensate. Reserve, insurance, reimbursement, apology and remedy.
11. Learn. Review, adjust limits, add a block.

Reasoning for the order [A]: layers 1 to 7 do not depend on a person acting correctly at the moment of risk, which is the stated reason in both safety hierarchies. Layers 9 and 10 act after loss has started. Layer 8 sits between because it is preventive but unreliable.

### 3.3 Measured value of the person layer [S]

- Process safety practice: 0.1 failure probability for alarm plus operator response; 0.4 for a manual emergency stop.
- Hospital drug alerts: clinicians overrode 46% to 96% of alerts across 23 studies.
- Double checking of medicines: a review of 13 studies found insufficient evidence that a second checker reduces errors or harm.
- Surgical time-out: one study estimated the protocol would have prevented 62% of wrong-site cases; inspectors reported 15% to 20% of organizations not doing it consistently.
- Aviation: about 3% of unstable approaches end in the go-around that policy requires.
- Software change boards: no link to change failure rate; negative link to speed and to restore time.
- A three-person approval released about 894 million in error; the warning screen did not state the amount.
- Vigilance research cited in the classic paper: a person cannot keep effective watch on a quiet display for more than about half an hour.

Where sources disagree: process safety still credits a person with a factor of ten. The survey evidence on change boards credits roughly none. The difference is the conditions: one alarm, clear action, enough time, versus a stream of requests with little information. [A]

### 3.4 What a person is for [Y]

- Setting and changing limits. Accepting risk. Re-enabling after an automatic stop. Judging new kinds of act for which no limit exists. Acts whose residue is of the no-mitigation kind.
- Not for: confirming each instance of a bounded, familiar, observable act.

---

## 4. Accepting and spending risk

Rules.
1. Loss is accepted before the act, as a number, for a period. [S] Forms in use: an error budget over a rolling four weeks; position and loss limits; pre-set credit and capital thresholds; a risk appetite statement; a deductible or excess; a reserve.
2. A named owner accepts it. [S] In enterprise risk practice management writes the appetite and the board concurs. In trading rules the chief executive certifies the controls each year. In the published example of an error budget policy, disputes go to one named senior technical officer.
3. The acceptance is written, dated and has a review date. [S]
4. The actor can spend inside the budget without asking. [S] This is the point of a pre-authorized change and of a standing order in medicine. Standing orders for vaccination, which let a nurse or pharmacist act under a written protocol without a doctor's sign-off each time, raised vaccination rates by a median of 24 percentage points across 27 studies.
5. When the budget is spent, the response is fixed in advance and automatic. [S] Example policy: all changes halt except urgent fixes and security fixes until the service is back inside its target. A single incident that uses more than 20% of the budget forces a review with a top-priority action.
6. A staged act draws from the budget in proportion to exposure. [S] Budget drawn ≈ exposed share × failure rate × duration.
7. A breached limit is never raised by the party that breached it, in the moment. [A] In the documented case, all five major limits were breached, the limits were raised, the risk model was changed, and the loss reached at least 6.2 billion. The investigators' recommendation: investigate every large or sustained breach, and investigate any model change that lowers reported risk.
8. The owner of the budget can only accept loss that falls on the owner. [Y] Loss to an outside party needs that party's prior agreement (contract, terms, a scheme rule) or sits outside any budget.
9. Refusing to act also spends something. [S] Count the cost of delay beside the cost of error.

What is custom, not evidence: the size of most budgets and limits. The sources give methods (work back from a tolerable frequency of a given consequence; work back from capital) but the chosen numbers are business judgment. [A]

---

## 5. Earning and losing authority

What the fields do.
- Credit: limits start low and grow. One central-bank study reports accounts for the weakest borrowers starting near 700 and averaging near 2,700 five years later; about 12% of accounts get an increase each year, about 80% started by the lender. Inputs are repayment and use patterns. The method is statistical scoring. [S]
- New accounts in payments: longer hold and investigation periods for the first 30 days; reserves on new sellers. [S]
- New trading algorithms: predefined limits at first deployment. No rule states how they are relaxed. [S]
- New drivers: staged licences cut crashes among the youngest drivers by a median of 15.5% across studies. The review could not tell which component does the work. [S]
- Trainee doctors: five levels of supervision from "watch only" to "act, with review after". Promotion rests on observed performance "usually on multiple occasions". No number is given. It is a supervisor's judgment. [S]
- Change management: a change type becomes "standard" (pre-authorized) after it is shown to be low risk, common and proceduralized. [S]

What the trust research adds. [S]
- Trust should match capability (calibration), track changes in it (resolution) and be tied to the specific function (specificity). Over-trust leads to misuse; under-trust to disuse.
- Trust falls more after a failure than it rises after a success. One experiment: about −3.7 to −5.0 points per failure against +1.2 to +1.9 per success.
- Early failures do lasting damage. An aid that starts reliable and declines is trusted more than one that starts unreliable and improves.
- Failures that are unpredictable cost more trust than larger constant errors.

What statistics can and cannot give. [S for the facts; Y for the rules]
- With zero failures in n independent runs, the 95% upper bound on the failure rate is about 3/n (4.6/n at 99%). So 30 clean runs bound the rate at 10%; 300 at 1%; 3,000 at 0.1%.
- A study of self-driving vehicles concluded that proving safety against rare fatal events by driving alone would take hundreds of millions to hundreds of billions of miles. A track record cannot establish safety against rare severe events in useful time.

Rules.
1. Count runs per kind of act, not per actor. A record at one task does not transfer to another. [A]
2. Use the record to raise limits for failures that are frequent enough to appear in it and cheap enough to have been survived. Use 3/n as the honest bound. [Y]
3. Do not use the record to remove bounds on rare, severe failures. For those, authority comes from limits and independent stops, not from history. [Y]
4. Raise in steps; each step is a new novelty period. [A]
5. Cut at once and by more than one step after a failure. Make the cut automatic (a throttle or freeze) and the restore manual. [A, from trading throttle rules and error budget policy]
6. A failure the actor reported itself and that stayed inside its bounds costs less authority than one found by others or one that broke a bound. [Y; consistent with the finding that errors without bad outcomes are partly forgiven]
7. Keep the actor observable even when it is not being relied on, or its authority cannot be recalibrated. [S]

Plainly: there is no sourced formula that turns "n clean runs" into "limit x". Credit scoring is the only fully statistical scheme found. The rest is custom and judgment with supporting evidence that staged authority works in aggregate. [A]

---

## 6. The plan to close the door

A plan is required for every act that puts something outside the actor's own workspace. It contains:

1. The residue: which of kinds A to F the act can leave.
2. The trigger: the observable condition that starts the plan, and the maximum time to detect it.
3. The first move, by kind: restore or roll forward; rotate or revoke; request reversal; stop spend; send correction; stop and escalate.
4. Contain first: the move that stops spread comes before the move that fixes cause. [S]
5. The owner: who or what executes. If it is automatic, who is told.
6. The time limit: how long the move takes, compared with the time to harm.
7. What it restores and what it cannot. Stated in advance.
8. The window: any external deadline (dispute window, review window, recall-before-read).
9. Dependencies: what the plan needs that the failure may have taken away (access, tools, credentials, the messaging path).
10. Last tested: date and result. Not tested means not counted.
11. The stop: a kill function that the actor cannot disable, with a named person to re-enable.
12. The record: what is written down so a later reader can reconstruct the act.

Evidence that untested plans fail. [S]
- A hosting service had five backup or copy mechanisms. The nightly dump had been failing silently on a version mismatch; the failure emails were rejected; snapshots were not enabled for the database. Recovery came from a copy made by chance six hours earlier, took about 18 hours, and lost about 5,000 projects and 700 user accounts. The stated root cause: the procedure was never tested and had no owner.
- A storage service restart took about four hours because the subsystems had not been fully restarted in years and had grown. The status page depended on the failed service.
- A global network outage was prolonged because the recovery tools and out-of-band access depended on the network that was down. The scenario had never been drilled.
- A trading firm had no written procedure for responding to a major technology incident; 97 automatic warning emails before the market opened were not treated as alerts.
- A designed fallback that is not practised is not taken: about 3% compliance with go-around policy.
- A recall function that works only before the message is read is a plan with a window of unknown length.

---

## 7. How the pattern changes with scale

| Scale | Who accepts loss | Where limits live | What changes |
|---|---|---|---|
| One person, one session | the person | in the session's permissions | The person is the budget owner and the detector. Approval is cheap but still weak for streams. Use limits and substitution so the person sets policy once. |
| A session that starts its own workers | the same person, through the parent | parent grants each worker a subset; a worker never holds more than the parent | Budgets are divided, not copied. The sum of worker limits must not exceed the parent's. Rate adds up across workers. A worker's message is not an approval. |
| Several sessions on a shared workspace | each owner for their share; a workspace owner for shared state | on the shared resource, not in each session | Independence fails: sessions share causes. One session's "reversible" edit can be another's lost state. Needs per-resource locks or ownership, a shared record, and a breaker that any session can trip. |
| A platform dispatching unattended sessions from a queue | the platform operator, by written appetite, plus each task owner | enforced by the platform outside the sessions | No person is the detector. Layers 3 to 7 carry everything. Budgets per task type, per tenant, per period. Automatic freeze when a budget is spent. Novelty is tracked per task type. |
| Several organizations, none controlling the other | each side for its own loss; cross-party loss by prior agreement only | at each boundary; each side checks the other's acts | Reliance by the other party is the main residue. Needs agreed windows for reversal, agreed erroneous-act terms, an agreed stop signal, and no assumption that the other side's checks exist. Each side treats the other's messages as data, not authority. |
| No person present at all | an owner who accepted the budget earlier, in writing | hard limits and automatic stops only | Layer 8 is absent. The grant must be valid without it: only bounded acts; only acts whose plan to close the door is automatic and tested; acts with no-mitigation residue are removed, not approved. The fail-safe state on doubt is "stop and hold", provided holding is itself safe. |

Rules across scales. [Y]
- Authority only narrows as it is passed down.
- A budget is counted once at the level of the party that bears the loss.
- The stop function must be reachable by a party above the actor at every scale.
- The larger the scale, the less the system may rely on a person seeing each act, and the more the person's work moves to limits and records.

---

## 8. Common faults

| Symptom | Probable cause | Action |
|---|---|---|
| Every external act waits for a person; people approve in seconds | blanket rule; person layer used as the only layer | grade by section 1; move familiar bounded acts to pre-authorization; add layers 3–7 |
| Approvals almost never refuse | approver lacks information or independence; volume too high | show the amount and the residue on the approval; cut volume; or drop the approval and add a block |
| Several approvers, same mistake | shared mental model; not independent | replace one approver with a deterministic check of the specific thing they were assumed to check |
| Loss far above any expected size from one fault | no hard bound; rate not limited | add size and rate limits outside the actor; add a throttle that disables |
| Fault ran for hours with alerts firing | alerts not designed as alerts; no owner; alert path not tested | define alert, owner and maximum detect time; test the path |
| Restore failed or was far slower than planned | plan never tested; plan depends on the failed system | schedule restore drills; remove the dependency |
| "Reversible" act turned out not to be | another party relied on it; state written after the snapshot; window closed | list residues per kind before granting; state what restore cannot bring back |
| Credential rotated but damage done | exposure window longer than time to harm | shorten life of credentials; automate revocation; narrow what each credential unlocks |
| Correction sent, impression remains | correction late, vague, or from another sender | pre-clear language; send delay; correct fast, from the same sender, with the replacement fact |
| Limits breached repeatedly without effect | breach leads to a raised limit or a changed model | breach triggers automatic stop; raising a limit needs the budget owner and a record |
| Budget spent, work continues | no fixed consequence | write the consequence in advance; make it automatic |
| Authority granted on a long clean record, then a severe failure | record cannot bound rare events | keep hard bounds on severe outcomes regardless of record |
| Authority never grows; people bypass the system | under-trust; no path from record to limits | publish the step rule; raise limits on evidence |
| Workers together exceed what the parent was allowed | limits copied, not divided | allocate budgets downward; count rate in total |
| Agent in one organization acts on another's instruction | message treated as authority | authority only from the agent's own owner; cross-party acts under agreed terms |
| Stop function could not be used | it depended on the failing system, or nobody was named | independent path; named owner; drill it |
| Risk model shows low risk while exposure grows | model changed or mean-based | grade by worst case and position size; review any model change that lowers reported risk |

---

## 9. Questions to ask of any system

About the act.
1. What residues can it leave (state, disclosed information, reliance, spend, belief, harm to a person)?
2. What is the worst case, and is there a hard cap enforced outside the actor?
3. Is it one act or a stream? What stops the stream, after how many?
4. What share of the population sees it first?
5. Who bears the loss? Did they agree?
6. How many times has this actor done this kind of act here? What does 3/n say?

About time.
7. How would failure be detected, by what, within how long? Can it fail silently?
8. How long does the closing move take? How fast does the harm arrive?
9. Is the process faster than a person? If so, where is the automatic stop?

About the stack.
10. Could the capability be removed or the act substituted with a lower-residue form?
11. Which safeguards share a cause?
12. If a person approves: what do they see, how many per day, how independent are they, and what is their refusal rate?

About acceptance.
13. Who accepted this loss, in what amount, for what period, where is it written?
14. What happens when the budget is spent? Is it automatic?
15. Who may raise a limit? Can the actor?

About the plan.
16. What is the trigger, the owner, the time limit?
17. What does the plan not restore?
18. When was it last tested? What does it depend on?
19. Who can stop the actor, by what path, and who re-enables it?

About authority.
20. What record raises the limits, by what step?
21. What failure cuts them, by how much, automatically?
22. What is the cost of not acting or of waiting?

---

## 10. Worked scenarios

### 10.1 An unattended agent sends a message to an outside party

Residues: B (the content is disclosed), E (a first impression forms), C (the reader may act on it).

Grade.
- Worst case: depends on content. A scheduling note: small. A message that carries private data, a commitment, a price or a legal position: large.
- Bounded: by recipient list, content class and volume.
- Detect: poor by default. Nobody sees a wrong message unless the reader replies.
- Exposure window: recall works only before reading and only inside one system. A correction reduces but does not remove the first impression; it works best fast, from the same sender, with the replacement fact.
- Rate: one message is one act; a mailing is a stream.
- Loss bearer: the reader is a third party who did not agree to be misinformed.

Stack.
1. Remove: the agent has no send capability to addresses outside an allow-list.
2. Substitute: draft for later send; or send from pre-cleared templates where only stated fields vary.
3. Bound: recipients per message, messages per day, no attachments or only from a declared folder, no content from classes marked private.
4. Block: automatic check for disallowed content classes and for commitments (money, dates, legal terms) outside the template.
5. Stage: a send delay (a designed window of seconds to minutes) in which an automatic second check or the owner can cancel. For mailings, send to a small share first.
6. Detect: copy every sent message to a record the owner reads; watch for bounces and replies that signal error.
7. Stop: disable send after any blocked attempt or any correction, until re-enabled.
8. Person: only for a new recipient class, a new template, a commitment, or content of the no-mitigation kind.
9. Correct: pre-written correction form; sent by the same sender; within a stated time.
10. Compensate: if the reader acted on the error, honor or remedy as agreed by the owner.

Plan to close the door: trigger (failed check after send, reader reply, owner flag); first move (correction from same sender; if a secret was disclosed, rotate it first); owner (the agent for the correction, the person for anything involving a commitment); time limit (minutes for rotation, under an hour for correction); cannot restore (the reader has read it; private facts stay disclosed); tested (send a test correction to an internal address on a schedule).

Verdict [Y]: routine templated messages to known recipients run unattended inside limits. Messages carrying information that cannot be made worthless are a true one-way door for that content and are handled by removal and blocking, not by approval. A person is reached for new classes only.

### 10.2 An agent merges and releases a code change with no person

Residues: A (state, if data is changed), C (users and other systems rely on behaviour), E (trust in the service), D (budget).

Grade.
- Worst case: full outage, or data loss if the change alters stored data.
- Bounded: yes if staged; no if released everywhere at once. A security vendor's content update that went to all machines at once crashed them; the fix added staged rings and customer control.
- Detect: seconds to minutes if a canary is compared with a control; unknown otherwise.
- Restore time: minutes for stateless code; not possible by rollback for a destructive data change.
- Rate: one release; but a repeating release pipeline is a stream.
- Novelty: has this kind of change, to this component, been released by this actor before?

Stack.
1. Remove: the agent cannot change the release pipeline, its own limits, access rules or secrets.
2. Substitute: put new behaviour behind a switch that is off; make data changes additive, keep old and new forms until proven, remove the old form in a later separate change.
3. Bound: change classes. Class "standard" (declared paths, tests exist, no data-shape change, no access change) is pre-authorized. Everything else is not.
4. Block: tests, static checks, a check that the diff stays inside declared paths, a check that a tested rollback exists.
5. Stage: small share first, compared with a control at the same time; one canary at a time.
6. Detect: automatic comparison on success rate and latency; maximum detect time stated.
7. Stop: automatic rollback on breach; release freeze when the error budget for the period is spent; the agent's release right disabled after an automatic rollback until re-enabled.
8. Person: for a new change class, a destructive data change, or a change to the safeguards themselves. Evidence says an outside approval board on routine changes adds delay without fewer failures.
9. Correct: roll back; or roll forward with a fix where rollback is impossible.
10. Compensate: service credits under the published terms.
11. Learn: review any single incident that used more than a set share of the budget.

Plan to close the door: trigger (canary breach, budget breach); first move (shift traffic back; switch off); owner (automatic; on-call person told); time limit (minutes); cannot restore (data written in the new shape; requests that failed); tested (rollback exercised on a schedule; restore from backup exercised on a schedule, because a backup that has not been restored is not known to work).

Budget arithmetic: a 5% canary of a change failing 20% of requests costs about 1% of requests for the canary's duration. The owner decides in advance how much of the period's budget canaries may spend.

Verdict [Y]: standard-class changes are released unattended with staging and automatic rollback. Destructive data changes are substituted with additive ones. The agent never edits its own safeguards.

### 10.3 An agent commits money

Residues: D (spent money), C (the payee or counterparty relies and may not return it), possibly B (payment details disclosed).

Grade.
- Worst case: without limits, the whole account, at machine speed. Documented cases: over 460 million lost in 45 minutes from an automated order stream; about 894 million sent in error through a three-person approval, with roughly 500 million not returned for two years.
- Bounded: only by limits enforced outside the agent.
- Detect: real-time if reconciled automatically; next day or later if by statement.
- Exposure window: depends on the rail. Card payments have a designed dispute window (commonly 120 days). Some transfers are final at once. Trades have a 30-minute review window and only for clearly erroneous prices.
- Loss bearer: the owner, if inside an accepted limit. Market loss on an investment is accepted beforehand and is not an error to be undone.
- Rate: critical. A loop is the main hazard.

Stack.
1. Remove: the agent holds no credential that can move money on final, irrevocable rails.
2. Substitute: use rails with a designed reversal; pay into a hold or escrow; place a reservation instead of a purchase; use a funding account that holds only the budget.
3. Bound: per-act limit, per-day limit, total budget, payee allow-list, limit on count of payments per period. The balance of the funding account is the final cap.
4. Block: pre-payment checks for duplicate, for amount against the invoice or order, for payee match, for price against a reference band.
5. Stage: first payment to a new payee is small; larger amounts after it is confirmed.
6. Detect: automatic reconciliation of every payment against intent, with an alert inside a stated time.
7. Stop: throttle that disables payment after a set count or after any failed check; kill function that cancels all open orders and pending payments at once.
8. Person: for a new payee above a threshold, for any final rail, for any amount above the accepted budget, for an override of a block (one act, temporary, recorded, by a named person other than the agent).
9. Correct: dispute or reversal inside the window; recall request; prior contract terms that require return of mistaken payments.
10. Compensate: reserve or insurance sized to the per-period limit; an accepted excess.

Acceptance: the owner writes down the budget, the period, the limits, and the loss they accept (the whole budget, in the worst case). For an investment, the owner accepts the market loss range beforehand and sets a stop rule. The risk measure is the position size and the worst case, not only a model figure.

Plan to close the door: trigger (reconciliation mismatch, limit hit, duplicate); first move (kill function; freeze the funding account); owner (automatic stop; person for recovery); time limit (seconds for the stop; inside the rail's window for the reversal request); cannot restore (final transfers; market moves; payees with no duty to return); tested (kill function and freeze exercised on a schedule with a small live payment).

Verdict [Y]: small, capped, reversible-rail payments to known payees run unattended. Final rails are removed from the agent. The cap is physical (the funded balance), not a rule the agent reads.

---

## 11. What is not settled

- No field offers a formula from track record to limit size, except statistical credit scoring.
- The value of a person's approval ranges from a factor of ten to nothing, by conditions. No source gives a way to predict it for a given design.
- Whether detailed corrections help or harm is unresolved in the research.
- Staged authority works in aggregate (drivers, credit) but which component does the work is unknown.
- The effect on agent systems of any of these numbers is an inference. None of the figures here was measured on AI agents.
