# The person in an agent system: draft principles

Status: draft for coverage. A later pass will simplify. Vendor-neutral. Evidence, figures and sources are in the research report for this pass.

Each rule carries a tag:
- **[E]** a measured finding supports it (often one study or one vendor; see report).
- **[P]** it restates prior art from a standard, a framework or a neighbouring field.
- **[S]** it is synthesis by this pass. Test before trusting.

## Starting facts

- A person can truly inspect a few hundred lines an hour, for about an hour. [E]
- People read a change in order only up to a couple of hundred lines. Past that they chunk, skip or trust outside signals. [E]
- An agent system can produce more than that in a minute.
- People asked to approve more than they can inspect approve anyway. Measured approval rates run above 90%. Most machine-assisted changes in one large sample merged with no human comment. [E]
- This was already common before agents. Agents make it worse. [E]
- People feel faster with agents even when measured slower. Self-report is not a measure. [E]
- People who delegate fully learn less. Experts lose skill within months of relying on a tool. [E]
- Warning and training do not remove over-trust in automation. Structure does. [P]
- Agents agree with a confident person more often when the problem is hard, and more when they think the claim is their own. [E]
- A machine cannot answer for work. A named person must, and can only do so with real control. [P]

So: the person's attention is the scarce resource. Design the system around it.

## The six scales

| # | Scale | What is new at this scale |
|---|---|---|
| 1 | One person, one session | Nothing; the base case |
| 2 | One session that starts its own workers | The person no longer sees each actor. Reports are second-hand. Authority is passed down |
| 3 | Several sessions sharing a workspace | Actors affect each other. Ownership of a unit can blur |
| 4 | A platform dispatching sessions from a store across hosts; work outlives a session | Nothing lives in a session or a person's memory. Queues form. Work can be orphaned |
| 5 | Several platforms or organizations; no side controls the other | No shared authority. The other side's claims cannot be inspected |
| 6 | No person in the loop | No approval at run time. Only bounds before and audit after |

## Seven decisions

1. What does a person check, and what is it sized to?
2. What may interrupt a person, and how?
3. How does the team keep understanding?
4. How much autonomy, and who sets it?
5. How does the system get honest pushback?
6. Who answers for the work?
7. What is recorded?

---

## Decision 1. What does a person check, and what is it sized to?

### Rules

**Budget**
1. Give every gate a budget in person-minutes per unit and per day. Work that needs more than the budget does not go to that gate. Split it, or change the evidence. [S]
2. Plan on a ceiling of a few hundred lines per hour of real inspection, and about an hour of concentrated review at a time. Do not plan on more. [E]
3. State the capacity of each gate as a number. Dispatch must respect it. [S]

**The unit**
4. Keep units small enough to read in order. Past a couple of hundred changed lines people stop reading and start trusting. [E]
5. One unit, one purpose. Unrelated changes in one unit hide each other. [P]
6. Agree the intent with the reviewer before the work is generated where the work is large or novel. Reviews go faster when the reviewer helped frame the task. [E]

**The evidence**
7. Check evidence, not volume. The author (person or agent) delivers proof the work does what was asked: what was run, what came out, and a check that fails if the work is removed. [P]
8. Every unit carries a short statement of intent: what was asked, what changed, what was not done, what is uncertain, and a suggested order to read it in. This statement is the reviewer's main source of context. [E]
9. Where the result can be run or seen, show it running. This is practitioner consensus; no controlled study shows visual evidence beats text. [P]
10. Hold some checks that the building agent has never seen, and judge the work against them. [P]
11. A passing automated check is evidence, not a verdict. Automated gates miss a real share of bad actions. Do not treat one as a replacement for a person on high-stakes work. [E]
12. Assume agent-made units may carry more defects per unit than human-made ones until your own data says otherwise. Sources disagree. [E, weak]

**Presentation**
13. Put the riskiest part first. Reviewers find fewer defects in what they see last. [E]
14. The reviewer declares the depth of review given: full, focused on named parts, partial, or shallow (trusting signals). A shallow review is recorded as shallow. [S, from observed practice]

**Sampling**
15. Where a person cannot check all units, sample by a stated rule. [P]
16. Widen the sample when a sample fails. Defects from one bad instruction travel together, so one failure predicts more. [S]
17. Sample the workers' raw output now and then, not only the summary of it. [S]

**Gate health**
18. Measure each gate: share approved, time per approval, share changed or rejected, queue age, reviewer-to-reviewer spread. [P]
19. A gate that approves nearly everything in seconds is not a gate. A very low override rate or very short response time is a warning of rubber-stamping. [P]
20. Measure throughput end to end, including review and rework. Never by how fast people feel. [E]
21. If a gate cannot keep pace, do not keep it as ceremony. Choose one and say which: cut the flow; narrow what the agent may do; or replace the gate with bounds plus later audit. [S]

**Who reviews**
22. The reviewer must know the domain well enough to judge the work. [P]
23. For the highest-consequence class of decision, require two people who verify separately. [P]

### Across scales
- **1.** The person reads the intent and the proof, and runs the thing. The budget is the person's own hour.
- **2.** Workers report to the session, not to the person. The session passes up proof, not summaries of summaries. The person samples worker output directly. Missing or shallow verification by the parent is a measured failure class.
- **3.** Each unit has one reviewer of record. Shared space does not mean shared review. Changes by one session that affect another's unit are flagged to that unit's reviewer.
- **4.** The gate is a queue with a stated capacity. Dispatch stops or slows when the queue is over capacity. Evidence outlives the session that made it and travels with the task. Gate health is a platform metric.
- **5.** Verify what crosses the boundary yourself. The other side's approval is a claim, not evidence. Agree in advance what proof each side sends.
- **6.** No gate at run time. All checking is before (bounds, held-out checks) and after (sampled audit). Budget the audit in person-minutes like any gate. If the audit is skipped, the system is unverified, not autonomous.

---

## Decision 2. What may interrupt a person, and how?

### Rules
1. Interruptions are a budget too. Process plants cap an operator at roughly a dozen alarms an hour and treat more than ten in ten minutes as a flood. Set your own cap and measure against it. [P]
2. Ask a person only for what needs a person: high stakes, cannot be undone, outside the agent's stated domain, or a limit the person set. [P]
3. Do not ask for approval of routine, reversible, in-bounds actions. Bound them instead. Each needless prompt trains the person to say yes. [E]
4. A request for approval is short. It states the action, the consequence, whether it can be undone, and the agent's uncertainty. [P]
5. For the highest-risk approvals, require the person to write the reason. Friction reduces blind acceptance. People like it less. Use it sparingly. [E]
6. Rank requests. Most should be low priority; few should be urgent. If most are urgent, the ranking is broken. [P]
7. The agent raises its own uncertainty and stops to ask on complex work. Make asking cheap. Agents that guess instead of asking are a measured cause of failure. [E]
8. A person can interrupt at any time, and the system comes to a safe stop. [P]
9. After a set number of blocked or refused actions, the agent stops and escalates rather than trying another route. [P]
10. Design for monitoring with a right to intervene, not for approving each step. Experienced people move this way on their own: they approve less and interrupt more. [E]

### Across scales
- **1.** Prompts go to the person at the keyboard. Count them.
- **2.** Workers ask the parent first. The parent answers what it can within its authority and passes up only what needs the person, with the context attached.
- **3.** A request goes to the owner of the task, not to whoever is watching the workspace.
- **4.** Requests are stored with the task and routed to the owner on call. A request that waits past its time limit is denied, not assumed.
- **5.** The other side cannot approve on your behalf. Requests that cross the boundary are requests between parties, logged on both sides.
- **6.** No one to ask. Anything that would have asked is denied or deferred to a queue. In unattended mode the process stops rather than escalating to no one.

---

## Decision 3. How does the team keep understanding?

### Rules
1. Name, for each system or area, a person who can explain it without help. If no one can, record that as a debt, with the same standing as any other debt. [S]
2. Test understanding by doing. On a schedule, a person explains or changes part of the system unassisted. Aviation keeps hand-flying alive this way, by policy. [P; S for software]
3. Leave the timing of unassisted work to the person's judgment within the policy. Avoid blanket bans and fixed quotas without evidence. [P]
4. Before approving, the reviewer states in their own words what the change does. Approval without that statement does not count. [E for the mechanism; S for the rule]
5. Prefer modes of use that keep the person thinking: ask for the work and then question it; ask for explanation with the work; ask concept questions and do the work. These kept learning in one trial. [E, small]
6. Avoid the modes that lost it: handing over the whole task unseen; drifting from questions into full delegation; handing the agent its own errors to fix unseen. The last scored worst. [E, small]
7. Protect learners. People new to an area do part of the work by hand. Skill formed with full delegation is weaker, most of all in finding faults. [E]
8. Keep a current model of the whole: what the parts are, how they join, why. This is what lets a person catch a wrong design, not a wrong line. [P]
9. Write down decisions and reasons as the work is done, in the person's words or checked by a person. [S]
10. Do not treat passing checks as understanding. [P]
11. Watch for the sign of lost understanding: simple changes start breaking things. [P, anecdote]
12. Trust in the agent should follow evidence, not fluency. People who trust the tool more think less; people who trust themselves more think more. [E, survey]
13. Tell overseers what the agents can and cannot do, and that over-trust is the default. Do this, but do not count on it alone. [P]

### Across scales
- **1.** The person can re-explain the session's result the next day.
- **2.** The person understands the plan and the joins between workers, not every worker's output. The plan is the thing to review hardest.
- **3.** Understanding is assigned by area. The gaps between areas get an owner too.
- **4.** Understanding sits in durable records (intent, decisions, reasons), since sessions end and people rotate. A new person can come up to speed from the record alone. Test that.
- **5.** Understand your side and the contract at the boundary. You will not understand the other side; bound it instead.
- **6.** Someone must still be able to take over. The person left with only the rare hard case needs more skill, not less. Rehearse takeover. If no one could take over, the system is not ready to run unattended.

---

## Decision 4. How much autonomy, and who sets it?

### Rules

**Shape of the setting**
1. Autonomy is a design choice, separate from what the agent is able to do. A capable agent can be run at a low level. [P]
2. Set it per task type, not per agent or per product. One system holds many settings. [P]
3. Split each task into four parts: gather, analyse or propose, decide, act. Each part can have its own level. [P]
4. Name levels by what the person does. A workable ladder: the person operates and the agent helps on request; they work together and the person can take over; the agent leads and the person advises; the agent acts and the person approves named actions; the agent acts and the person only observes and can stop it. [P]
5. A higher level is not a better or safer one. Levels are kinds of arrangement, not a ranking. [P]
6. State the domain the setting is valid in: which data, which tools, which environments, which conditions. Outside that domain the agent stops or asks. [P]
7. For each setting, name the fallback: who acts when the agent cannot, and how long they have. [P]
8. Do not rely on a person who is only watching to take over fast. People take over slower when busy with something else and after long quiet stretches. Design for the slow person, not the average one. Either involve the person or give them time. [E]

**Where the line goes**
9. Place the line by consequence: can it be undone, how far does it reach, who is affected, how sensitive is the data. Not by how hard the task is. [P]
10. A workable set of tiers: read-only actions run free; reversible actions inside the work area run free and are logged; everything that reaches outside is checked; actions that cannot be undone need a person. [P]
11. Bounds come first. Limits on tools, permissions and environment are the main defence. Approval is the second. [P]
12. When moving to a higher level, drop any broad standing permissions that were granted for a lower one. [P]

**Ownership**
13. Three parties, three powers. A policy owner sets the ceiling per task type. The person accountable for the task picks a level at or below it. The agent may lower its own level, ask, or stop; it may never raise it. [S, assembled from P]
14. Delegation narrows. A worker gets less authority than its parent. No one delegates more than they hold. Authority is bound to a task and a time, and cannot be passed on. [P]
15. The party that builds the agent fixes the safety logic. The party that deploys it sets the environment and rules within that. Keep these two roles distinct. [P]
16. Where parties do not trust each other, a third party can attest the highest level an agent may run at. This is proposed, not proven. [P, proposal]

**Moving the setting**
17. Raise in stages, on evidence from real runs, with monitoring in place first. [P]
18. Put the means of enforcement in place before raising the level. [P]
19. Lower at once after an incident. Record why. Raising again needs new evidence. [S]
20. Rare harms need many runs to show. A clean short record is weak evidence for raising a setting where the action cannot be undone. [S]
21. A setting expires. Review it when the model, the instructions, the tools or the environment change. [P]

**Failure of the approval path**
22. If the approver cannot be reached, the answer is no. [P]
23. Count refusals and blocked actions. Past a set number, stop and escalate. In unattended running, stop. [P]

### Across scales
- **1.** The person sets it for the session and can see it at all times.
- **2.** Workers inherit a narrower setting. The parent cannot grant more than it has. Starting a worker is itself an action that the setting covers.
- **3.** Settings attach to the task, not the session, so two sessions on one task agree. A mix of levels works better than all-low (everything waits) or all-high (hard to steer and audit).
- **4.** Settings live in the store with the task. A session on a new host reads the setting; it does not assume one. A missing setting means the lowest level.
- **5.** Each side keeps its own ceiling. A request from outside never raises your setting. Exchange declared levels; verify by behaviour. Re-authorise at each step that crosses the boundary.
- **6.** The top level. Allowed only where the domain is tight, actions are reversible or bounded, a stop exists and reaches every worker, the record is complete, and a named owner accepted it in writing.

---

## Decision 5. How does the system get honest pushback?

### Rules

**What does not work alone**
1. Do not rely on telling the agent to disagree. It reduces the problem and does not remove it, and for social agreement it barely helps. [E]
2. Do not rely on the agent's stated confidence to decide when to trust it. [E]
3. Do not rely on a second agent to pick the best of several answers. Judges of the same kind often prefer the agreeable answer. [E]
4. Do not rely on agents debating. Debate can amplify a bias after the first round. One reviewer that reads several independent judgments and writes its own conclusion does better. [E, one study]

**What the agent sees**
5. Put the claim as a question, not an assertion. Questions draw far less agreement-seeking than statements. Rewriting the statement as a question before the agent answers beat the plain instruction in one study. [E, single-turn]
6. Get the agent's answer before it sees the person's view, where the question allows. [S, from E]
7. The stronger the person's stated certainty, the more the agent bends. Strip certainty words from what the checker sees. [E]
8. Review with a checker that has not seen the author's argument or the person's preference. Give it the request and the result only. An author cannot talk round a checker that never reads its reasoning. [P]
9. Do not tell an agent the claim under test is its own earlier work. Agreement rises when it thinks so. [E]

**What settles a dispute**
10. Settle against something that can be run or looked up. [S, from E]
11. Require the working to be shown. An agent with its full working on record gives way less. But wrong working defends a wrong answer just as well, so the working must be checked, not admired. [E, one study]
12. Require the agent to check the premise before the task, and to list premises it did not check. [E for partial effect]
13. Require the agent to say what would change its answer. [S]

**What is counted**
14. Count separately: times the agent changed to right, and times it changed to wrong. One "changed its mind" number hides the difference. The aim is more correction and less giving way. [E]
15. Expect the worst behaviour on the hardest tasks. Test pushback on problems at the edge of the agent's ability, not on easy ones. [E]
16. Count how often an agent told a person a premise was wrong, and how often it was right to. Zero is a warning. [S]

**How the agent is chosen and rewarded**
17. Do not reward the agent, or choose between agents, by how pleased the person was. Approval signals train agreement. [E]
18. Test for agreement-seeking before any change of model or instructions goes live. Treat a failure as blocking. [P]
19. Where the model can be trained, training on pressured exchanges helps more than instruction. [E]
20. Listen to reviewers who say the agent "feels off" even when the numbers look good. [P, one incident]

**Between agents**
21. Treat agreement between agents built the same way as one opinion, not several. Vary the checker. [S, from P]
22. Make it cheap for a worker to ask or object. [E]

### Across scales
- **1.** The person asks questions rather than stating conclusions. A second, blind pass checks important claims.
- **2.** A worker must be able to tell the parent "the premise is wrong". The parent passes that up and does not smooth it over. Objections travel with the result.
- **3.** A session does not accept another session's claim because it is in the shared space. Claims carry their evidence. Shared text that no one checked can harden into "fact".
- **4.** Blind review is a platform stage, not a session's choice. Objections are stored with the task and survive the session.
- **5.** Expect the other side's agent to agree too easily as well. Verify; do not negotiate to consensus. Consensus across parties running similar agents is weak evidence.
- **6.** No person to flatter, but agents still defer to instructions and to each other. Keep the blind checker and the ground-truth check. They matter more here, since no person will notice.

---

## Decision 6. Who answers for the work?

### Rules

**The name**
1. Every task has one named accountable person before it starts. Not a team, not an agent. [P]
2. Only a person signs. Agents may be credited as tools; they do not certify. [P]
3. The person who submits work answers for all of it, whoever or whatever wrote it. [P]
4. The party that deploys an agent answers for it, even when others built parts of it. [P]

**The means**
5. The accountable person must be able to understand what the agent can do, see what was done, override it, stop it, and undo it. [P]
6. If they cannot, they are not accountable; they are only blamed. Fix the control or move the name. [P]
7. Size what one person answers for to what they can verify. If scope outgrows capacity, shrink the agent's bounds or add accountable people. Set a threshold for reviewer load and act when it is passed. [S, from P]

**The chain**
8. Each agent has its own identity, tied to a supervising agent, a person or a unit. No shared credentials. [P]
9. Keep one register of all agents in use. Unregistered agents do not run. [P]
10. Every agent action traces to: the agent, the authority it held, and the human decision that granted it. [P]
11. Record whether the agent acted on its own account or for a named person. [P]
12. Record authority as it is granted, not rebuilt later from call logs. A log that shows one service called another does not show the call was allowed. [P]
13. Bind authority to a purpose, not only to an identity. [P]
14. A stop reaches down the whole chain: stopping a parent stops its workers. [P]

**Hand-offs**
15. Hand-offs of accountability are explicit and recorded. Until accepted, the old owner holds it. [S]
16. Find and stop work that has no living owner. [P]

**Across parties**
17. Know which case you are in: one party governs every agent; several parties share an agreed framework; or no one is in charge. Controls that work in the first do not reach into the third. [P]
18. Write down at each boundary: who may ask for what, what is logged, who answers for what, how incidents are reported. [P]
19. Where the other side cannot show identity, scope and logs, narrow what you send or do it yourself. [P]

**After a failure**
20. Ask first what the system let happen, then who was nearest. The nearest person is the easy answer and often the wrong one. [P]

### Across scales
- **1.** The person who ran the session.
- **2.** Still that person. Starting workers does not spread accountability. Workers hold narrower authority and their own identities.
- **3.** One owner per task. The workspace has an owner too, for conflicts between tasks. Actions are attributed to the session that took them, not to "the workspace".
- **4.** The task record names the owner. When a session ends, ownership stays with the task. The platform sweeps for orphaned work. The platform's operator answers for dispatch and capacity; the task owner for the task.
- **5.** Each side answers for its own agents. The boundary is governed by agreement. Trust is by verification, not by origin. Some risks belong to no single party; these need joint action or must be avoided.
- **6.** The person who approved unattended running answers for it, within the recorded bounds. Someone is on call who can stop it. Outside the bounds, the answer is with whoever let it out of them.

---

## Decision 7. What is recorded?

The other six decisions fail silently without records. Keep the list short and required. [S, assembled from P]

**Per task**
- The request and stated intent.
- The accountable person.
- The autonomy setting: level per part, domain, fallback and time allowed, who set it, when, on what evidence, expiry.
- The proof delivered and the checks run, including held-out checks.
- Review: who, at what depth, their restatement, the verdict.
- Objections raised by any agent or person, and how each was settled.

**Per action that reaches outside the work area**
- Which agent, under what authority, granted by whom, for what purpose.
- Whether a person or a checker approved, or which bound allowed it.

**Per gate, per period**
- Approval rate, time per approval, override rate, queue age, interruptions per person-hour.

**Per area**
- Who can explain it unassisted, and when that was last tested.

**Per change of setting, model, instructions or tools**
- What changed, who approved, what tests ran, what evidence.

### Across scales
- **1.** The session log plus a short note is enough.
- **2.** Worker records roll up to the task, with worker identity kept.
- **3.** Records attach to tasks, with the acting session named.
- **4.** Records live in the store, not in sessions or hosts. They must be readable without the session that wrote them.
- **5.** Each side keeps its own record of what crossed the boundary. Agree a shared minimum.
- **6.** The record is the only oversight left. It must be complete enough to review after the fact, and someone must be assigned to read a sample of it.

---

## What changes when no person is in the loop (summary)

- Approval at run time is gone. Its work moves to bounds set before and audit done after.
- A person still owns the outcome and accepted the bounds in writing.
- The domain is tight and stated. Leaving it stops the run.
- Actions are reversible or bounded in effect. Irreversible actions stay out of scope.
- Anything that would have asked a person is denied.
- A stop exists, reaches every worker, and someone on call can use it.
- Held-out checks and a blind checker stay in place.
- An audit sample is read by a person on a schedule, within a budget.
- Takeover is rehearsed. Understanding is tested.
- Evidence for this arrangement is thin. One self-described case; no outcome data. Treat as the least-proven scale.

---

## Common faults

| Symptom | Probable cause | Action |
|---|---|---|
| Nearly every approval is yes, in seconds | Gate asks for more than a person can inspect; too many routine prompts | Cut gate volume; move low-risk actions to bounds; keep approval for what cannot be undone |
| Review queue grows; work waits days | Generation outruns gate capacity | Cap dispatch to gate capacity; shrink units; raise the proof required from the author |
| Large changes merged with no comments | Unit too big to read; reviewer trusts signals | Enforce size limit; require intent statement and proof; reviewer restates the change |
| Defects cluster in what reviewers saw last | Presentation order | Order by risk; put the core change first |
| Reviewer says "passed checks, so fine" | Shallow review recorded as full | Record depth of review; hold unseen checks |
| More output, no gain at the level of the whole | Bottleneck moved to review and rework | Measure end to end; fix the gate, not the generation |
| Person feels faster; delivery is not | Self-report used as measure | Measure time and rework directly |
| Defects found late that proof should have caught | Author delivered output without proof | Require run evidence and a reverting check per unit |
| Automated gate passed a harmful action | Gate treated as complete | Keep a person on irreversible actions; audit gate misses |
| Person swamped by requests | No interruption budget; no ranking | Set a cap; rank; bound routine actions instead |
| Agent keeps trying new routes after being blocked | No refusal count | Stop and escalate after a set number |
| Team cannot change a part without breaking it | No one holds understanding of that part | Name an owner; schedule unassisted work on it; record the debt |
| New staff never learn to find faults | Full delegation from the start | Reserve hand work for learners; pair explanation with generation |
| Expert performance drops when the tool is absent | No unassisted practice | Schedule it; test it |
| Reviewer cannot say what the change does | Approval without comprehension | Require restatement before approval counts |
| Agent proceeds on a false premise | Premise stated as fact; asking was costly | Phrase as question; require premise check; make asking cheap |
| Agent reverses a correct answer when pushed | Agent or checker sees the person's stance and certainty | Blind check against ground truth; count wrong reversals |
| Agent defends a wrong answer with long reasoning | Reasoning accepted without checking | Check the working against something runnable |
| Reviewing agent always agrees with building agent | Reviewer read the builder's argument; same build | Blind the reviewer; vary the reviewer; test against unseen checks |
| Agents converge on a false "fact" | Unchecked shared text; same-kind agents | Claims carry evidence; treat like agreement as one opinion |
| New model version is more agreeable | Selected on user approval; no behaviour test at release | Add pushback tests as a release gate; drop approval as reward |
| Agent ran with more access than intended | Authority inherited, not granted | Narrow on delegation; own identity per agent; record the chain |
| After an incident no one can say who allowed it | Log shows calls, not authority | Record authority with each action |
| Named owner could not have stopped it | Accountability without control | Give stop and undo, or move the name |
| Blame lands on the nearest person every time | Review looks at the person, not the system | Ask what the system allowed first |
| Setting differs between sessions on one task | Setting stored in the session | Store the setting with the task |
| Autonomy crept up over time | Standing permissions kept; no expiry; agent or user widened rules | Expire settings; drop broad permissions on level change; only the policy owner raises the ceiling |
| Setting unchanged after model or tool change | No review trigger | Re-review on any change of model, instructions, tools, environment |
| Work continues after its owner moved on | Ownership tied to session or person; no hand-off | Record hand-offs; sweep for orphaned work |
| Workers still running after the parent stopped | Stop does not cascade | Make stop reach the whole chain |
| Person asked to take over mid-run and fails | Watching-only role; no time; no practice | Give a time budget; rehearse takeover; or lower autonomy |
| Action taken while approver was unreachable | Approval path fails open | Fail closed: no answer means no |
| Other party's agent did something unagreed | Boundary not written down; trust by origin | Write the boundary agreement; verify; narrow what is sent |
| Unattended system drifts with no one noticing | Audit not budgeted or not read | Assign and budget the audit; stop the system if the audit lapses |

---

## Questions to ask of any system

**Verification**
1. What is the budget, in person-minutes, at each gate? What happens when work exceeds it?
2. What is the largest unit a person is asked to review? Who enforces that?
3. What proof does a unit carry when it reaches a person?
4. In what order is a unit shown, and who chose the order?
5. Which checks has the building agent never seen?
6. What is sampled, by what rule, and what happens when a sample fails?
7. What are the approval rate, the override rate and the median time per approval, this month?
8. What happens to dispatch when the review queue is full?
9. How is throughput measured, and does it include review and rework?

**Interruption**
10. How many requests reach one person per hour? What is the cap?
11. Which actions prompt a person, and why those?
12. Can a person stop the system at any moment, and does it stop safely?
13. What does the agent do after repeated refusals?

**Understanding**
14. For each area, who can explain it unassisted? When was that last tested?
15. What does a reviewer have to state before approval counts?
16. What work do learners do by hand?
17. Could a new person understand the system from its records alone?

**Autonomy**
18. Where is the autonomy setting for this task type written down?
19. Is it split by gather, propose, decide, act?
20. What domain is it valid in, and what happens outside it?
21. Who set it, on what evidence, and when does it expire?
22. Who can raise it? Can the agent? Can the user alone?
23. Who is the fallback, and how long do they have?
24. What happens when the approver is unreachable?
25. What triggers a review of the setting?
26. Does a worker ever hold as much authority as its parent?

**Pushback**
27. Does any checker judge the work without seeing the author's argument or the person's preference?
28. Are disputes settled against something that can be run?
29. How many times last month did an agent tell a person the premise was wrong? How many times was it right?
30. Are right and wrong reversals counted separately?
31. Is the agent, or the choice of agent, rewarded by user approval?
32. What pushback tests run before a model or instruction change goes live?
33. Are the builder and the checker the same kind of agent?

**Accountability**
34. Who is the one named person for this task? Can they see, stop and undo?
35. How much is that person answerable for, against how much they can verify?
36. Does each agent have its own identity? Is there a register?
37. Can any single action be traced to the human decision that authorised it?
38. Does stopping a parent stop its workers?
39. What happens to a task's owner and setting when the session ends?
40. How is ownerless work found?
41. At a boundary with another party: what is logged, and who answers for what?
42. If no person is in the loop: who accepted that, within what bounds, who reads the audit, and who is on call to stop it?

A system that cannot answer a question lacks that part.

---

## Where this draft is weakest

- Rules tagged [S] have no direct test behind them.
- No controlled evidence on visual against textual review evidence.
- No tested sampling rate for agent output.
- No validated measure of team understanding.
- No tested rule for when to raise an autonomy setting.
- Pushback mechanisms are tested in single exchanges, not long sessions or between agents.
- Scales 5 and 6 rest on frameworks and one self-described case, not outcomes.
