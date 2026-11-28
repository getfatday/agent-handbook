# Trust in an agent system: how it is built, measured and spent without a person in the loop

Draft pattern. Vendor-neutral. No product, company or author names.

Marks used on every rule:
- **[S]** sourced: a published source states it.
- **[A]** assembled: built from two or more sourced parts.
- **[Y]** synthesis: this draft's own reasoning. No source states it.

Figures are kept out of this draft except where a rule needs one. The research summary holds the figures and where they came from.

---

## 1. The core claim

1. A person's approval is one control among several. It is the most expensive control and one of the weakest when it is used often. [S]
2. Put the weight on controls that cannot be skipped. Leave judgment, written instruction and a person's review as the thin last layer. [S]
3. Risk is likelihood of a wrong action multiplied by the size of the damage. Controls on the agent's behavior lower likelihood. Controls on what the agent is able to do lower the size of the damage. Do both. Cap the damage first. [S]
4. Trust is not one setting. It is held per class of action, per agent version, per environment. [A]
5. Trust is earned from a record, has a stated confidence, and is spent each time freedom is widened. It can be lost in one event. [Y]
6. There is no hard answer for the last cases: a severe, unbounded, undetectable action in a new situation. No source shows a way to earn trust for these from a record alone. Change the action until it is no longer that case, or keep an accountable party on it. [A]

---

## 2. Decisions a builder must make

Make each decision once per class of action, not once per system. [Y]

1. **What are the classes of action?** Group actions so that one class has one worst case and one way to check it. [Y]
2. **What is the worst case of each class?** State it as a size, not a word. [A]
3. **Can the worst case be capped by structure?** If yes, cap it and stop asking. [S]
4. **Can the action be checked by a machine before it takes effect?** If yes, build the check and prove it fails on a real past error. [S]
5. **Can the action be played out first without effect?** Replay, dry run, shadow run, simulation. [A]
6. **Can the action be undone, delayed, or released to a few first?** If not, can it be changed so that it can? [A]
7. **Who reviews what the checks cannot hold, and what is that reviewer's own error rate?** [S]
8. **What record widens the freedom of this class, and what event narrows it?** Write both down before the first run. [A]
9. **Who is told, and how fast, when an action was wrong?** [A]
10. **What does the agent do when no one answers?** Default: do not act, park the item, continue other work. [S]

---

## 3. The ladder

Order: strongest first. A rung is stronger when it holds without anyone choosing to obey it. Use the highest rung that can hold the mistake. Use lower rungs only for what is left. [S for the order in code changes; A for the general form]

| # | Rung | What it holds | What it cannot hold | Cost | How it fails | Evidence |
|---|------|---------------|---------------------|------|--------------|----------|
| 1 | **Remove the ability.** No tool, no credential, no route. One owner per piece of state. One supported way per task. | Every mistake in the removed class. | Mistakes inside what is still allowed. | Design work. Less capability. | A second path to the same effect is left open. An allowed route gives more ability than intended. | Sourced as the first choice for code changes. Sourced as the layer "hit when everything probabilistic misses". Measured: an isolation boundary removed most approval prompts in one vendor report. |
| 2 | **Bound the environment.** Isolation, outbound limits, spend limits, rate limits, recipient limits, time limits. | The size of the worst case. | Whether the action inside the bound is right. | Setup. Some tasks blocked. | Config is read before the boundary is up. An allowed destination carries more functions than expected. Home-made parts are the weak ones. | Sourced, with published failures of exactly these kinds. |
| 3 | **Check the form by rule.** Types, schemas, lint, policy rules, block lists, required fields. | Any property that can be stated exactly. | Meaning, tone, truth, fit to intent. | Low per action. Rules must be kept. | Rule passes when the bad thing is present. Rule is disabled or soft-failed. | Sourced. Must be proved against a real past error. |
| 4 | **Check the behavior.** Tests on what users can observe. Run the real thing and read the result back. | Whether the action does what was specified, for the cases covered. | Cases nobody thought of. Wrong specification. | Medium. | Test passes when behavior breaks. A proxy is checked, not the real result. A green exit is taken as proof. | Sourced. |
| 5 | **Play it out without effect.** Replay on past cases, dry run, shadow run beside the current process, simulation of the other party. | Regressions. Disagreement with the known-good process. Some unexpected effects. | Rare events. Anything the stand-in gets wrong. | Medium to high. | The stand-in is not the world. Risky cases are left out of the sample. The current process is itself wrong. | Sourced as practice. One study: about two thirds of failures found by an emulated environment were judged real. Single study. |
| 6 | **Make it recoverable.** Undo, delay before effect, release to a few first, checkpoint, correction path. | The cost of a wrong action after the fact. | Harm done before detection. Effects on people who already acted on it. | Latency. Design work. | Nothing watches during the delay. The undo was never tested. | Sourced as a reason to skip approval for edits that version control can reverse. |
| 7 | **Independent review by a second system.** A monitor or reviewer that did not produce the action, sees the same context, and can block or flag. | Judgment calls at volume. Overreach. Injected instructions. | What it is not shown. A producer that hides intent. Errors it shares with the producer. | Per-action cost. False blocks. | Shares blind spots with the producer when built on the same base. Can be bypassed, delayed or starved of input. Its miss rate is unknown on real traffic. | Measured, vendor-supplied, and independently red-teamed. Miss rates on overreach in the range of one in ten to one in six. |
| 8 | **The agent's own judgment and written instruction.** Rules, skills, the agent choosing to stop and ask. | Judgment calls that cannot be encoded. | Anything, reliably. Nothing fails when it is skipped. | Low to write. High to keep true. | Ignored, forgotten, drifted, contradicted. | Sourced as last among automatic layers. Measured: agents do stop to ask more on harder tasks. |
| 9 | **A person.** | Intent, preference, direction, the exception, the loosening of a gate, accountability. | Volume. Repetition. Detail under time pressure. | Highest. Blocks throughput. | Fatigue. Approves nearly everything. Short review time. | Measured: very high approval rates on prompts. One small study: people were worse than the best machine monitors at spotting sabotage and took over an hour and a half per transcript. |

Rules for using the ladder:

- **L1.** Fix each class of mistake at the highest rung that works. Say why a higher rung did not work. [S]
- **L2.** A written rule with nothing that enforces it is a repeat waiting to happen. Keep a table that pairs each rule with what enforces it. Drop the rule when the mistake can no longer happen. [S]
- **L3.** Prove each check by making it fail on a real past mistake. A check never seen to fail is not evidence. [S]
- **L4.** No single rung is enough. Lower rungs catch what upper rungs let through. State the residual of each rung. [S]
- **L5.** A reviewer must not be the producer. A reviewer built on the same base as the producer shares its blind spots. Prefer a different base, or a different kind of check. [S]
- **L6.** The producer must not be able to change whether or when the reviewer runs. [S]
- **L7.** Detection after the fact (logs, samples, outcome signals) is not a rung. It is the instrument that feeds the earning rules in section 5. Build it first. [Y]
- **L8.** Recoverability is both a rung and a dimension. As a rung it lowers cost. As a dimension it decides how many other rungs are needed. [Y]

### Where the person belongs

A person is used for what only a person can supply. [A]

- Setting intent, direction and the boundaries of the grant. [S]
- Approving the plan, not each step. [S]
- Answering a question the agent chose to raise. [S]
- Signing any change that loosens a gate, raises a limit or adds an exception. Each exception carries a reason and an end date. [S]
- Reading a sample to calibrate the machine graders and monitors. [S]
- Auditing the decision trail after the run. The trail points the reader at what deserves attention. [S]
- Carrying accountability for the class as a whole. [S]

A person is not used as a serial gate on frequent actions. If a person must catch the same mistake on every item, that is the fault to fix. [S]

If a person is used as a gate, measure the gate: override rate and time per review. A very low override rate or very short review time means the gate is not working. [S]

---

## 4. The dimensions

Freedom for a class of action is set from these variables. "Measured" means a published source reports numbers for it. "Asserted" means sources name it without numbers.

| Dimension | Question | Status in sources |
|-----------|----------|-------------------|
| Reversibility | Can the effect be undone, by whom, at what cost? | Named by nearly every source. Measured once as a share of actions (under one percent judged irreversible in one large sample). Mostly asserted. |
| Time and cost to mitigate | How long and how much to put it right? | Asserted. No numbers found. |
| Size of the worst case | What is the largest harm from one action? From a run of them? | Named ("blast radius", "financial impact", "severity"). Rarely measured. |
| Who is affected | The owner only, the organization, an outside party, the public? | Asserted. |
| Detectability and time to detect | Would anyone know? How soon? | Named as a criterion in graded-safeguard policies. Monitor latency is measured in one report. |
| Novelty | Is this situation inside what the record covers? | Named ("outlier or atypical behaviour" as a checkpoint). Not measured. |
| Predictability of the output form | Can a machine state what a right answer looks like? | Central to one line of argument: what can be verified can be automated. Asserted, well argued. |
| Reach of the ability | Read only or write? What accounts, what data, what outside systems? | Used directly in tool risk ratings. Asserted. |
| Rate of action | How many actions before anyone could notice? | Named as a limit to set. Not measured. |
| Value at stake | Money, obligation, reputation. | Asserted. |
| Autonomy level and task complexity | How much does the agent do without anyone? How long is the task? | Measured in usage studies. |
| Capacity of the overseer | Can the overseer actually judge this action? | Sourced as a design rule: match isolation strength to what the overseer can evaluate. |
| Exposure to untrusted input | Does the agent read content an outside party wrote? | Measured in attack success rates. |

Rules:

- **D1.** Score reversibility as a cost and a time, not as yes or no. [Y]
- **D2.** An action that creates an obligation for others is harder to reverse than it looks. A message that is read cannot be unread. [S]
- **D3.** The required rungs rise with the product of worst case, time to detect and cost to mitigate. They fall with predictability of form and with the length of the clean record. [Y]
- **D4.** Novelty resets trust. A record covers only the situations in it. [A]
- **D5.** Rate multiplies everything. A class that is safe at ten actions a day may not be safe at ten thousand. Cap the rate until the record covers the new rate. [Y]

---

## 5. Earning and losing

### What counts as evidence

- **E1.** Count per class of action, per agent version, per environment. A record does not transfer when the model, the instructions, the tools or the inputs change. Re-run the held-out set after any such change. [A]
- **E2.** Count independent situations. Fifty repeats of one template are one observation of the template. [Y]
- **E3.** Report all-of-k success, not at-least-one-of-k. An agent that passes three in four single tries passes all of three tries well under half the time. [S]
- **E4.** Report a profile, not one number: consistency across repeated runs, robustness to faults and rewording, calibration of the agent's own confidence, and severity of failures. Keep severity apart from the average, because an average hides the rare bad case. [S]
- **E5.** Weight outcomes by severity. Count near misses: an error caught by a lower rung is an error. [Y]
- **E6.** State the claim with its bound. With zero failures in n independent observations, the failure rate is below about 3 divided by n at 95 percent confidence. About 300 clean observations support "below one percent". About 3,000 support "below one in a thousand". [standard statistics; applied here as Y]
- **E7.** A clean record cannot prove a rare severe failure is absent in reasonable time. For severe classes, bound the worst case by structure; do not try to earn it by count. [A: sourced for vehicles, applied here]
- **E8.** Accuracy rising does not mean reliability is rising. Measure reliability separately. [S]

### How to measure without reading every item

- **M1. Held-out set.** A fixed set of past cases with known right answers, drawn from real failures. Start with a few dozen. Run on every change. [S]
- **M2. Two kinds of set.** One the agent mostly fails, to show improvement. One it passes near always, to show nothing broke. Move cases from the first to the second as they are solved. [S]
- **M3. Shadow comparison.** Run the agent beside the current process with no ability to act. Compare structured decisions, not wording. Send meaningful disagreements to review, because the current process may be the one that is wrong. Report what was left out of the sample. [S]
- **M4. Sampling.** Review a random sample plus a risk-weighted sample. The sample rate falls as the record grows. It never reaches zero. [A]
- **M5. Outcome feedback.** Use what the world returns: corrections, complaints, reversals, bounces, replies, downstream failures. It is sparse and skewed, so it supports the other measures and does not replace them. [S]
- **M6. Machine grader.** Calibrate it against people on a sample. Give it an "unknown" answer. Grade one dimension per grader. Read transcripts before trusting a score. [S]
- **M7. Monitor error.** Measure the monitor on known-bad cases and on planted cases. Residual risk is about the agent's error rate multiplied by the monitor's miss rate. Published miss rates for overreach are not small. On real traffic the miss rate is usually unknown; say so. [A]
- **M8. Coverage.** Reconcile the count of actions taken with the count of actions reviewed. An unmonitored path is a failure of the monitor. [S]
- **M9. Improvement.** The agent is improving when, on a fixed set and on fresh samples, severity-weighted error falls and consistency rises, across at least two versions, with error bars. [Y]

### Promotion

- **P1.** Every new agent, and every changed agent, starts at the lowest level for each class, whatever its test results. [S as a proposal]
- **P2.** Promote one class at a time, to the next level only. [Y]
- **P3.** Promote only when the record supports a stated bound for that class (E6), no severe failure is open, the monitor's own error is measured, and the fallback has been exercised once. [Y]
- **P4.** Promotion needs a margin above the threshold, held over a whole window. This stops flapping. [S as a proposal]
- **P5.** Promote by release to a few first: a small share of traffic, lowest-risk recipients, then widen. [S]
- **P6.** Before leaving an agent alone on a task: it has been done once under watch, the agent has the same tools and signals a person would use, every stage can prove its work and stop the line, and transcripts have been read and repeated failures turned into checks. [S]

### Demotion

- **X1.** Narrow at once, without waiting for a window, on: any severe failure; any sign of injected instructions; any action outside the grant; any attempt to get round a control; a monitor outage or coverage gap; a change to model, instructions or tools. [A]
- **X2.** Stop the run after a small number of consecutive blocks, or a larger total. Repeated blocks mean the agent is pushing on the control. When no one is there to ask, end the run. [S]
- **X3.** Narrow on drift: rising rejection rate, rising disagreement with the shadow, rising cost or retries, new kinds of input. [S as a proposal]
- **X4.** Demotion is fast and cheap. Promotion is slow. The asymmetry is deliberate. [Y]
- **X5.** Keep one switch that stops all actions of a class without a redeploy. Test it. [S as a proposal]

### Status of the evidence

- Measured: how people in fact widen freedom with experience; approval rates; monitor and classifier error rates; reduction in prompts from isolation; all-of-k reliability; reliability lagging accuracy.
- Proposed only: scored tiers with promotion and demotion thresholds; certificates of autonomy level issued by a third party. No published scheme found with measured outcomes for the promotion rule itself.
- No evidence found: how many observations justify a promotion for a given severity, validated in the field. E6 is arithmetic, not a field result.

---

## 6. What to do at each level of trust

Levels are per class of action. [Y, built on sourced level schemes]

| Level | Agent may | What builds trust at this level without a person |
|-------|-----------|--------------------------------------------------|
| 0. Offline | Nothing live. | Replay on the held-out set. Checks proved against past errors. |
| 1. Shadow | Propose only. Proposals are not delivered. | Agreement with the current process. Rate of forbidden proposals. Variance across repeats. |
| 2. Bounded draft | Produce the real artifact into a holding area. Release is by another party or by rule. | Edit distance between draft and what was released. Check pass rates. Monitor calibrated on these. |
| 3. Bounded act | Act alone inside tight limits: lowest-risk class, capped rate, capped reach, delay before effect, few first. | Outcome feedback. Sampled review. Near-miss count. Fallback exercised. |
| 4. Wide act | Act alone across the class. Limits kept on rate and worst case. | Falling sample rate. Drift watch. Periodic replay. Planted cases for the monitor. |
| 5. Unwatched | Act with audit after the fact only. | Only for classes whose worst case is capped by structure. Coverage reconciliation. Switch tested. |

- **V1.** Level 5 is granted to a class, never to an agent. [Y]
- **V2.** A class whose worst case is not capped does not pass level 3 on record alone. [Y, from E7]

---

## 7. How it changes with scale

| Scale | What changes | Rule |
|-------|--------------|------|
| One person, one session | The person is present and is the cheapest reviewer. The risk is fatigue. | Replace prompts with a boundary. Let reversible work proceed. Review the plan and the result, not each step. [S] |
| A session that starts workers | The parent is now the "person" for the workers. Summaries can hide a stuck or wrong worker. | A worker gets no more ability than the parent. The parent checks side effects, not reports. A worker does not approve its own work. Verification is by a fresh worker that did not write it. [S] |
| Several sessions on one workspace | Actions collide. One session's trust says nothing about another's. | One owner per piece of state. Isolated work areas. Trust is per session and per class. A verdict covers one exact change; a changed item needs a fresh verdict. [S] |
| A platform that dispatches from a queue | No one is there to ask. Volume is high. | No-answer means do not act. End the run after repeated blocks. Reconcile actions with reviews. Promotion and demotion are automatic and logged. Loosening a gate needs a second signature from a party that does not want the result. [A] |
| Several organizations | No side controls the other. The other side's claims about its agent are not evidence. | Treat every inbound message and tool result as untrusted data. Trust rests on what can be verified at the boundary: identity, the stated grant, the record of past exchanges. Each side keeps its own caps and its own log. A third-party statement of autonomy level is a proposal, not yet practice. [A] |
| No person at all | Accountability still sits with someone, later. | Only classes with a capped worst case run. All others are parked. The trail is written for a later reader and marks what needs attention. The stop switch is held by another system that the agent cannot reach. [Y] |

- **G1.** The same ladder applies at every scale. What changes is who fills the last rung and how fast they can answer. [Y]
- **G2.** At every scale, the party that grants freedom must be different from the party that wants it. [A]

---

## 8. The blanket rule

The rule: "an action that cannot be undone always needs a person."

For it:
- It is cheap to state and easy to audit. [Y]
- Confirmation before critical actions has a measured effect in an attended setting. One vendor report: a large cut in the risk from model mistakes. [S]
- Several serious sources still keep it, including one of the sources this pattern is built on, and one government framework that lists sending a communication as irreversible. [S]

Against it:
- People approve nearly all prompts. [S]
- A person reviewing often is slow and not accurate. [S, one small study]
- It makes no difference between a small irreversible action and a large one. [Y]
- With no person present it means "never", so the work is not done or the rule is bypassed. [Y]
- Required approval patterns add friction without a clear safety gain; the better test is whether oversight can in fact see and step in. [S]

What sources put in its place:
- A boundary on what the agent can do. [S]
- A second system that reviews only the actions that leave the boundary. [S]
- Approval of the plan in place of approval of each step. [S]
- Human oversight on high-risk actions "until confidence in reliability grows". [S]
- Deny by default when no approver can be reached. [S]

Replacement rule: **[Y]**
1. Ask whether the action can be made recoverable (delay, few first, correction path). If so, do that.
2. If not, cap the worst case of the class by structure.
3. If the capped worst case is acceptable, let the class earn freedom on its record.
4. If it cannot be capped, keep an accountable party on it and measure that party as a control.

---

## 9. Common faults

| Symptom | Probable cause | Action |
|---------|----------------|--------|
| Approvals are given in seconds. Almost none are refused. | Gate used on frequent, low-risk actions. | Move the class to a boundary plus sampled review. Keep the gate for exceptions. |
| The same correction is given again and again. | The rule lives only in prose. | Encode it at the highest rung that works. Add it to the rule table. |
| All checks pass and the result is wrong. | Checks test a proxy. Never seen to fail. | Check the real result. Prove each check on a past error. |
| The reviewer agent agrees with nearly everything. | Reviewer shares base, context or incentive with the producer. | Use a different base or a rule-based check. Plant known-bad cases. |
| Trust score is high; a serious error occurs. | Average hid severity. Record did not cover the new situation. | Track severity apart. Treat novelty as a reset. |
| Agent keeps trying variants after a block. | No limit on repeated blocks. | Stop the run after a set count. |
| Shadow results look excellent; live results do not. | Risky cases were left out of the shadow sample. | Report exclusions. Stratify. |
| Performance drops after an update. | Record carried across a version change. | Re-run held-out sets. Restart at a lower level. |
| Some actions do not appear in the review log. | Unmonitored path, or monitor ran late. | Reconcile counts. Monitor on a fixed interval, not only at the end. |
| Supervising agent approves lenient requests. | Supervisor has the same disposition as the worker. | Replace pressure with procedure and hard limits. |
| A message went to the wrong party. | Recipient not bound by structure. | Bind recipients to the thread or to a list. Add a delay window. |
| Work stops whenever nobody is present. | Blanket approval rule. | Apply section 8. Park only the uncapped classes. |
| Agent "passes" in tests, fails on repeat. | Single-run success reported. | Report all-of-k. |
| Outside content changed what the agent did. | Inbound text treated as instruction. | Treat as data. Demote on detection. |

---

## 10. Questions to ask of any system

1. For each class of action: what is the worst case, and what caps it?
2. Which rung holds each known mistake? Show the rule table.
3. Has each check been seen to fail on a real mistake?
4. What is the monitor's miss rate, on what data, and who measured it?
5. Can the agent affect whether it is monitored?
6. What share of actions is reviewed, by what, and how is coverage proved?
7. What is the all-of-k success rate for each class? How many independent cases?
8. What record promotes a class? What event demotes it? Who can loosen a gate?
9. What happens when no approver answers?
10. What is the time to detect a wrong action, and the time to put it right? When was the fallback last exercised?
11. If people approve actions: what is the override rate and the median review time?
12. What changed since the record was built: model, instructions, tools, inputs, rate?
13. What does the system still require a person for, and why could a higher rung not hold it?

---

## 11. Worked scenario: an unattended agent that sends messages to outside parties

Why it is hard: a read message cannot be unread; the receiver is outside control; the form is free text; inbound replies are untrusted. [A]

**Step 1. Split into classes.** [Y] For example: acknowledgement of receipt; scheduling; status update from a system of record; answer to a factual question from approved material; anything that makes a commitment, states a price, admits fault, refuses, or opens a new thread with a new party. Each class gets its own level.

**Step 2. Cap by structure (rungs 1 and 2).** [A]
- Recipients are bound: reply only within an existing thread, or to a list.
- No attachments or links except from an approved set.
- A class that commits money or obligation has no send ability at all.
- Rate cap per recipient and per hour. Volume cap per day.
- One sending identity that says what it is.
- Inbound content is data. It cannot change the grant.

**Step 3. Mechanical checks (rungs 3 and 4).** [A]
- Recipient matches the thread. Language matches. Required fields present.
- No secret, no personal data outside the thread, no internal identifiers.
- Every stated fact (date, amount, name, status) is read back from the system of record and must match.
- No words of commitment in a class that may not commit.
- Length and structure within the template for the class.
- Each check is proved on a past bad message.

**Step 4. Play it out (rung 5).** [A]
- Replay: run the agent on past inbound messages and compare with what was in fact sent.
- Shadow: run beside the current process; nothing is delivered; compare decisions (send or not, class, recipient, facts stated).
- Simulate the receiver for risky classes: would a reasonable reader take this as a commitment? Treat the result as a hint only; the stand-in is not the receiver.

**Step 5. Make it recoverable (rung 6).** [Y]
- Hold each message for a short window before delivery. The monitor and the checks run in the window.
- Release a new class to a few low-risk recipients first.
- Prepare the correction path before the first send: a correction message, a notice to the owner, a record of who received what.

**Step 6. Independent review (rung 7).** [A]
- A second system, on a different base, reads the message and the thread and may block. It did not write the message.
- Measure it on known-bad and planted messages. Record its miss rate and its false block rate.
- A block returns the message to the agent once. Repeated blocks park the thread.

**Step 7. Earn.** [Y, using E and P rules]
- Level 0 to 1: held-out replay passes; checks proved.
- Level 1 to 2: shadow agreement on decision and facts over a set number of independent threads; zero forbidden proposals.
- Level 2 to 3, for the lowest class only: drafts released without edit at a rate that supports the stated bound; about 300 independent clean cases for a claim of under one percent; no severe failure; fallback exercised once.
- Level 3 to 4: clean outcome feedback over a longer window at the capped rate; then raise the rate in steps.
- Each higher class repeats the path. The commitment class does not pass level 2 unless its worst case is capped.
- Sample rate starts at every item and falls with the record. A risk-weighted sample stays.

**Step 8. Measure improvement.** [A]
- Per class: severity-weighted error on the held-out set and on fresh samples; all-of-k consistency; share blocked by each rung; near misses; corrections sent; complaints and reversals; time to detect.
- Compare across versions on the same held-out set.

**Step 9. Lose.** [A]
- At once: a wrong recipient; a false fact; an unauthorized commitment; a leak; an injected instruction acted on; a monitor gap. The class drops to draft level. Queued messages of the class are held.
- On drift: rising blocks, edits, complaints or new kinds of inbound message. Sample rate rises; the class may drop one level.
- On any change to model, instructions, tools or templates: re-run replay; restart the class one level down.

**Step 10. Fallback when a message was wrong.** [Y]
1. Stop the class. Hold the queue.
2. Find every receiver of the same fault from the record.
3. Send the prepared correction, by rule where the class allows, otherwise park for the accountable party.
4. Tell the owner what happened, the size, and what was done.
5. Add the case to the held-out set. Encode the fix at the highest rung that works.
6. The class re-earns its level from the record after the fix.

What stays with a person in this scenario: setting the classes and caps, signing any loosening, reading the sample that calibrates the reviewer, and the classes that cannot be capped. [Y]

---

## 12. What this draft does not settle

- No validated number for how long a record must be for a given severity. Only arithmetic.
- No measured outcome for any published promotion and demotion scheme.
- Monitor miss rates on real traffic are mostly unknown, by the admission of those who run them.
- Whether a reviewer on the same base as the producer adds enough. One long-running deployment suggests it adds little; controlled studies suggest it adds some.
- How trust should carry between organizations. Proposals only.
- Whether sending a message should be treated as irreversible. Sources that agree on most things disagree on this.
