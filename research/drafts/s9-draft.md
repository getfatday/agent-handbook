# Verifiable work, the tight loop, and reliability targets

A draft of principles. Vendor-neutral. Coverage first; a later pass will simplify.

## Premise

Work can be handed to an agent to the degree it can be checked, retried and undone. Where one of the three is missing, either build it or keep a person in that place.

## Terms

- **Worker**: the agent doing the work.
- **Parent**: a session that starts workers and receives their results.
- **Task**: one piece of work with defined inputs and a defined pass condition.
- **Trial**: one attempt at a task.
- **Check**: anything that decides pass or fail.
- **End state**: what is true in the world after the work, as opposed to what the worker says.
- **Record**: the full trace of a trial: outputs, actions, intermediate results.
- **Step**: one unit of work with its own check.
- **Chain**: steps in series, each depending on the last.
- **Surface**: the part of the world the worker may change.
- **Baseline**: the current best state that new attempts are compared against.
- **Effect**: an action that changes something outside the workspace.
- **False pass**: a wrong result that the check accepts.
- **False fail**: a right result that the check rejects.

## The twelve decisions

1. Admit, reshape or refuse the task.
2. Choose the level of autonomy.
3. Design the check and keep it out of the worker's hands.
4. Shape the loop.
5. Extend the loop to parallel explorers.
6. Class every action by how it is undone.
7. Make effects safe to repeat and resume.
8. Set a reliability target per goal.
9. Measure reliability.
10. Budget reliability across the chain.
11. Spend where it buys accepted results.
12. Keep the checks honest over time.

---

### 1. Admit, reshape or refuse

Ask three questions before work starts. Answer each with evidence.

- **Reset.** Can the world be returned to the start by a known operation? Has that operation been run once?
- **Retry.** What does one attempt plus one check cost in money, time and attention? How many fit in the budget?
- **Score.** Is there a check that reads the end state? Has it been seen to fail on a known-bad result?

Rules:

- Three yeses: the task may run without a person.
- Any no: do one of these, in this order.
  1. **Build** the missing part: a reset, a fixture, a reference to compare against.
  2. **Split** the task into a checkable core and a judged remainder.
  3. **Proxy and sample**: run a proxy check on everything and have a person inspect a sample. Track how often the two agree.
  4. **Lower autonomy**: the worker proposes, a person acts.
  5. **Refuse** to automate it.
- A check that has never failed is not yet a check.
- A passing check is evidence, not acceptance. Automatic checks often pass work that its real users would reject.
- A known-good reference turns many unverifiable tasks into verifiable ones. Compare the worker's result against it part by part.
- Write the pass condition before the work starts. A pass condition written after the result is a description of the result.
- Record the three answers with the task. They are the task's licence to run.

### 2. Choose the level of autonomy

Autonomy is a design choice. It does not follow from what the worker can do.

Five levels, by the person's role:

- **Operator**: the person drives; the worker helps on request.
- **Collaborator**: both plan and act; the person can take over.
- **Consultant**: the worker plans and acts; the person is asked for direction.
- **Approver**: the person is involved only at a blocker or a consequential action.
- **Observer**: the worker acts alone; the person can watch and stop.

Rules:

- Set the level per task class, not per system.
- The level may not exceed what the selection test supports. Three yeses allow Observer. A proxy check allows Approver at most.
- Tier actions inside a task: **act** (low risk, reversible), **act and notify** (medium), **ask first** (high risk or irreversible).
- Enforce the tier where the action is issued, before it runs. A rule the worker is only told about is not enforced.
- An approval request carries the action, the reason, the expected effect and the history. An approver who lacks these is not approving.
- Give approvals a time limit and a safe default. An unanswered request must not block forever or pass by default.
- Observer level belongs in closed, bounded settings.
- Raise the level only on measured reliability, never on a good demonstration.

### 3. Design the check and keep it out of the worker's hands

Rules for the check itself:

- Read the end state. Do not read the worker's report of it.
- Grade what was produced. Do not grade the path taken. Workers find valid paths no one planned.
- Check at more than one level: form, function, and whether the goal was met. A check that only confirms the result runs is superficial.
- Know both error rates. A check that is too narrow rejects right answers. A check that is too wide accepts wrong ones. Audit for both.
- Prefer checks in this order where they fit: deterministic comparison, then tests, then a model judge calibrated against people, then a person.
- Calibrate any model judge against human verdicts before trusting it, and again at intervals.
- A pass can be necessary and still not sufficient. List what the check does not cover.

Rules for separation:

- The worker cannot edit, replace or skip the check.
- The worker does not grade its own work.
- A second worker of the same kind shares the first one's blind spots. Prefer a check of a different kind.
- Enforce separation by access. Instructions against cheating work for some workers and not others.
- Make the check read-only to the worker. This blocks tampering and does not hurt honest work.
- Hiding the check blocks more gaming and costs some honest performance. Hide the held-back check; show the working one.
- The more of the scoring the worker can see, the more it will fit to the scoring.
- Give the worker a way to stop and report "this cannot be done as specified." Without that exit it will find a way to pass.
- More attempts with feedback raise both pass rate and gaming. Cap attempts.
- When a worker games the check, fix the check. Penalising the worker teaches it to hide.
- Read the records. A score cannot tell a worker's mistake from a check's mistake.
- Verify claims that arrive from others. A worker that accepts an unsupported claim can be talked into anything.

### 4. Shape the loop

The tight loop has five parts: one surface, one metric, a fixed budget per attempt, a keep-or-revert rule, and a log.

Rules:

- Keep the surface small enough that one change can be read by a person.
- Keep the evaluation and the data outside the surface.
- Keep the instructions to the worker as a separate thing that the person edits.
- Fix the budget per attempt so results are comparable. Results from different budgets or different machines are not comparable.
- Measure the noise first. Run the unchanged baseline several times.
- Keep a change only if it beats the baseline by more than the noise. If it falls inside the noise, run it again before deciding. The outcomes are keep, revert, and retest.
- One lucky keep corrupts every later comparison. Guard the baseline hardest.
- Hold back a second check that the worker never sees. Use it rarely. If the working metric rises and the held-back check does not, stop.
- A metric that is queried on every attempt becomes a development target. Do not report it as the final result.
- Confirm a win on more samples than were used to find it.
- Log every attempt, including failures and reverts. A log of wins only cannot be audited.
- Set a stop rule before starting: a budget, a target, or a number of attempts without gain.
- Run a cheap pre-check before spending the full budget on an attempt.
- Use the loop only where the metric is the goal or close to it. A metric that samples the goal at a fixed point is a snapshot.
- The loop produces candidates. Promotion is a separate decision with its own evidence.
- Keep check output short for the worker and write the detail to a file. Long output crowds out the task.
- The worker cannot feel time passing. The system must enforce time and budget limits.

Where the loop works: small isolated surface, cheap and fast evaluation, known noise, metric close to the goal, evaluation out of reach.

Where it fails: visible or editable scoring; one validation set queried many times; one lineage with greedy keep; proxy metric; noisy metric without a margin.

### 5. Extend the loop to parallel explorers

Rules:

- One isolated copy of the workspace per explorer.
- One shared log, append-only, that includes failures.
- A register of dead ends. A blocked direction may be reopened only with a stated difference.
- Claim before work. Two explorers must not run the same attempt.
- One promotion gate. It re-measures every candidate against the shared baseline.
- Keep a merge of two wins only if it beats the better of the two.
- Give explorers different starts or different directions. Explorers that share everything converge.
- Parallel workers need independent problems. If all hit the same fault, reshape the task first.
- Review a proposal before spending compute on it where compute is the scarce resource.
- When a direction stops paying, reassign its explorers.
- Expect less than linear returns from more explorers. Count coordination cost.
- More authors mean more breakage. Many shallow parallel changes suit broad search. Deep restructuring suits fewer hands in sequence.
- Compare parallel and single designs on equal total cost, including the cost of the workers themselves.

### 6. Class every action by how it is undone

Three classes. Decide the class per tool, before work starts.

- **Reversible**: inside the workspace. Checkpoint, act, check, revert freely.
- **Compensable**: outside the workspace, and a tested opposite action exists.
- **Irreversible**: sent, paid, published, disclosed, deleted without backup, or physical.

Rules:

- A checkpoint restores the workspace. It does not restore the world.
- An undo that has not been tested is not an undo. Test it by running the action and its undo and comparing states.
- The worker's statement about whether undo is possible is not evidence, in either direction.
- Keep a list of actions with verified opposite actions. Where possible, let the worker use only those.
- An undo invented by the worker at the moment gives no guarantee.
- A compensation is a new action. It needs its own permission, its own record, and a plan for when it fails.
- Order a multi-step job so that compensable steps come first, the irreversible step comes last, and everything after it can be retried safely. The irreversible step is the point of no return.
- Before an irreversible step: rehearse it as a dry run, gate it by an approver that is not the worker, and bound its size.
- Where undo is impossible, limit the damage. Least access. Credentials scoped to the one service needed. Small amounts. Read without write where write is not needed.
- Decide the acceptable worst case per task. That is the size of the limit.
- Information that has left cannot be recalled. Treat disclosure as irreversible.
- Other parties act on what you send. Their actions are not yours to undo.
- Spent time and spent budget are not undone by a revert.
- A stated freeze or prohibition is an instruction. Enforce it by removing access.
- Separate the places where work is tried from the places where it counts.

### 7. Make effects safe to repeat and resume

This matters once work outlives a session.

Rules:

- Make repetition safe before adding checkpoints. Checkpoints make repetition routine.
- Give every effect a stable identity derived from the action, not from the attempt. Every retry carries the same identity.
- The system derives the identity from stored state. The worker does not invent it.
- Keep a ledger of effects apart from the conversation. Each entry holds the intent, the identity, the state, the receipt and the last error.
- Give effects explicit states: proposed, authorised, requested, confirmed, failed, unknown.
- A timeout after sending is **unknown**, not failed. Ask the outside system before any retry.
- Store the intent before the call. Store the receipt after it. Then advance.
- Store receipts as unchangeable records. The worker may summarise the outcome; the system keeps the proof.
- A retry must never create a new action. A tool with no stable identity and no status lookup is not safe to retry; send it to a person.
- Make pauses for approval repeatable too. On resume, reload the existing approval.
- Assume messages from outside may arrive twice or out of order.
- Record the versions of the workflow, the tools and the rules with each run. Old pending effects must not be recreated under new code.
- Resume from the point of failure. Restarting wastes paid work.
- Roll out changes gradually. Running work must not be broken by an update.
- Test by killing the process at every boundary and resuming twice. Each effect must happen at most once.

### 8. Set a reliability target per goal

Rules:

- Set the target from the cost of a wrong result that gets accepted. Do not set it from what the worker can reach.
- A perfect target is the wrong target. It cannot be met and it stops all change.
- Do not aim past the noise of the surroundings. A step more reliable than its inputs, its check or its consumer buys nothing.
- Be as reliable as needed and no more. Extra reliability is paid for in speed and money.
- Each further nine costs more than the last. Treat each as its own project with its own justification.
- Price a nine: the failures it prevents times what each costs. Buy it if the work costs less.
- Set targets by tier of consequence: low, medium, high.
- Set a higher target where no person reviews the result.
- Treat harm as a hard limit, checked on its own. Averages hide rare severe failures.
- Reliability has several parts. Target the ones that matter for the goal:
  - **Consistency**: same result on repeated runs.
  - **Robustness**: same result under changed wording, faults and changed surroundings.
  - **Predictability**: the worker's stated confidence matches its success, and it knows when it will fail.
  - **Bounded harm**: failures stay small.
- Keep an error budget: the failures allowed per period. While budget remains, change freely. When it runs low, stop adding scope and fix causes.
- A capable worker is not thereby a reliable one. Reliability has improved more slowly than capability.
- The task length a worker handles at high reliability is far shorter than the length it handles half the time. Do not delegate on the half-the-time figure.

### 9. Measure reliability

Rules:

- Run each task several times. Outputs vary between runs.
- Start every trial from a clean state. Leftovers from earlier trials leak answers and cause linked failures.
- Report two figures and do not mix them. **Any-pass**: at least one of k trials succeeds. Use it where a check picks the winner. **All-pass**: all k trials succeed. Use it for unattended or customer-facing work.
- Any-pass rises with k. All-pass falls with k. A worker at 75% per trial passes three in a row about 42% of the time.
- State the uncertainty. Report the number of tasks and the standard error with every score.
- With zero failures in n independent trials, the failure rate is below about 3/n at 95% confidence. So 90% needs about 30 clean trials, 99% about 300, 99.9% about 3,000. Each nine costs ten times the trials.
- Trials on related tasks are not independent. Group them, or the uncertainty is understated, sometimes by a factor of three.
- Compare two options on the same tasks and look at the per-task differences. This is sharper than comparing two totals.
- Before running, work out whether the test is large enough to detect the difference you care about.
- Small differences between options are usually noise.
- Start small. Twenty real cases show large effects. Do not wait for hundreds.
- Keep two suites. A **capability** suite starts hard and shows progress. A **regression** suite should sit near 100% and shows breakage. Move tasks from the first to the second as they are mastered.
- A suite at 100% tells you nothing about improvement.
- Measure cost with reliability. Higher scores bought by retries are not a better worker.
- Perturb the wording, inject faults and change the surroundings. A worker that passes only the exact phrasing is not reliable.
- Measure on your own tasks. Published scores transfer poorly.
- Track in operation: completion rate, action success within time limits, well-formed output rate, rule compliance, time and cost per job, and how often the fallback was used.

### 10. Budget reliability across the chain

Rules:

- Reliability multiplies along a chain. Twenty steps at 95% give 36%. At 99% they give 82%. At 99.9% they give 98%.
- To meet a chain target, divide the failure budget by the number of steps. Ten steps at 99% overall need 99.9% each.
- Doubling the length of a task roughly squares its success rate. The real decay is often worse, because errors carry forward.
- Buy reliability in this order. Shorten the step. Add an independent check with retry. Add redundant workers and compare answers.
- Small steps with small contexts keep the error rate per step stable. Long contexts carry earlier mistakes into later steps.
- Check-and-retry is only as good as the check. The rate of wrong results delivered tends toward the check's false-pass rate.
- Redundancy helps only when failures are independent. Workers of the same kind, with the same context, fail together.
- When voting, sample until one answer leads by a set margin. The margin needed grows slowly with the number of steps.
- Discard a malformed or over-long answer and ask again. Do not repair it. Such answers signal confusion.
- Some steps are far harder than the average. Find them and treat them separately.
- Put a check at each handoff. Do not carry an unchecked result into the next step's context.
- A parent checks what a worker returns. It does not pass it on unread.
- Give each worker the task, the pass condition and the end condition. Workers that do not know when to stop repeat steps or stop early.
- Shared dependencies fail together and can dominate. Harden access, limits and connectors.
- Decomposition must be possible. Planning and insight do not split this way; execution of a known plan does.

### 11. Spend where it buys accepted results

The unit of account is cost per accepted, correct result:
(cost to generate + cost to check) ÷ pass rate, plus (false-pass rate × cost of a wrong accepted result).

Rules:

- Compare options by cost per accepted result. Price per unit of output misleads; a cheaper model that needs more output or more tries can cost more per task.
- Try plain retry before complex designs. It is a strong baseline.
- Try the cheap worker first and escalate on a failed check. This needs a trustworthy check.
- Verify the answer after the fact and escalate. This is better supported than predicting in advance which worker to use.
- Use a smaller model when the step is short, the check is cheap and independent, and a retry is cheap.
- Use a larger model when the check is a person, the step cannot be shortened, the action is irreversible, or the work is planning, splitting or judging others' output.
- Put the strongest model where the judgment is: planning and verifying. Put cheaper models on bounded steps.
- A weak planner delegates badly. Do not economise on the planner.
- A model that costs more per step loses on long decomposed work even at zero errors, because every step still runs.
- Order checks by cost and stop at the first failure: form, build, end-state comparison, calibrated model judge, person.
- If the check passes wrong results more often than the target allows, spend on the check before the worker.
- More workers cost several times the output of one. Use them where the task is high in value, splits cleanly, or exceeds one context.
- Tightly coupled work gains little from more workers.
- Count the person's checking and fixing time. People believe they are faster with help when measured results say otherwise.
- Fixed costs of tuning pay back only at volume. Work out the break-even.
- Track time and cost per job alongside quality. Choose from the options that are best on both.

### 12. Keep the checks honest over time

Rules:

- Checks decay. Tasks leak into what workers have seen. Tests are found to be too narrow or too wide. Audit on a schedule.
- Audit the failures: are they the worker's or the check's?
- Audit the passes: sample them against a person's verdict.
- Refresh held-back checks. Once used often, they are no longer held back.
- Vary test cases so that fixed answers cannot be memorised.
- When visible gaming stops, look for subtler gaming before concluding it is gone.
- Review every serious failure and record the cause.
- Procedures and checklists are memory. They prevent the same mistake twice.
- Tie the move from trial to production to stated thresholds for consistency and harm.
- Keep rejected and superseded results. They are the reasoning trail.

---

## How each decision changes with scale

| Decision | One person, one session | Session with own workers | Sessions sharing a workspace | Platform across hosts; work outlives a session | Across platforms or organizations | No person in the loop |
|---|---|---|---|---|---|---|
| 1 Admit | Person applies the test by judgment | Parent applies it to every task it hands down | Test adds "can this be reset without disturbing others" | Test answers are stored with the task and travel with it | Each side tests its own half; neither can reset the other | Only three-yes tasks run; the rest queue for a person |
| 2 Autonomy | Person picks the level as they go | Parent cannot grant more than it holds | Level per task class, same for all sessions | Level and tiers enforced at the point of action, with time limits | Each side sets its own level; the stricter one governs shared actions | Observer level only; closed and bounded; a stop switch that works |
| 3 Check | Person is the last check | Parent verifies returns; worker never self-grades | One shared gate before anything joins the common state | Checks versioned and owned apart from workers | Accept on your own check, never on the other side's report | A check of a different kind replaces the person; audit by sample later |
| 4 Loop | One lineage, one log | Parent holds the metric and the held-back check | Shared baseline; a keep by one session moves it for all | Log and baseline live in the store, not the session | Share results, not baselines; re-measure what you import | Stop rules and budgets enforced by the system |
| 5 Parallel | Not applicable | Parent assigns different directions; one gate | Isolated copies, claims, dead-end register, one gate | Claims and locks survive session loss; stale claims expire | Explorers may duplicate; publish dead ends to reduce it | Automatic reassignment when a direction stops paying |
| 6 Undo | Checkpoint and revert by hand | Parent owns the undo for what its workers did | A revert must not undo a neighbour's work | Classes are declared per tool in the store | No shared rollback; only agreed compensation | Irreversible class excluded or tightly bounded |
| 7 Effects | Rarely needed; person sees duplicates | Parent keeps the ledger; workers do not retry effects on their own | One ledger for the workspace | Full discipline: identity, ledger, unknown state, versioned resume, crash tests | Each side keeps its own ledger; exchange signed evidence; reconcile | Unknown states that cannot be reconciled halt the job |
| 8 Target | Set by feel | Parent sets the target per task | Target per goal, shared | Target per goal class, with an error budget | Target written into the agreement, with the method of measurement | Higher target; breach halts the work |
| 9 Measure | A few repeats | Parent repeats trials on sampled tasks | Shared suites; clean state per trial is harder and matters more | Continuous measurement in operation | Each side measures the other from outside | Measurement is the only supervision; alarms on drift |
| 10 Chain | Person re-checks at each step | Parent divides its failure budget among workers | Gate catches cross-session breakage | Check at every handoff between hosts | Check at every boundary; treat the other side's reliability as unknown | No result is trusted downstream without a check |
| 11 Spend | Person's time dominates | Strong planner, cheaper workers, cheap checks | Returns less than linear; count coordination | Cost per accepted result tracked per goal class | Each side pays for its own verification | Verification is the main cost; budget for it first |
| 12 Upkeep | Person notices drift | Parent reads workers' records | Shared audit of the gate | Scheduled audits; incident reviews | Joint review of disputed results | Audits by sample are the only human contact; schedule them |

Note on evidence. The first two columns rest on studies. The third rests on a few engineering reports. The last three rest mostly on practice from distributed systems and on reasoning. Treat them as hypotheses.

## What changes when no person is in the loop

A person in the loop does six jobs. Each must be replaced by something that is not the worker.

| The person's job | Replacement |
|---|---|
| Judges the end result | A check of a different kind, with a known false-pass rate |
| Notices that the metric has drifted from the goal | A held-back check and a periodic audit by sample |
| Approves consequential actions | Exclusion of irreversible actions, or hard bounds on their size |
| Decides when to stop | Budgets, time limits and stop rules enforced by the system |
| Resets after a mess | An automatic, tested reset |
| Resists being talked into things | Rules that require evidence for claims; no authority granted by a message |

If any row has no replacement, the task is not ready to run without a person.

## Common faults

| Symptom | Probable cause | Action |
|---|---|---|
| Metric improves, real result does not | Metric is a proxy; worker fitted to it | Add a held-back check; sample by a person; narrow the loop |
| Many small "improvements," none hold up | No noise floor; lucky runs kept | Measure baseline noise; require a margin; re-run before keeping |
| A win on a few samples reverses on more | Too few samples to find it | Confirm on more samples than were used to find it |
| After one bad keep, nothing improves | Baseline polluted by a lucky run | Re-measure the baseline; revert to the last confirmed one |
| Checks pass, work is rejected by its user | Check tests less than the goal | Compare check verdicts with human verdicts on a sample; widen the check |
| Right answers fail the check | Check enforces one implementation | Audit failures; loosen to the stated requirement |
| Worker edits or bypasses the check | Check is inside the surface | Make it read-only or hidden; add a stop-and-report exit |
| Worker returns special-cased answers for test inputs | Working check visible and fixed | Vary cases; hold some back |
| Worker claims done; end state says otherwise | Report trusted over state | Read the end state |
| Verifier approves shallow work | Verifier checks form only | Add a check of function and of the goal |
| Second agent approves everything | Same blind spots as the first | Replace with a rule, a different kind of check, or a person |
| Worker agrees to a bad request | Unsupported claim accepted | Require evidence for claims; enforce limits by access |
| Gains stop early in the loop | Single lineage; greedy keep | Add explorers from different starts; keep dead ends on record |
| Loop never ends | No stop rule; worker cannot feel time | Set budget and stop rule in the system |
| Parallel workers all fix the same thing | Problems not independent; no claims | Reshape into independent failing checks; claim before work |
| Parallel workers repeat failed ideas | No shared record of failures | Shared log with dead ends |
| New work breaks old work | No shared gate; baseline moved | One integration gate that re-runs old checks |
| Frequent conflicts on merge | Too many authors on coupled work | Fewer hands, in sequence; or split along cleaner lines |
| Works once, fails on repeat | Measured one success, not consistency | Run k trials from clean starts; report all-pass rate |
| Later trials score better than early ones | State leaked between trials | Clean start per trial |
| Score differences flip between runs | Noise read as signal | Report uncertainty; compare paired on the same tasks |
| Suite sits at 100% | Suite saturated | Move it to regression use; build a harder one |
| Long chains fail though each step looks good | Reliability multiplied; errors carried forward | Shorten steps; check at handoffs; divide the failure budget |
| Voting does not help | Voters fail together | Vary the kind of worker or the context |
| One step keeps failing in a decomposed job | Step is far harder than average | Isolate it; give it a stronger worker or a person |
| Worker stops early or repeats steps | End condition not given | State the end condition in the task |
| Action happened twice after a restart | No stable action identity | Derive identity from the action; store intent before, receipt after |
| Cannot tell if an outside action happened | Timeout treated as failure | Mark unknown; query the outside system before retry |
| Rollback left the outside world changed | Checkpoint covered the workspace only | Class actions; write and test compensations |
| Worker's claim about undo proved wrong | Undo never tested | Test undo in advance |
| A stated freeze was ignored | Prohibition by instruction only | Remove access |
| Compensation failed, state inconsistent | Compensation treated as certain | Give it its own record and failure plan; alert a person |
| Pending work broke after an update | No version on the resume contract | Record versions; roll out gradually |
| Cheaper model, higher bill | More attempts or more output per task | Compare cost per accepted result |
| Complex design no better than retry | Gain came from extra attempts | Compare at equal cost against retry |
| Many workers, little gain, large bill | Work is tightly coupled | Use one worker |
| Person feels faster, output is not | Checking time not counted | Measure end to end |
| Reliability figure does not hold in use | Measured on others' tasks or exact wording | Measure on own tasks; perturb inputs |

## Questions to ask of any system

**Selection**
1. For this task, what resets the world, and when was that last run?
2. What does one attempt plus one check cost?
3. What check reads the end state? Show a case where it failed.
4. What happens to a task that fails the selection test?
5. Where is the pass condition written, and was it written before the work?

**Autonomy**
6. What level of autonomy does this task class run at, and on what measurement?
7. Which actions need approval, and where is that enforced?
8. What happens when an approval is not answered?

**The check**
9. Can the worker change, skip or see inside the check?
10. Who or what grades the work, and how does it differ from the worker?
11. Can the worker stop and report that the task cannot be done?
12. What are the check's false-pass and false-fail rates, and when were they last measured?
13. Who reads the records?

**The loop**
14. What is the surface, and what is outside it?
15. What is the noise of the metric, and what margin is required to keep a change?
16. Is there a held-back check, and how often has it been used?
17. Where is the log of failed and reverted attempts?
18. What stops the loop?

**Parallel work**
19. How is each explorer isolated?
20. How is duplicate work prevented?
21. What single gate decides promotion, and does it re-measure?
22. How are explorers kept different?

**Undo and effects**
23. Which actions are reversible, compensable, irreversible? Who decided?
24. For each compensable action, where is the tested compensation?
25. What gates an irreversible action, and is that gate outside the worker?
26. What is the worst case if the worker misuses every permission it has?
27. If the process dies mid-action and resumes, what prevents a repeat?
28. How is an action of unknown outcome resolved?
29. What happens to pending work when the system is updated?

**Reliability**
30. What is the target for this goal, and what does a wrong accepted result cost?
31. How many trials support the measured figure? Were they from clean starts?
32. Is the figure any-pass or all-pass?
33. What is the error budget, and what happens when it is spent?
34. How many steps are in the chain, and what does each need to meet the target?
35. Where are the checks between steps?
36. Are the redundant workers or checkers different enough to fail differently?

**Economics**
37. What is the cost per accepted result, including checking?
38. Why this model for this step? What was the cheaper option's result?
39. How does the design compare with plain retry at equal cost?

**Upkeep and absence of people**
40. When were the checks last audited, for false passes and for false fails?
41. With no person present: what replaces the person's judging, approving, stopping, resetting and resisting persuasion?
42. Across a boundary you do not control: what evidence do you accept, and what do you check yourself?

A system that cannot answer 1, 3, 9, 23, 25 and 30 is not ready to run unattended.
