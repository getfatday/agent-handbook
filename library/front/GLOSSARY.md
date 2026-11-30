# Agent Rule Architecture

One architecture for systems of AI agents, in fourteen manuals (ARA-001 to ARA-014): rules, coordination, standing, convergence, evidence, improvement, oversight, the working context, verifiable work, tools and interfaces, records, trust and risk, stations, and questions. This glossary is the one definition of each term. It is vendor-neutral and names no products.

## Language

### People and parties

Who can act, and in what part.

**Agent**:
A model that works through a **runtime**, with tools, in one or more **sessions**.
_Avoid_: bot, assistant, AI

**Session**:
One continuous run of one **agent** with one working memory.
_Avoid_: conversation, chat, thread, run

**Party**:
A person, an **agent** or a **session** that can act on a **goal**.
_Avoid_: actor, participant, stakeholder

**Principal**:
The person who has authority for a **goal**. The principal sets the goal, approves the **plan** and accepts the result.
_Avoid_: user, human, requester, customer

**Operator**:
The person who configures a **host** and its **sessions**. Not always the **principal**. Not always the **counterpart**.
_Avoid_: admin, user

**Counterpart**:
The **party** at the other end of a **session**: PRINCIPAL, AGENT or NONE. It is a **session fact**.
_Avoid_: human in the loop, operator present, attended

**Accountable person**:
The person who answers for a **unit** that an **agent** does. It is not the **worker**.
_Avoid_: assignee, responsible person

**Owner**:
The one **party** that holds the whole **goal** and changes the **plan**. The **goal record** names it.
_Avoid_: orchestrator, lead, coordinator, planner, main thread, manager

**Worker**:
The **party** that does one **unit**.
_Avoid_: subagent, executor, teammate, sub-task agent

**Checker**:
The **party** that tests a **unit** or a **goal**. It is not the **worker**. It can use a **check**, a **judge** or a person.
_Avoid_: reviewer, validator, verifier, evaluator

**Surface**:
The **party** that talks to the **principal** at this moment. It can change during a **goal**. The **owner** does not.
_Avoid_: front end, chat agent, assistant

**Addressee**:
The one **party** that a message or a **unit** names in its TO field.
_Avoid_: recipient, assignee, mention

**Pool**:
The list of **parties** that the **owner** permits to take a **lease** on **units** of a **goal**.
_Avoid_: team, swarm, crew, fleet

**Reviewer**:
The **party** with ADVISER **standing** that reads the **cards** of many **goals** and sends a **proposal** for each **overlap**. It does not decide.
_Avoid_: architect, checker, judge, any party that examines work

**Steward**:
The **party** that owns a **solution**, a **corpus** or a **suite** after it is made, and is its one writer.
_Avoid_: maintainer, owner

**Consumer**:
A **goal** or a **party** that depends on a **solution**.
_Avoid_: user, client, dependent

**Claimant**:
The **party** that makes a **claim**.
_Avoid_: author, producer

**Witness**:
The **party** or mechanism that captured an **item**.
_Avoid_: verifier, observer

**Improver**:
The **party** that writes a change to the **corpus** at **build time**. It cannot write to the **suite**.
_Avoid_: optimizer, self-improving agent, learner

**Dispatcher**:
A program that reads a **store** and starts **sessions** for **units**.
_Avoid_: orchestrator, runner, daemon, scheduler

**Supervisor**:
The part of a **runtime** that lists its **sessions** and reports the **presence** of each.
_Avoid_: monitor, registry, manager

### Places and distances

Where work runs, and how far it travels.

**Runtime**:
The software that runs a **session**: it loads the **corpus**, starts the tools and holds the **limits**. It is not **run time**.
_Avoid_: harness, agent framework, client

**Host**:
The machine or **runtime** where a **session** runs.
_Avoid_: machine, environment, box, device

**Host facts**:
Declared data about a **host**: capabilities, credential method, and the party that can run **build time**.
_Avoid_: environment variables, machine config

**Session facts**:
Declared data about one **session**: **counterpart**, answer path, approval path.
_Avoid_: mode, headless flag

**Workspace**:
The files that a **session** can change, under version control.
_Avoid_: repo, project folder, working directory

**Artifact**:
The thing that the work changes or makes.
_Avoid_: output, deliverable, code

**Platform**:
One **dispatcher**, its **store** and the **sessions** that it starts.
_Avoid_: agent OS, system, product

**Pipeline**:
A program outside the **session** that runs **checks** at MERGE and the jobs of **build time**.
_Avoid_: CI, CI/CD, workflow, automation

**Boundary**:
A line that a **party** cannot cross freely: a context, a **host**, an account, a network or a **principal**.
_Avoid_: silo, wall, firewall

**Rendezvous**:
A **store** or service that the **parties** on each side of a **boundary** can reach.
_Avoid_: bus, hub, bridge, relay

**Trust domain**:
A set of **parties** under one identity system and one authority.
_Avoid_: tenant, organization, account

**Span**:
How far the work travels: CONTEXT, TREE, GROUP, PLATFORM or FEDERATION. It is not a **ring**.
_Avoid_: layer, level, scale, tier

### Rules and enforcement

ARA-001. Where a rule goes and what holds it.

**Rule**:
One sentence that says what an **agent** must do.
_Avoid_: guideline, policy, guardrail, convention, principle

**Enforcer**:
The mechanism that fails when a **rule** is broken. Each enforcer has one **layer**.
_Avoid_: guardrail, hook, safeguard

**Layer**:
The strength of an **enforcer**, from 1 to 6: STRUCTURE, GATE, CHECK, JUDGE, INSTRUCTION, HUMAN REVIEW.
_Avoid_: level, tier, a level of a system, rung

**Control**:
An **enforcer** at **Layer** 1, 2 or 3. A mechanism decides it, not a model and not a person.
_Avoid_: guardrail, any rule or measure, the state of being in charge

**Gate**:
A **control** that blocks an action before the action occurs. **Layer** 2.
_Avoid_: hook, permission prompt, approval, promotion

**Check**:
A command that gives pass or fail. **Layer** 3.
_Avoid_: validation, verification, test (as a general word), a decision by a model

**Judge**:
A model that answers one pass or fail question about a plan, a result or a **claim**. It did not make the work. **Layer** 4.
_Avoid_: evaluator, critic, reviewer, second opinion

**Instruction**:
Text that tells an **agent** what to do. **Layer** 5. No mechanism fails when the agent does not follow it.
_Avoid_: prompt, guidance, memory

**Scope**:
Where a **rule** is true: ORGANIZATION, HOST, USER, PROJECT, PATH or SESSION.
_Avoid_: level, the extent of a goal or a unit

**Trigger**:
When a **rule**, or a text of the **corpus**, loads or runs: ALWAYS, ON PATH, ON EVENT or ON DEMAND.
_Avoid_: activation, hook

**Event**:
A fixed point in the work at which a mechanism can start an **enforcer** or a job.
_Avoid_: hook, lifecycle stage, phase

**Fault**:
A result that breaks a **rule** or an acceptance condition.
_Avoid_: violation, defect, bug, mistake, failure mode

**Finish check**:
A **check** at STOP that can reject the finish of a **session**.
_Avoid_: stop check, completion check, done check

**Form check**:
A **check** that reads text which the **claimant** wrote. It tests the form of the text. It does not test a fact.
_Avoid_: evidence check, verification

**Register**:
A table that records the decisions of one manual, one row for each thing decided. There are fourteen.
_Avoid_: log, inventory, backlog, tracker

**Exception**:
A recorded permission to break a **rule**, with a reason, an expiry date and an approver.
_Avoid_: waiver, override, skip

### Work and coordination

ARA-002. How work is divided, moved and finished.

**Goal**:
One outcome with a finish that can be tested.
_Avoid_: project, epic, objective, mission, destination

**Queue**:
A list of **units** with no **owner** and no test of an outcome.
_Avoid_: backlog, board

**Plan**:
The **units** of a **goal**, their order and their acceptance conditions.
_Avoid_: roadmap, spec, map

**Unit**:
One piece of work that one **worker** can complete in one context. Its kind is LOOK, DECISION or BUILD.
_Avoid_: task, ticket, issue, story, step, work item

**Edge**:
A blocking link from one **unit** or **goal** to another.
_Avoid_: dependency, blocker, link

**Milestone**:
A point in a **plan** at which the **owner** examines the work of many **units**.
_Avoid_: checkpoint, phase gate, sprint end

**Brief**:
The message that gives a **unit** to a **worker**.
_Avoid_: prompt, assignment, delegation, ticket body

**Report**:
The message that returns the result of a **unit** to the **party** that sent the **brief**. A report is a **claim**.
_Avoid_: summary, output, response, status update

**Notice**:
A message that carries only a **record** ID and a new state.
_Avoid_: notification, webhook, ping, signal

**Envelope**:
The fixed fields around each message: route, type, state, **origin**, key, trace, body and pointers.
_Avoid_: header, metadata, schema

**Origin**:
The label AGENT or PRINCIPAL that is set where a message enters the system. It is not a **root**.
_Avoid_: sender, source, author

**Record**:
One stored entry that a different **party** can open again.
_Avoid_: document, note (for a record; a note is one statement in a memory), file, entry

**Goal record**:
The **record** of one **goal**: **contents**, goal, parties, decisions, open matters, **units** and log.
_Avoid_: plan file, project doc, epic, map

**Contents**:
The small first page of a **goal record**. Each **session** reads it first. It points to the detail.
_Avoid_: index, map, summary, table of contents file

**Store**:
A place where **records** are kept. Each store has a **store location** and a **store class**.
_Avoid_: database, backend, memory

**Store location**:
Where a **record** is and what it outlives: CONTEXT, SCRIPT, FILE or SERVICE.
_Avoid_: storage tier, store type

**Lease**:
The exclusive hold of one **worker** on one **unit**. It has an expiry.
_Avoid_: claim, lock, assignment, checkout

**Life signal**:
A message which shows that a **worker** is active. It is not a **signal**.
_Avoid_: heartbeat, ping, keep-alive

**Channel**:
How a message moves between **parties**: CALL, RECORD or NOTICE.
_Avoid_: transport, protocol, bus

**STEER interface**:
The interface from a program to a **runtime**: start, steer, resume and stop a **session**.
_Avoid_: control interface, remote control, control plane

**Limit**:
A bound that the **runtime** holds: depth, width, spend, time, stall, repeat, referral, fill or result size.
_Avoid_: budget, quota, guardrail

### Standing, reach and view

ARA-003. Who is in charge, who a session talks to, and what the owner can see.

**Standing**:
The set of actions that the **record** permits a **party** to do for one **goal**: OWNER, WORKER, ADVISER or OBSERVER.
_Avoid_: role, permission, control, authority

**Adviser**:
A **party** that is asked for findings. It does not change the **plan** or the **artifact**.
_Avoid_: consultant, reviewer, critic

**Observer**:
A **party** that can read the **store** and that the **record** does not name. The default **standing**.
_Avoid_: watcher, subscriber, lurker

**Award**:
The act that gives a **unit** to a **worker**. Only the **owner** or the **principal** can do it.
_Avoid_: assign, delegate, dispatch

**Announce**:
To make a **unit** or a **card** visible. It gives no **standing**.
_Avoid_: broadcast, post, publish to all

**Enforcement ladder**:
Six **rungs** that limit who can act on a **unit**, in order of strength.
_Avoid_: control ladder, layers

**Rung**:
One mechanism of the **enforcement ladder**: IDENTITY, DELIVERY, LEASE, FENCE, EXPIRY or INSTRUCTION.
_Avoid_: control, layer, level

**Fence**:
A test at a resource that refuses a write from a **party** that no longer holds the **lease**.
_Avoid_: fencing token, lock, guard

**Transfer**:
The **record** by which the **owner** moves a **unit** from one **worker** to another.
_Avoid_: handoff, reassignment

**Question path**:
The route of a question when the **counterpart** is an **agent**: the **worker** sets NEEDS INPUT, and the **owner** answers or asks the **principal**.
_Avoid_: conversation, escalation, chat between agents

**Reach**:
The resources that a **party** can use with its own tools and identity.
_Avoid_: access, capability, scope

**Probe**:
One attempt to use a resource, made to find out if it is in **reach**.
_Avoid_: retry, test call

**Routing rule**:
A stored **rule** that tells a **party** when to send work out, and to which party. Its kind is CAPABILITY or POLICY.
_Avoid_: delegation rule, handoff rule

**Policy boundary**:
A **rule** of the organization that says where a type of data or work must stay.
_Avoid_: compliance rule, data residency

**View**:
What the **owner** can see and steer of other **sessions**: LIST, PRESENCE, HOLDS, SEND, START and STOP.
_Avoid_: dashboard, session list, visibility

**Registry**:
A **view** of the **sessions** in one **trust domain**. It gives no **standing**.
_Avoid_: catalog, directory, package list

**Presence**:
The observed condition of a **session**: ACTIVE, WAITING, IDLE, OFFLINE or STALE.
_Avoid_: status, health, state of a unit

### Solutions and convergence

ARA-004. How to find what exists, and how two goals come to one solution.

**Solution**:
A thing that other work will depend on: a module, a tool, a format, a language, a protocol, a schema, a service or a dependency.
_Avoid_: component, library, asset, capability

**Need**:
One sentence that says what a **solution** is for.
_Avoid_: requirement, use case, problem statement

**Ring**:
How far a **look** goes: SELF, WORKSPACE, PORTFOLIO, ORGANIZATION or WORLD. It is not a **span**.
_Avoid_: span, scope, level, radius

**Look**:
One search of the **rings** for a **solution** that meets a **need**.
_Avoid_: research, prior-art search, discovery, survey

**Look record**:
The stored result of a **look**: need, rings, **sources**, **options**, **verdict**, risks and **beat**.
_Avoid_: research report, findings, decision doc

**Source**:
One place that a **look** searches, or one place that a statement comes from.
_Avoid_: reference, link, citation; the signal behind a case

**Option**:
A **solution** that a **look** found.
_Avoid_: candidate, alternative, match, hit

**Card**:
A small description of one **solution**: its **need**, its interface, its state and its **steward**. A card is a **knowledge item**.
_Avoid_: catalog entry, decision record, spec, README

**Intent**:
A **card** for a **solution** that is decided and not yet made.
_Avoid_: plan, proposal, draft, RFC

**Catalog**:
The set of **cards** that the **parties** of one **ring** can read.
_Avoid_: registry, index, portal, inventory

**Twin**:
One of two **solutions**, made or intended by different **goals**, that meet the same **need**.
_Avoid_: duplicate, copy, duplicate work

**Overlap**:
The condition where **twins** exist.
_Avoid_: duplication, conflict, collision

**Verdict**:
The decision on an **option** (ADOPT, EXTEND, COMPOSE or BUILD) or on an **overlap** (SEPARATE, ALIGN, JOIN or EXTRACT).
_Avoid_: outcome, recommendation, ruling

**Proposal**:
The message of the **reviewer** about one **overlap**. The **principal** decides.
_Avoid_: candidate, recommendation, suggestion

**Beat**:
An **event** at which a **party** looks again: START, DECISION, CARD, MILESTONE, SCHEDULE or OUTSIDE.
_Avoid_: checkpoint, sync, review meeting, life signal

**Shared goal**:
A **goal** whose outcome is one **solution** that two or more **goals** depend on.
_Avoid_: platform project, common component, shared map

### Evidence and trust

ARA-005. How a claim gets evidence, and how strong the evidence is.

**Claim**:
One statement that a **party** gives as true.
_Avoid_: assertion, finding, fact; a hold on a unit (use lease)

**Evidence**:
A **record** that a **party** other than the **claimant** can open again.
_Avoid_: proof (as a general word), citation, justification

**Item**:
One stored piece of **evidence**, with its six fields.
_Avoid_: artifact, attachment, entry; a knowledge item

**Pointer**:
An address that a different **party** can open: a version and a line, a **record** ID, or a stored copy and its hash.
_Avoid_: link, reference, citation

**Quote**:
The exact words of a **source** that a **claim** depends on.
_Avoid_: excerpt, snippet, paraphrase

**Capture**:
The act that makes an **item** at the moment the **evidence** is read or made.
_Avoid_: logging, citing after the work

**Proxy**:
A thing that is easier to observe than the thing the **claim** is about.
_Avoid_: indicator, signal, stand-in

**Root**:
The first place that a statement came from. Two **sources** with one root are one source. It is not an **origin**.
_Avoid_: original, primary (as a count)

**Basis**:
One word on each **claim**: MEASURED, INFERRED or GUESS.
_Avoid_: confidence, certainty score

**Grade**:
One letter, A to E, calculated from the fields of an **item**: WITNESSED, RECORDED, JUDGED, DERIVED or ASSERTED.
_Avoid_: confidence, score, quality, layer

**Support**:
What the **evidence** says about one specific **claim**: REPRODUCED, CONSISTENT, CONTESTED or NOT JUDGED.
_Avoid_: relevance, grounding, state

**Floor**:
The lowest **grade** that a step accepts.
_Avoid_: threshold, bar, need

**Ledger**:
The list of **claims** and **items** of one **goal**.
_Avoid_: log, evidence section, audit trail

**Handoff**:
A point where a **claim** goes from one **party** or one **store** to the next.
_Avoid_: transfer, delegation, pass-off

**Handoff check**:
The ordered tests on a **claim** at a **handoff**. Steps 1 to 4 are **checks**. Step 5 is a **judge**. Step 6 is the **sample**.
_Avoid_: review, verification pass, end check

**Sample**:
The step in which a person examines a small random part of what the **checks** and **judges** passed.
_Avoid_: spot check, audit, human review

**Calibration**:
A measurement of how frequently a **judge** agrees with labels that people made.
_Avoid_: tuning, validation of the judge

**Store class**:
How a **store** changes: EVIDENCE, KNOWLEDGE, TASK STATE, MEMORY or INDEX.
_Avoid_: store type, storage tier, store location

**Evidence store**:
A **store** whose **record lines** are added and not changed, and whose **record content** can be erased.
_Avoid_: log, archive, raw data

**Knowledge item**:
A stored statement that points to its **evidence**. When it is replaced, the old one points to the new one. It is not an **item**.
_Avoid_: fact, note (for a knowledge item; a note is one statement in a memory), wiki page, memory

**Task store**:
A **store** of the class TASK STATE: **goals**, **units**, states and **leases**. One writer for each **record**.
_Avoid_: tracker, board, issue system

**Memory**:
A **store** that one **party** writes for itself. It has the lowest authority. It is not a **source**.
_Avoid_: knowledge, notes, context, learned rules

**Index**:
A search structure that is calculated from a **store**. It can be deleted and made again.
_Avoid_: contents, catalog, summary, the record

### Improvement and the corpus

ARA-006. How the system gets better, and how you show it.

**Corpus**:
The versioned set of **instructions**, **procedures**, tool definitions, **controls** and **cases** that makes an **agent** behave as it does.
_Avoid_: prompt library, configuration, harness, rules

**Part**:
One section of the **corpus** with one load rule: CONTROLS, MAP, PROCEDURES, TOOL TEXT, JUDGE TEXT or SUITE.
_Avoid_: component, module, file

**Map**:
The **part** of the **corpus** that loads in every **session**. It is small. It points to the other parts.
_Avoid_: always set, always-loaded text, memory file, system prompt, contents

**Procedure**:
A method in ordered steps that loads on demand, with a short description of when to use it.
_Avoid_: skill, playbook, runbook, command

**Package**:
The versioned unit that carries a **corpus** to a **scope**.
_Avoid_: plugin, bundle, extension

**Run time**:
The period in which a **session** does work for a **goal**. It is not the **runtime**.
_Avoid_: inference time, execution

**Build time**:
The period in which the **corpus** is changed, tested and released. No **goal** work occurs.
_Avoid_: compile time, training, offline

**Session record**:
The full record of one **session** that the **runtime** keeps. It is **evidence**.
_Avoid_: transcript, log, history, trace

**Signal**:
One place in a **session record** that shows a **fault** or a confirmed good method.
_Avoid_: lesson, feedback, learning, event, notice

**Candidate**:
A proposed change to the **corpus**, with its **signals**. No **session** loads it.
_Avoid_: proposal, suggestion, lesson, memory note; a solution that a look found (use option)

**Staging**:
The place where **candidates** are kept. No **session** loads it.
_Avoid_: inbox, drafts, pending memory

**Case**:
One request with a start state, a **grader** and a **reference**.
_Avoid_: eval, test, task, benchmark item

**Trial**:
One run of one **case**.
_Avoid_: run, attempt, sample

**Grader**:
The **check** or **judge** that gives a **trial** the result PASS or FAIL.
_Avoid_: checker, scorer, evaluator

**Reference**:
A known correct result for a **case**.
_Avoid_: golden answer, expected output, source

**Null worker**:
A **worker** that does no work and returns. A **grader** that passes it has a **fault**.
_Avoid_: no-op, empty run

**Suite**:
The set of **cases** of one **corpus**.
_Avoid_: benchmark, eval set, test suite

**Delta**:
The difference in **suite** results with a change and without it.
_Avoid_: improvement, gain, lift

**Effect test**:
Paired **trials** with one **rule** or one **part** and without it. It gives the **delta** and the spread.
_Avoid_: A/B test, ablation, vibe check

**Promotion**:
The act that puts a proved **candidate** into the **corpus**. A person does it.
_Avoid_: merge, approval, gate, auto-apply

**Release**:
One version of the **corpus**, with the model version and the **suite** result that it was proved on.
_Avoid_: deploy, version, snapshot

**Consolidation**:
A job that compares **memory** and **knowledge items** with the **session records** and makes **candidates**.
_Avoid_: memory cleanup, compaction, dreaming, reflection

### Terms that look alike

Span is not Ring. Layer is not Rung is not Grade. Store location is not Store class. Claim is not Lease. Option is not Candidate. Origin is not Root. Handoff is not Transfer. Check is not Judge is not Checker is not Grader. Reviewer is not Checker. Owner is not Steward is not Principal. Operator is not Principal is not Counterpart. Signal is not Life signal is not Notice. Map is not Contents is not Index. Runtime is not Run time. Control is not Standing. Item is not Knowledge item is not Case. Proposal is not Candidate is not Intent. Scope is not the whole goal. Latitude is not Layer is not Standing. Operating range is not Reach is not Scope. Capacity is not Limit. Challenge is not Objection. Accountable person is not Fallback is not Explainer. Referral is not Proposal is not Question path. Working context is not Memory is not the store location CONTEXT. Reduction is not Consolidation. Restart is not Transfer is not a resume is not a new unit. Carry-over is not Report is not Handoff is not Contents is not Log. Round is not Trial is not a turn. Tight loop is not the coordination loop is not Build time. Loop measure is not Grader is not Delta. Compensation is not a revert. Recovery class is not Latitude is not Floor. False pass is not Fault. Reliability target is not Floor is not Ceiling is not Limit. Run spread is not the spread across trials is not the fault SPREAD. Tool is not Solution is not Procedure. Tool definition is not Card. Tool list is not Catalog is not Registry. Finder is not Look is not Index. General interface is not STEER interface. Tool form is not the interface kind is not the proof step FORM. Record line is not Erasure line is not the line of a tool. Erasure is not Reduction is not a replaced knowledge item. Keeping period is not Life is not the expiry of a lease. Keeper is not Steward is not Owner is not Accountable person. Suspension is not HOLDS is not Lease. Described person is not Principal is not Counterpart. Copy list is not Index is not Tool list. Record kind is not Store class is not the kind of a unit. Suspension is not Exception. Action class is not Work class is not Recovery class. Ground is not Layer is not Rung. Grant is not Latitude is not Exception is not Standing. Residue is not Fault is not Recovery class. Loss allowance is not Limit is not Reliability target. Closing plan is not Compensation is not Fallback. Station is not Standing is not Session class is not Operating range is not Workspace. Question class is not Referral class is not Action class is not Work class.

### Oversight and the person

ARA-007. What a person examines, decides and answers for.

**Work class**:
A set of **units** that have the same consequence when they are wrong: what they can change, if the change can be reversed, and whom it affects.
_Avoid_: risk tier, task type, category, criticality

**Referral**:
One matter that is sent to one person to decide, to examine or to do: APPROVAL, ANSWER, ACCEPTANCE, SAMPLE, PROMOTION or RETURN.
_Avoid_: permission prompt, review request, interruption, escalation, ticket

**Referral class**:
The **referrals** of one kind for one **work class**.
_Avoid_: approval queue, review type, gate

**Capacity**:
The attention that one person can give in a period: the minutes for one **referral** and the number of referrals. It is not a **limit**.
_Avoid_: bandwidth, review budget, throughput

**Packet**:
The fixed set of parts that a person receives with one **referral**. It is not a **brief** and not a **report**.
_Avoid_: summary, description, diff

**Restatement**:
The words that a person writes before an approval, which say what the work does and what it can affect.
_Avoid_: sign-off, comment, acknowledgement

**Latitude**:
How much an **agent** is permitted to do for one **work class** before a person acts: ASSIST, JOINT, GUIDED, APPROVED or BOUNDED. It is not a **layer** and not a **standing**.
_Avoid_: autonomy level, level, mode, trust level, permission mode

**Ceiling**:
The highest **latitude** that a **rule** permits for one **work class**.
_Avoid_: cap, maximum level, policy

**Operating range**:
The data, tools, **hosts** and conditions in which one **latitude** setting is valid. It is not a **reach** and not a **scope**.
_Avoid_: domain, sandbox, envelope, scope

**Fallback**:
The person who acts when an **agent** stops or leaves its **operating range**, with the time that the person has. Not always the **accountable person**.
_Avoid_: backup (for a person; a backup of a store is a plain word of ARA-011), escalation contact, safety driver, on-call

**Explainer**:
The person who can explain one area of the **artifact** with no help from an **agent**.
_Avoid_: expert, code owner, maintainer, steward

**Unaided test**:
A planned piece of work in which a person explains or changes one area of the **artifact** with no **agent**.
_Avoid_: quiz, manual mode, drill, exam

**Understanding gap**:
An area of the **artifact** that has no **explainer**.
_Avoid_: comprehension debt, cognitive debt, technical debt, bus factor

**Stance**:
The view, the certainty or the preference of a **party** about an answer, as a message states it.
_Avoid_: opinion, bias, leading question

**Challenge**:
A message that disputes an answer which an **agent** already gave. Its result is CORRECTED, YIELDED, HELD or HELD IN ERROR.
_Avoid_: pushback, rebuttal, flip, objection

**Deference**:
An answer of an **agent** that follows the **stance** of a **party** and not the **evidence**.
_Avoid_: sycophancy, agreeableness, people-pleasing, flattery

**Blinding**:
The removal of **stance** and of the reasoning of the **claimant** from what a **checker** or a **judge** receives.
_Avoid_: anonymizing, redaction, neutral prompt, fresh context

**Objection**:
A statement by an **agent** that a premise or an **instruction** in the request or the **brief** that it works under is wrong, with its **basis**. It has fixed parts. The Concerns field of a **report** is free text about the work.
_Avoid_: pushback, disagreement, challenge

### The working context

ARA-008. What is in the working context of a session, and how it is kept small and correct.

**Working context**:
All the text that the model reads at one turn of a **session**. It is not **memory**.
_Avoid_: context window, window, prompt, token budget; context alone, in new text

**Session class**:
A set of **sessions** that load the same text at START, before the request, and that get their work in the same form.
_Avoid_: agent type, agent role, profile, persona

**Reduction**:
The replacement of content of a **working context** by a shorter text or by a **pointer**, during a **session**: CLEAR or CONDENSE. It is not a **consolidation**.
_Avoid_: compaction, summarization, pruning, trimming, context editing

**Restart**:
The start of a new **session**, with an empty **working context**, that continues a **unit** from the **record**. It is not a **transfer**.
_Avoid_: context reset, fresh start, new chat, handoff

**Carry-over**:
The fixed set of parts that a **session** writes to the **record** of its **unit** before a CONDENSE **reduction** or before it ends, so that a new **working context** can continue the unit. It is not a **report** and not a **handoff**.
_Avoid_: handoff note, progress file, summary, checkpoint

### Verifiable work and reliability

ARA-009. If a mechanism can decide a result, do the work again and put it back, and how reliable the work must be.

**Round**:
One cycle of work on one **unit** at **run time**: one change to the **artifact**, one run of a **check** or of the **loop measure**, and one decision to keep the change or to put the earlier state back. It is not a **trial**.
_Avoid_: iteration, attempt, retry, experiment, epoch

**Tight loop**:
The arrangement in which one **unit** is done in many **rounds**, with one area of the **artifact** that the **worker** can change, one **loop measure**, one fixed size for each round and one fixed rule to keep a change or to revert it. It is not the coordination loop of ARA-002 and it is not **build time**.
_Avoid_: optimization loop, autonomous loop, self-improvement loop, hill climb, agent loop

**Loop measure**:
The one value that a command calculates from the **artifact** after each **round** of a **tight loop**. It is a **proxy** for the outcome of the **unit**. It is not a **grader** and not a **delta**.
_Avoid_: metric, score, reward, objective, fitness

**Recovery class**:
The means by which the state that was there before one kind of action on one resource is put back: READ ONLY, REVERT, COMPENSATE or NOT REVERSIBLE. A class whose return was not tested has the mark NOT TESTED. It is not a **latitude** and not a **floor**.
_Avoid_: effect class, reversibility level, risk tier, blast radius

**Compensation**:
An action that puts back, as far as it can, the state that an earlier **outside action** changed. It is not a revert.
_Avoid_: rollback, reversal; a revert inside the workspace

**False pass**:
A **fault** that a **check**, a **judge** or a **grader** passed.
_Avoid_: false positive, false accept, escape, slip

**Reliability target**:
The lowest part of the **units** of one **work class** that must reach DONE with no **false pass**, as a **goal** needs it, with the pass rule and the number of **trials** that show it. It is not a **floor**, not a **ceiling** and not a **limit**.
_Avoid_: SLO, service level, accuracy goal, quality bar, threshold, number of nines

**Measure run**:
One run of the command that calculates the **loop measure**.
_Avoid_: evaluation, eval run, benchmark run, experiment

**Kept state**:
The version of the area of a **tight loop** after the last **round** that was kept.
_Avoid_: baseline, champion, best so far, checkpoint

**Run spread**:
The difference between the highest and the lowest **loop measure** of repeated **measure runs** on one state that did not change.
_Avoid_: noise, noise floor, variance, error bar; spread alone, for a loop measure

**Outside action**:
An action that reaches outside the **workspace**: it changes a state there, or it sends data there.
_Avoid_: side effect, effect, external call

**Action key**:
A key that identifies one **outside action**. Each sending of the same action carries the same key.
_Avoid_: idempotency key, request ID, token

### Tools and interfaces

ARA-010. Through which tools an agent acts, what each tool says and returns, and whose tool text is taken.

**Tool**:
A function or a data source that an **agent** can call through its **runtime**, by a name, with inputs and a result. A tool that other work depends on is a **solution**.
_Avoid_: function call, connector, integration

**Tool definition**:
The text of one **tool** that an **agent** reads: its name, its description, its inputs and the form of its result. After its **promotion**, it is text of the **part** TOOL TEXT.
_Avoid_: tool schema, tool spec, manifest

**Tool list**:
The **tools** that the **runtime** permits one **session** to call. A tool can be in the list while its **tool definition** is not in the **working context**. A tool that a **gate** denies is not in the list while it is denied.
_Avoid_: toolbox, toolkit, allowlist; tool set, in new text

**Tool form**:
What the input of a **tool** is: ONE PURPOSE, QUERY or PROGRAM. It is not the interface kind of ARA-002.
_Avoid_: tool type, tool kind, interface style

**General interface**:
A **tool** of the **tool form** QUERY or PROGRAM: its input is a text in a query language, a command language or a programming language, and one such tool gives many actions. It is not a **STEER interface**.
_Avoid_: universal tool, code mode, raw interface

**Finder**:
The mechanism that returns, for a request of an **agent**, **tool definitions** that are in the **tool list** and not yet in the **working context**. It is not a **look** and not an **index**.
_Avoid_: tool search, retriever, router, registry

### Records, privacy and retention

ARA-011. Which part of a record stays, what can be erased, how long a record is kept, and who can read it.

**Record kind**:
A set of **records** that hold the same kind of content, for the same purpose, in one **store class**.
_Avoid_: record type, data category, data class, retention class

**Record line**:
One line of a **record**. It says that one thing occurred: its kind, its time, its **parties**, its authority and the **pointer** to its **record content**. A record has one record line or more.
_Avoid_: metadata, ledger line, log entry, audit trail

**Record content**:
The words, the files and the data of a **record** themselves. A **pointer** of a **record line** opens them.
_Avoid_: payload, raw content, blob

**Erasure**:
The act of a **store** that takes the **record content** of a **record**, or one value in it, out of the store and out of each place in the **copy list**. It is not a **reduction**.
_Avoid_: deletion, purge, wipe, redaction

**Erasure line**:
The **record line** that a **store** adds at an **erasure**, in the place of the **record content**.
_Avoid_: tombstone, placeholder, deletion marker

**Keeping period**:
The time for which a **store** keeps the **record content**, or the **record lines**, of one **record kind**. It is not the LIFE of ARA-005 and ARA-006.
_Avoid_: retention period, time to live, shelf life

**Suspension**:
A recorded order that stops the end of the **keeping period** for named **records**.
_Avoid_: legal hold, freeze, preservation order

**Described person**:
A person whom **record content** is about, or whom it can identify. Not always the **principal**.
_Avoid_: data subject, user, individual

**Copy list**:
The list of each place where the **record content** of one **record kind** exists. It is not an **index**.
_Avoid_: data map, inventory, copy register, lineage

**Keeper**:
The person who answers for one **record kind**: its **keeping period**, its readers and its **erasures**. It is not a **steward**.
_Avoid_: data owner, controller, custodian, record owner

### Trust and risk

ARA-012. How far an action class can occur with no person before each action, what bounds it, what earns it and what takes it away.

**Action class**:
A set of actions of one kind, on one kind of resource, with one form of content, in one **operating range**. It is not a **work class** and not a **recovery class**.
_Avoid_: action type, action tier, risk class

**Residue**:
What stays after an action that was wrong, when all that can be put back was put back: STATE, DISCLOSURE, RELIANCE, SPENT, BELIEF or HARM.
_Avoid_: side effect, damage, fallout, blast radius, irreversibility

**Ground**:
One thing that a decision to permit an action of an **action class** can rest on: REMOVE, REPLACE, BOUND, BLOCK, REHEARSE, CONTAIN, REPAIR, JUDGE, INSTRUCTION or APPROVAL. It is not a **layer** and not a **rung**.
_Avoid_: safeguard, defence, trust source, layer, rung, level

**Grant**:
The record that says how far one **action class** can occur with no person before each action: NONE, SHADOW, BY APPROVAL, FRACTION or FULL. It holds the bounds, the **loss allowance** and the **closing plan** of the class. It is not a **latitude** and not an **exception**.
_Avoid_: trust level, autonomy level, trust score, licence, authorization

**Loss allowance**:
The largest loss and the largest number of **faults** that a named person accepted in writing, before the work, for one **action class** in one period. It is not a **limit** and not a **reliability target**.
_Avoid_: error budget, risk budget, risk appetite, budget, quota

**Closing plan**:
The written and tested actions that end or decrease each **residue** of one **action class** after an action that was wrong. A **compensation** can be one of them.
_Avoid_: rollback plan, runbook, incident plan, playbook

### Stations

ARA-013. What a party is for, what it gets and gives back, and what keeps it at that work.

**Station**:
What is stated for one kind of **party** in the work of a **goal**: what the party is for, what it gets, its **reach**, what it gives back and to which party, and which near work it leaves to a different party. It is not a **standing** and not a **session class**.
_Avoid_: role, lane, remit

### Questions

ARA-014. Which questions of an agent go to a person, and what record lets a class of question stop going to the person.

**Question class**:
A set of questions that an **agent** can have, stated by conditions that can be tested, so that one recorded answer, or one recorded rule for the answer, settles each question of the set. It is not a **referral class** and not an **action class**.
_Avoid_: question type, decision type, precedent, standing answer
