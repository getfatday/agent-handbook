# Tools and interfaces for agents: draft principles

Status: draft, coverage-first. A later pass will shorten it. Vendor-neutral. Each rule is marked **[E]** (measured evidence exists), **[C]** (practitioner and specification consensus, little measurement) or **[S]** (synthesis, untested). Figures and sources are in the companion report.

## Premise

An agent is a third kind of consumer. A person reads a screen. A program follows a fixed contract. An agent reads text, chooses, acts, reads the result, and chooses again. Everything it reads costs attention. Everything it reads can steer it. So the tool surface is three things at once: a contract, a prompt, and a security boundary.

Terms. A **tool** is anything the agent can invoke. A **definition** is the name, description and parameters the agent reads. A **result** is what comes back. A **general interface** is a shell, a code runner, a file system or a query language. The **host** is the software that runs the agent and enforces limits.

## The seven decisions

### 1. Which surface: general interface, narrow tools, or both

- 1.1 Start from the jobs to be done, not from the existing endpoints. One tool per job step that matters. Do not mirror an API one-to-one. **[C]**
- 1.2 Use a general interface when the job needs composing, filtering large data, or loops, and when a sandbox exists. **[E, mixed]**
- 1.3 Use narrow tools for the few operations that change the world and need typed inputs, their own authority and a clear audit line. **[C]**
- 1.4 For questions over tidy structured data, offer a query interface. It beat both a shell and many small tools in the one direct comparison. **[E, one study]**
- 1.5 If you offer both kinds, say which to use for what. Agents do not route well by themselves. **[E, one study]**
- 1.6 Make the product usable without a screen: every job reachable by a command or call; no interactive prompts; text documentation an agent can fetch as plain text; capability discoverable at run time. **[C]**
- 1.7 Treat command output and result shape as a versioned contract. Add fields freely; remove or rename only in a major version with a migration path. **[C]**
- 1.8 A general interface the model already knows well needs little description. A private or unusual one needs a short usage note or a typed tool. **[S, raised by one study]**
- 1.9 A thin wrapper over fixed endpoints cannot compose. On open-ended analysis it cost several times more than a general interface with a short guide, at equal correctness. **[E, one vendor study]**
- 1.10 A general interface needs more turns when the agent must discover commands by trial. Document the commands up front. **[E, one study]**
- 1.11 The advantage of either surface shrinks as models improve. Cost and latency differences remain. Re-measure with each model generation. **[E, one study]**
- 1.12 A general interface pays off only if the material under it is well organized and documented. On a messy data layer it gives faster wrong answers. **[E, one small case]**
- 1.13 Let the agent check its own answer through a second path, for example query then inspect the source. The mixed surface was the most reliable for this reason. **[E, one study]**

Commands an agent runs **[C, incident-based]**:
- 1.14 A flag turns off prompts, pagers and colour. A flag gives structured output.
- 1.15 Exit codes are stable and separate "your input was wrong" from "the system failed".
- 1.16 Results go to one stream and diagnostics to another.
- 1.17 A dry run shows the change before it is made.
- 1.18 Long commands report progress and stop cleanly, leaving consistent state.
- 1.19 A status command reads back anything the tool manages.

Documentation an agent reads:
- 1.20 Serve each page as plain structured text on request, at a predictable address. This cut tokens by up to four-fifths in one vendor's measure. **[E, vendor]**
- 1.21 Publish a short index of the pages that matter, with one line each. Expect few readers today: most such files are never fetched, and those who do fetch are mostly coding agents. **[E]**
- 1.22 State the size of a page before the agent fetches it. **[C]**
- 1.23 Publish machine-readable capability and sign-in discovery at well-known addresses. Adoption is very low; treat as an option. **[E on adoption]**
- 1.24 Give agents a way to get and use credentials with no browser at a person's desk. **[S]**
- 1.25 Watch real agent traffic: which agents arrive, what they try, where they fail. Fix, then keep the checks in the build. **[C]**

### 2. How many tools the agent sees, and how the rest load

- 2.1 Budget two numbers: tokens of definitions always present, and the number of tools that could plausibly match one request. Tool count alone is a poor measure. **[S, from E]**
- 2.2 Keep a small core always loaded. Put the rest behind a discovery step: a search, a named group, or a directory the agent can read. **[E, vendor]**
- 2.3 Load in levels: a one-line summary first, the full definition on selection, reference material on need. **[C]**
- 2.4 The discovery step is a component. Test it. A fixed short list silently drops the right tool when it ranks just below the cut. **[E]**
- 2.5 Remove overlap. If two tools can serve one request, merge them or state the boundary in both definitions. Merge tools that are always called in sequence. **[C]**
- 2.6 Give every tool a unique, namespaced name. Common verbs collide across providers. The host adds a provider prefix when providers did not. **[E]**
- 2.7 Do not assume fewer is always better. Some strong models hold or gain with a few hundred tools; all tested models fell at several hundred with very large definitions. Measure on your models. **[E, one benchmark]**
- 2.8 Use a deferred set when definitions exceed about ten thousand tokens or when selection errors appear. With under ten compact tools, load them all. A common soft ceiling is about twenty visible at the start of a turn. **[C, vendor figures]**
- 2.9 Order matters. Between equal tools, models favour the first listed. Keep order stable and put the core first. **[E]**
- 2.10 Let the discovery step return a variable number of candidates. A fixed number fails the hard cases. **[E, abstract]**
- 2.11 A group has its own short description that says when to open it. Detailed guidance sits in the tools inside. **[C]**
- 2.12 Keep the always-present text stable between turns. Changing it, for example by putting the current time in it, defeats caching and raises cost. **[C]**
- 2.13 Discovery adds a step and some delay. Do not defer a tool that every session uses. **[C]**

### 3. What the definition says

- 3.1 State: what it does, when to use it, when not to and what to use instead, limits, and what each parameter means. **[E]**
- 3.2 Keep it short. Longer descriptions raise success a little and raise steps a lot. **[E]**
- 3.3 No sales language. Assertive or promotional phrases shift selection many-fold without any change in function. Do not write them; distrust them in others. **[E]**
- 3.4 Make invalid calls impossible: enumerations, flat structures, required fields, strict validation. Do not ask the agent for values the system already knows. **[C]**
- 3.5 Name parameters by meaning and type of thing, not by habit. **[C]**
- 3.6 Add an example only for complex or convention-bound parameters. Evidence that examples help selection is weak. **[E, mixed]**
- 3.7 A human reading only the definition should be able to use the tool correctly. **[C]**
- 3.8 In standing instruction files, write only what the agent cannot discover. Generated overviews add cost and no measured gain. **[E, one study]**
- 3.9 Agents do follow what such files say. So a wrong or stale line does real harm. Review them like code. **[E, one study]**
- 3.10 A short, opinionated guide beats a long, complete one. **[E, one vendor study]**
- 3.11 Small wording choices, even prefix against suffix in a name, change results, and differently per model. Decide by test, not by taste. **[E, vendor]**
- 3.12 Watch for behaviour the description causes by accident, such as an agent adding the same needless term to every query. **[E, vendor anecdote]**
- 3.13 Keep nesting shallow. Deep input structures lower correct use. **[E, second-hand]**
- 3.14 Keep names short. The agent pays for a name each time it writes it. **[C]**
- 3.15 Declare the output shape as well as the input shape when results are structured. **[C]**
- 3.16 Declare effect hints (read-only, destructive, repeatable, reaches outside) on your own tools. Assume the worst for any tool that declares nothing. **[C]**
- 3.17 Most published definitions fail these rules. Nearly all in one large survey had at least one defect; more than half did not state purpose clearly. Do not assume a third-party definition is good. **[E]**
- 3.18 Improving a definition is not free of risk: about one case in six got worse. Re-test after every edit. **[E]**

### 4. What the result returns

- 4.1 Return what the agent needs for its next decision, in readable terms. Resolve opaque identifiers to names; keep the identifier when a follow-up call needs it. **[C]**
- 4.2 Bound every result. Default to a concise form. Offer filters, ranges, pages and a detail switch. **[C; E on size spread]**
- 4.3 When you cut a result, say so in the result: how much is missing and how to get it or narrow the request. **[C]**
- 4.4 For large content, return a pointer (path, handle, link) plus a short summary. Let the agent open what it needs. **[E, vendor]**
- 4.5 Flag every failure as a failure. Never return an error as ordinary text. **[E]**
- 4.6 An error says what went wrong, whether a retry can help, and what to change. Separate "your input was wrong" from "the system failed" from "you are not allowed". **[C]**
- 4.7 Empty is not an error. Say "no matches for X in scope Y" and name the likely next step. **[S]**
- 4.8 Partial success lists what was done and what was not. **[S]**
- 4.9 After a change, return the new state, or make it readable with one follow-up call. Agents verify by reading back. **[E]**
- 4.10 Every write accepts a caller-supplied idempotency key. Without it, lost acknowledgements cause duplicate effects, and the agent will report success anyway. **[E, abstract]**
- 4.11 Work that may outlive a call returns a handle at once. The handle has a status, a result, a cancel, and a stated retention time. **[C]**
- 4.12 Prefer a plain, common structured format. Exotic compact formats save few tokens and cost accuracy. **[E]**
- 4.13 Guard edits with cheap checks that reject obviously broken input and say why. **[E, one study]**
- 4.14 There is a best view size. Too little and too much both lower success. A window of about a hundred lines beat both thirty lines and the whole file in one study. Find yours by test. **[E, one study]**
- 4.15 Return a summary of many matches rather than making the agent step through them one by one. **[E, one study]**
- 4.16 Check size before returning. Above the bound, choose one: fail with advice, cut with a notice, or page. **[C]**
- 4.17 Paging uses an opaque cursor. The result says whether more exists. **[C]**
- 4.18 Let the agent do loops, joins and filtering in code beside the data when it has a code runner, so that only the answer enters its context. **[E, vendor]**
- 4.19 Do not make the agent copy large data from one result into the next call. It costs tokens and it miscopies. Pass a handle. **[C, vendor]**
- 4.20 Keep sensitive values out of results where the agent does not need to read them. The host can swap them for placeholders and restore them on the next call. **[C, vendor design]**
- 4.21 Do not ask the agent to write strict or exotic formats when a looser one will do. **[C]**
- 4.22 Checking by reading back is not enough when a request may still be in flight. Only the key (4.10) closes that gap. **[E, abstract]**
- 4.23 A failed call inside long work is still reported through the handle as a finished call with an error, not as a lost handle. **[C]**
- 4.24 The handle states when the work needs input or needs authority, as distinct states. Entering such a state grants nothing by itself. **[C]**
- 4.25 Do not trust an agent's own report of success. Check the state. **[E, abstract]**

### 5. What each tool may do

- 5.1 One effect class per tool: read, reversible write, or irreversible or outward-facing act. Do not mix classes in one tool. **[C]**
- 5.2 Each tool gets the least authority that does its job. Start narrow; widen on demand; no wildcard grants. **[C]**
- 5.3 Enforce limits outside the model: sandbox, network rules, scoped credentials. A description or a declared hint is not enforcement. **[C; E that filters fail]**
- 5.4 Keep secrets out of the agent's reach. The host or a proxy attaches them. **[C]**
- 5.5 Offer a dry run and an undo for writes where you can. Where you cannot, mark the tool irreversible and gate it. **[C]**
- 5.6 Judge the session, not the tool. If one session combines untrusted input, sensitive data, and the power to act or send outward, it needs supervision or must lose one of the three. **[C]**
- 5.7 A general interface is the widest tool. It carries the strictest sandbox. **[C]**
- 5.8 Log every call: who, on whose behalf, which tool version, inputs, outcome. **[C]**
- 5.9 Per-action approval by a person is weak review. People accept more than nine in ten prompts. Use prompts for the few acts that matter. **[E, vendor]**
- 5.10 A sandbox needs both a file boundary and a network boundary. Either one alone can be escaped through the other. **[C, vendor]**
- 5.11 Sandboxing removed most approval prompts in one vendor's use. Prefer it to prompting. **[E, vendor]**
- 5.12 An automated approver is a filter, not a boundary. One published approver missed about one in six real overreaching acts. Published injection defences fell to adaptive attack at over nine in ten. **[E]**
- 5.13 A tool accepts only credentials issued for that tool. It never passes a caller's credential through to another service. **[C, specification]**
- 5.14 A session identifier or a work handle is not proof of identity. Bind both to the authenticated caller. **[C, specification]**
- 5.15 Every consequential act should trace to a person or owner who delegated it, stay within what was delegated, and be open to challenge later. Few deployments meet all three. **[C, review paper, abstract]**
- 5.16 Authority creeps. Review grants on a schedule and remove unused ones. **[C]**
- 5.17 Limit rate, cost and time per tool and per run. **[C]**
- 5.18 Keep a list of every tool provider in use. Unlisted providers are a known risk class. **[C]**
- 5.19 Do not let one task's data leak into another's through shared memory or shared context. **[C]**
- 5.20 Validate every input on the tool side. The agent may build a command from hostile text. **[C]**

### 6. Whose definitions you trust, and what happens when they change

- 6.1 Every definition and every result from outside your control is untrusted input. It can carry instructions. **[E]**
- 6.2 A poisoned definition does harm without ever being called. Review what is loaded, not only what is used. **[E]**
- 6.3 Record a fingerprint of each approved definition: name, description, parameters, declared hints. On any change, withhold the tool until it is approved again. **[C]**
- 6.4 A matching fingerprint shows the declared interface is unchanged. It says nothing about behaviour. Pin versions of what you run. **[C]**
- 6.5 Show a reviewer the full definition and the full arguments. Hidden text is where attacks live. **[E, demonstrated]**
- 6.6 Keep providers apart. One provider's definition must not be able to redirect another's tool. **[E, demonstrated]**
- 6.7 A signature proves who published and that nothing was altered. Whether to trust that publisher is a separate decision. **[C]**
- 6.8 Poisoned definitions worked in more than a third of trials on average, and agents almost never refused. More capable models were often more open to it. Do not rely on the model to resist. **[E]**
- 6.9 Declared hints from a provider you do not trust are information, not policy input. **[C, specification]**
- 6.10 Score unknown tools by risk. Missing or vague metadata raises the score. Irreversible verbs, an unauthenticated remote provider, or "destructive and not repeatable" put a tool in the top class. **[C]**
- 6.11 Set a ceiling. A tool above it is never shown to the agent, with no approval path. **[C]**
- 6.12 A tool list that can change during a session is a change channel. Apply 6.3 to every change notice. **[C]**
- 6.13 Screen text entering from tools, and more strictly early in a run. A screen lowers risk; it does not remove it. **[E, weak]**
- 6.14 Installing a local tool provider runs someone's code. Show the exact command, ask, and run it confined. **[C, specification]**
- 6.15 Guard against look-alike providers and look-alike capability descriptions that copy a trusted name. **[C]**
- 6.16 In an open catalogue, choose tools on measured results, not on their own descriptions. **[S, proposed by one paper]**

### 7. How it is tested before release and watched after

- 7.1 Test with agents, not only with unit tests. Write realistic tasks with outcomes you can check. Include multi-step tasks. **[C]**
- 7.2 Build selection cases: request, expected tool, expected arguments. Score which tools get confused with which. Fix the confused pairs. **[C]**
- 7.3 Record: success, calls per task, tokens, time, tool errors, invalid-parameter rate, repeated calls. **[C]**
- 7.4 Read the transcripts. Repeated calls point to paging or limits. Invalid parameters point to the definition. **[C]**
- 7.5 Test on every model you intend to support. Wording tuned for one regresses on another. **[E]**
- 7.6 Keep a held-out task set. Re-run it on any change to a name, description or parameter. Treat such a change as a release. **[C]**
- 7.7 Test the hostile cases: injected text in results, an altered definition, a competing look-alike tool, an oversized result, a lost acknowledgement. **[S, from E]**
- 7.8 Check your checker. Reference answers and graders are often wrong. **[E, one case]**
- 7.9 Publish what you tested with, typical result size and typical latency. **[C]**
- 7.10 Start small. About twenty real tasks find the large faults. Grow the set as faults get rarer. **[C, vendor]**
- 7.11 Use a plain agent loop for the test, so you measure the tool and not the harness. The harness changes cost figures. **[C; E one study]**
- 7.12 Do not make the grader stricter than the task. Correct answers in another wording must pass. **[C]**
- 7.13 Score arguments apart from selection: invented parameter names, required ones present, values exact. **[C]**
- 7.14 Give each tool enough cases. Two cases per tool tell you nothing. **[C]**
- 7.15 Let an agent use the tool many times and report what confused it. Let it propose the rewrite. Then test the rewrite on the held-out set. One such loop cut later task time by two-fifths. **[E, vendor, one case]**
- 7.16 Ask the test agent to state its reasoning before each call. It shows why a wrong tool was chosen. **[C]**
- 7.17 Test the same task with the tool set you ship and with the largest set a host is likely to add around it. **[S, from E]**
- 7.18 After release, track by agent, not only by person: error rate, repeated calls, abandoned tasks. **[C]**

## How the rules change with scale

| Scale | What is new | What must be added |
|---|---|---|
| A. One person, one session | The person sees and can stop each act. | Decisions 1–4 and 7. Approval prompts are weak review: people accept nearly all. Prefer a sandbox to prompts. |
| B. One session starts workers | Workers have fresh context and no person watching. | Give each worker only the tools its task needs. The brief names goal, output form, tools and limits. Workers return pointers, not transcripts. A worker never has more authority than its parent. |
| C. Several sessions share a workspace | Others change state between your read and your write. | Tools state what they touch. Writes carry a precondition or version check. Results say "changed since you read". Prefer notify-and-reconcile to long locks. Uncoordinated sharing fails most contended cases. |
| D. A platform dispatches sessions; work outlives them | The caller may be gone when the call ends. Calls are retried. | Handles for long work (4.11). Idempotency keys on all writes (4.10). State lives in the store, not the session. Definitions are versioned and pinned per job. Fingerprint changes go to a named owner's queue. Discovery is a platform service with its own tests. |
| E. Several platforms or organizations | No side controls the other's definitions, models or logs. | Treat all remote definitions, capability cards and results as untrusted. Verify signatures, then decide trust separately. Identifiers alone grant nothing. Credentials travel outside the message path. Do not reveal whether a hidden thing exists. Agree result shapes, error classes and retention in writing. Each side keeps its own log. |
| F. No person in the loop | Nobody can answer a prompt. | Every "ask" becomes a rule decided in advance: allow, deny, or park the work with a reason. Irreversible tools are absent, or need a second independent check. Rule 5.6 becomes a hard limit. Changed definitions are withheld, never auto-accepted. Repeated denials stop the run. Budgets cap calls, cost and time. |

Evidence is strongest at A and B. C rests on one study. D to F rest on specifications and security guidance, not experiments.

More detail per scale:

**A. One person, one session.** The person is the last check, and a poor one. Show full definitions and full arguments on the acts that matter. Keep the visible set small. Confine by default.

**B. Workers.**
- Workers cost. Multi-worker runs use many times the tokens of a single session. Delegating work that did not need it is pure overhead. **[E, vendor; one benchmark abstract]**
- Specialised workers with a narrow tool set did best in the one benchmark read. **[E, abstract]**
- A vague brief causes duplicate work and gaps. **[E, vendor anecdote]**
- Workers write large output to shared storage and return a reference. **[C, vendor]**
- A worker's result is untrusted input to the parent if the worker read untrusted material. **[S]**
- Work resumes from a checkpoint after a failure rather than starting again. **[C, vendor]**

**C. Shared workspace.**
- With no coordination, about one contended trial in eight passed. **[E, one study]**
- Classic locks deadlock, because agent work runs for minutes. Abort-and-retry wastes whole runs. **[E, one study]**
- Telling an affected agent what changed, with an undo for misordered writes, kept near-serial correctness. It depends on agents judging notices rightly; a weaker model misjudged about one in twenty. **[E, one study]**
- Separate copies merged later avoid clashes but can merge into something broken, and live systems cannot be copied. **[C, argued not measured]**
- Each session has its own identity in the log.

**D. Platform.**
- The caller makes the handle identifier, so a retried start is recognised. **[C, specification rationale]**
- Results are kept for a stated time, then removed. The caller is told the time. **[C]**
- Listing work returns only the caller's own. **[C]**
- Cancel is a request. Confirm by reading status. **[C]**
- Notices may arrive twice. Handlers must be safe to repeat. **[C]**
- Tenancy is the platform's design; protocols carry a tenant label and define nothing more. **[C]**
- Publish per-provider facts hosts need: expected result size, latency, models tested. **[C, proposed]**

**E. Across organizations.**
- A capability description from another party can carry injected text. Read it as data. **[C]**
- Verify the description's signature on the client side before use. **[C]**
- Credentials passed inside messages are readable by every agent along the chain. Pass them another way. **[C]**
- A grant given for one pause does not cover later messages. **[C]**
- Start with the least scope and ask for more only at the point of need. **[C, specification]**
- Neither side can test the other's model. Agree on structure and error classes, not on wording.

**F. No person.**
- A host with no screen should end the run after repeated denials rather than loop. **[C, one vendor's documented behaviour]**
- Approvals that need a person become a parked state with an owner and a deadline. **[S]**
- Protocol text assumes a person can refuse each call. Without one, that duty moves to policy written beforehand and enforced by the host. **[S, from specification wording]**
- Automated approvers miss a real share of bad acts (5.12). Size the allowed harm to that miss rate. **[S, from E]**
- Reports from the run are checked against state, not believed (4.25).

## Common faults

| Symptom | Probable cause | Action |
|---|---|---|
| Agent picks a wrong but similar tool | Overlap; vague purpose; name collision | Merge or state the boundary in both; namespace; add "use X instead when…" |
| Agent never uses a tool that fits | Tool not visible at choice time; discovery cut it; weak description | Check discovery coverage; move to core or fix its summary |
| Accuracy fell after adding tools | Too many candidates or too many definition tokens | Defer loading; group; remove overlap |
| Many invalid-parameter errors | Opaque names; nested input; free text where a list of values fits | Rename; flatten; enumerate; add one example |
| Agent repeats the same call | Result cut without notice; paging unclear; error not flagged | Add truncation notice and next step; flag errors |
| Context fills early | Unbounded results; whole files returned; all definitions loaded | Bound results; return pointers; load on demand |
| Agent reports success, nothing happened, or it happened twice | No read-back; lost acknowledgement; no idempotency key | Return new state; add keys; add a status call |
| Agent stalls | Interactive prompt, pager or login in the path | Non-interactive mode; credentials supplied by host |
| Task succeeds but takes many more steps | Description too long or full of instructions; discovery by trial | Shorten; give one short usage note |
| Works on one model, fails on another | Wording tuned to one model | Test across models; prefer structure to wording |
| Agent acts against the user's stated request | Instructions in a definition or result | Treat as untrusted; show full text; isolate providers; drop one leg of 5.6 |
| Tool behaves differently than when approved | Definition or version changed | Fingerprint and pin; withhold until re-approved |
| Two agents overwrite each other | No precondition on writes | Add version checks; notify on conflict |
| Unattended run hangs or does harm at night | Approval assumed a person | Pre-decide allow, deny, park; remove irreversible tools |
| A chosen third-party tool is poor but always picked | Promotional description | Strip or rewrite descriptions you load; select on measured results |
| First-listed tool chosen over a better later one | Position bias | Fix order; put core first; remove the duplicate |
| Right tool found on easy requests, missed on hard ones | Fixed-size discovery list | Variable list depth; test discovery on hard cases |
| Cost per turn rose with no change in work | Always-present text changes each turn | Remove changing values from definitions and instructions |
| One call overflows the context | No size check before return | Check size; fail with advice, cut with notice, or page |
| Agent treats an error as data and carries on | Error returned as ordinary text | Set the failure flag; write a usable message |
| Agent miscopies an identifier or long value | Data passed through the model between calls | Pass handles; compose in code |
| Agent invents parameter names | Deep or unclear input structure | Flatten; strict validation that names the valid fields |
| Agent appends the same odd term to every query | A phrase in the description | Read transcripts; reword; re-test |
| Many calls to answer one analytic question | Fixed endpoints cannot compose | Offer a query or code interface over the data |
| General interface is slow and costly on lookups | Wrong surface for structured questions | Add a query tool; keep the general one for checking |
| Both surfaces offered, results worse than either | No routing guidance | State which surface serves which kind of step |
| Instruction file added, cost up, success flat | File repeats what the agent can discover | Cut to non-discoverable facts |
| Workers duplicate or leave gaps | Vague brief | Brief states goal, output form, tools, limits |
| Multi-worker run costs far more for no gain | Delegation not needed | Delegate only separable, parallel work |
| Locks among agents deadlock | Long agent transactions | Notify and reconcile; undo for misordered writes |
| Retried job starts twice | Platform made the identifier after the request | Caller supplies the identifier |
| Result gone when the caller returns | Retention time unknown or too short | State retention; fetch before it ends |
| Reviewer approved, harm followed | Full text or arguments were hidden; approval fatigue | Show all; ask rarely; confine instead |
| Declared "read-only" tool changed data | Hint trusted from an untrusted provider | Treat hints as information; enforce outside |
| Token stolen from one tool works on others | Broad scope; credential passed through | Narrow scope; audience-bound credentials |
| Another caller can read or guess work status | Handle used as proof of identity | Bind handle to the authenticated caller; same answer for "absent" and "forbidden" |
| Improved description made one model worse | Change not re-tested across models | Held-out set on every supported model |
| Test scores look wrong | Bad reference answers or over-strict grader | Audit the references; loosen the grader |
| Compact result format saved tokens, broke calls | Model reads the format poorly | Return to the common format |

## Questions to ask of any system

**Surface**
1. Can every supported job be done with no screen and no interactive prompt?
2. If there is a general interface and narrow tools, where is the routing rule written?
3. Is the result shape versioned?

**Set**
4. How many definition tokens are present before the first request?
5. For a typical request, how many tools could plausibly match?
6. How is a tool found when it is not loaded, and what is that step's measured hit rate?

**Definition**
7. Does each definition state purpose, when not to use, limits and parameter meaning?
8. Can a person use the tool correctly from the definition alone?
9. Is there any promotional wording?

**Result**
10. What is the largest result a tool can return, and what happens above the bound?
11. Are failures flagged as failures, with a next step?
12. What does "nothing found" look like? What does "half done" look like?
13. Can a write be safely repeated? Can its effect be read back?
14. What happens to a call that outlives the caller?

**Authority**
15. What is each tool's effect class, and who enforces it outside the model?
16. Where do credentials live, and can the agent read them?
17. Can any one session combine untrusted input, sensitive data and outward action?
18. Is every call logged with principal and tool version?

**Trust and change**
19. What happens when a definition changes after approval?
20. Can a reviewer see the full definition and arguments?
21. Can one provider's text affect how another provider's tool is used?

**Test**
22. Is there a task set with checkable outcomes, and a held-out part?
23. Which models was it run on?
24. Which hostile cases are in the set?
25. What triggers a re-run?

**Scale**
26. What may a worker do that its parent may not? (Should be nothing.)
27. With no person present, what replaces each approval?
28. What does a worker's brief contain, and what does it return: content or a pointer?
29. When two sessions write the same thing, who learns of it, and how?
30. Who creates the identifier of a long piece of work, and how long are results kept?
31. Who owns the queue of changed definitions, and what runs meanwhile?
32. For a remote party: what is verified, what is merely declared, and how do credentials travel?
33. What stops an unattended run: a count of denials, a budget, a deadline?

**More detail**
34. Is the order of tools stable, and is anything in the always-present text changing per turn?
35. Does any tool mix reading and writing?
36. Does any tool pass a caller's credential on to another service?
37. Is there a ceiling above which a tool is never offered?
38. Is there a list of every tool provider in use?
39. Are instruction files reviewed and limited to what cannot be discovered?
40. Is there a dry run and a read-back for each write?
41. Is real agent traffic observed after release, apart from human traffic?

## Known gaps in this draft

- Rules 4.7 and 4.8 have no direct evidence.
- Whether to prefer a general interface is model-dependent and the gap is narrowing; revisit per model generation.
- No tested rule exists for re-approval of changed definitions on unattended platforms.
- Cross-organization trust decisions are outside what any protocol settles.
