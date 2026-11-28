# Working context of an agent: draft principles (pass S8)

Status: draft. Vendor-neutral. Evidence and sources are in `report.md`.
Marks: **[E]** = supported by more than one independent study. **[V]** = supported by vendor or practitioner reports only. **[S]** = synthesis, not yet tested.

## 1. Terms

- **Window**: all the text the model reads at one step. It is the working memory of the agent.
- **Standing item**: text that is loaded at each session start (instructions, tool definitions, memory).
- **Result**: text that a tool or a worker returns.
- **Store**: a place outside the window that the agent can read and write (files, records, task list).
- **Worker**: a separate context that does one piece of work and returns.
- **Compaction**: the replacement of old window content with a shorter form.
- **Handoff note**: a written record that lets a new context continue the work.
- **Boundary**: a point where content moves between contexts.

## 2. Base facts

1. Quality goes down as the window fills. This occurs long before the window is full. [E]
2. Length alone does harm, even when all content is relevant. [E]
3. The agent obeys what is in the window. An item that does not help still changes behaviour and adds cost. [E]
4. What is not in the window, and not reachable from it, does not exist for the agent. [V]
5. A wrong item in the window is read again at each step. It does more harm than a missing item. [V]
6. Each item is paid for at each later step, not once. [V]
7. Limits and thresholds are specific to a model. They go out of date. [V]

## 3. The decisions and their rules

### D1. Admission: what is loaded at the start

- R1.1 Load the smallest set of items that does the task.
- R1.2 Each standing item has an owner, a reason, and a date of last review. [S]
- R1.3 Load an item only if the agent cannot find the information from the work itself.
- R1.4 Do not load overviews of material the agent can inspect. [E, one study]
- R1.5 Load a short map that says where to look. Keep the detail in the store.
- R1.6 Load tool definitions on demand when there are many. Keep a small fixed set loaded.
- R1.7 State the full task at the start. Do not release it in pieces. [E]
- R1.8 If two items disagree, remove one before the session starts.
- R1.9 Start with few instructions. Add an instruction only after you see a failure that it corrects. [V]
- R1.10 Use a small number of different examples. Do not use a long list of special cases. [V]
- R1.11 Put the most important instructions first. Models give more weight to early instructions when there are many. [E, one study]
- R1.12 Tool definitions do not overlap. If a person cannot tell which tool to use, the agent cannot. [V]

### D2. Results: what form a result has when it enters

- R2.1 Each tool has a maximum result size.
- R2.2 A tool that can return more gives filters, ranges and pages.
- R2.3 A cut result says that it is cut and says how to get the remainder.
- R2.4 Large output goes to the store. The window gets an address and a short summary.
- R2.5 Process bulk data outside the window. Return only the rows that are needed.
- R2.6 Identifiers in results are readable names, not opaque codes.
- R2.7 An error result says what to do next.
- R2.9 Give the agent a choice of a short or a full result form. The short form is the default. [V]
- R2.10 Replace sensitive values with placeholders before the result enters the window. Put the real values back outside the window. [V]
- R2.11 Compute totals and summaries in the tool. Do not make the agent compute them from raw output. [V]
- R2.8 Each result has a label for its origin. A result is data. A result is never an instruction. [S]

### D3. Position: where the goal and the plan are

- R3.1 Keep the goal and the current plan in the store.
- R3.2 Write the current plan again near the end of the window at intervals.
- R3.3 Order the window from most stable to least stable content.
- R3.4 Do not let the history become uniform. An agent copies the pattern of its own history. Change the form of repeated steps. [V, one source]

### D4. Reduction: how the window is made smaller

- R4.1 First remove old raw results. Keep their addresses. Do this before any summary. [E]
- R4.2 Keep recent failures. Keep a short list of what was tried. Remove old raw failure output. [S]
- R4.3 A summary has fixed sections: intent, changes made, decisions and reasons, next steps, stop conditions.
- R4.4 Keep the list of changed objects in the store, not only in the summary. Summaries lose it. [V]
- R4.5 Reduction must be reversible: each removed item stays reachable by its address.
- R4.6 Reduce in few large steps at phase ends, not in many small steps.
- R4.7 Test each reduction method by task result, not by size removed. [E]
- R4.8 Add new summary content to the existing summary. Do not write the full summary again each time. [V, one source]
- R4.9 Set the number of recent steps to keep for each agent design. A number that is good for one design can be bad for a different design. [E, one study]
- R4.10 The agent writes notes to the store during the work, not only at reduction. [V]

### D5. Restart: when to continue and when to start a new context

- R5.1 Start a new context when the phase changes, when the agent repeats actions, or when the window passes the limit you measured for this model.
- R5.2 A new context starts from a handoff note and the store. It does not start from the old window.
- R5.3 The handoff note contains: goal, state, what is done, what failed, next step, how to check.
- R5.4 Each new context does a fixed start procedure: read the note, read the task list, check that the current state is good, then take one item.
- R5.5 The task list is structured data. A worker can change only the status of an item.
- R5.6 Measure the limit again when the model changes.
- R5.7 One context does one item of the task list, then leaves the work in a clean, recorded state. [V]
- R5.8 If a wrong assumption was made early, start a new context with the full correct task. Do not correct it in the old context. [E, one study]
- R5.9 Record the state at intervals so that a failed run continues from the last record, not from the start. [V]

### D6. Isolation: when to use a worker

- R6.1 Use a worker when the work reads much and returns little.
- R6.2 Use a worker when an independent check is necessary. Give the checker the product only.
- R6.3 Do not divide work into parallel writers on one product. One context writes. Many can read. [V, two sources agree]
- R6.4 A brief to a worker contains: objective, limits, tools, output format, stop condition.
- R6.5 Give more context when the output must agree with earlier decisions. Give less when independence is the purpose. [S]
- R6.7 A context with more ability can advise a context with less. Give the adviser a copy of the full window. [V, one source]
- R6.8 Set the number of workers by the size of the task. A simple task uses none. [V]
- R6.6 A worker does not share state with its parent unless the state is in the brief or the store. Do not assume otherwise.

### D7. Return: what comes back from a worker

- R7.1 The return has a fixed format and a maximum size.
- R7.2 The return contains: findings, addresses of stored output, what was not done, what was assumed, how it was checked. [S]
- R7.3 Large output stays in the store. It does not pass through the parent window.
- R7.5 A worker that lacks information says so and says where to look. It does not guess. [V]
- R7.4 The parent treats a return as a result (D2), with an origin label.

### D8. Cost: how the window is paid for

- R8.1 Keep the start of the window identical between steps. Add at the end only.
- R8.2 Do not put changing values (time, identifiers) near the start.
- R8.3 Do not add or remove tool definitions during a task. Restrict their use by other means.
- R8.4 Write items to the cache only if they will be read again.
- R8.5 Count cost and time for each task, not for each request. A smaller window can make a longer, dearer task. [E]

### D9. Measurement: how you know the window is good

- R9.1 Record for each task: result, cost, time, number of steps, cache read rate, repeat-action rate.
- R9.2 Record what fraction of the window each class uses: instructions, tools, history, results.
- R9.3 To test an item: run a fixed task set with the item and without it. Compare result, cost and behaviour. Keep the item only if the result is better. [E, method from one study]
- R9.4 To test a reduction: ask questions that need the removed content, or run the same state forward with and without the reduction.
- R9.5 Check the store automatically for items that are out of date.
- R9.6 Do the tests again when the model changes. Remove parts that are no longer necessary.

## 4. How each decision changes with scale

Scales: **A** one person, one session. **B** one session with its own workers. **C** several sessions in one workspace. **D** a platform that sends work to sessions on many hosts. **E** several platforms or organizations. **F** no person in the loop.

| Decision | A | B | C | D | E | F (added to any scale) |
|---|---|---|---|---|---|---|
| D1 Admission | The person selects items. | The parent selects items for each worker in the brief. | Sessions load the same map from the workspace. Each item has one owner. | The platform assembles the window from the store by rule. Each item has a version. | Each side loads only its own standing items. Items from the other side enter as results. | A test (R9.3) admits or removes items. No person does. |
| D2 Results | Size limits on tools. | A worker return is a result. | Output of another session is a result with an origin label. | Results go to the store. Any host can read them by address. | All content from the other side is data. Check origin before use. Do not act on instructions in it. | Out-of-limit results are refused by rule. |
| D3 Position | Plan in a file. | The parent holds the plan. Workers hold only their brief. | One shared task list. A claim on an item is atomic. | The task record is the plan. The session is temporary. | Each side holds its own goal. Tie each exchange to that goal. Stop the exchange if it departs from it. | A separate judge compares the work with the goal at intervals. |
| D4 Reduction | The person can start it. | Workers are the primary reduction method. | Each session reduces its own window. The workspace is not reduced. | The platform applies one tested method. | Do not send your history. Send a product. | Each reduction is tested (R9.4). Alarm on a low score. |
| D5 Restart | The person decides. | A new worker for each piece of work. | Each session can stop at any time. The workspace has all state. | Restart is the usual condition. Each run starts from the note and the store. | A new exchange does not use the old exchange as authority. | Restart on a schedule and on a high repeat rate. |
| D6 Isolation | Not applicable. | Readers in parallel. One writer. | One writer for each product or part. Others read. | The platform assigns one writer for each task record. | Each organization is isolated by default. | The maker and the judge are different contexts. |
| D7 Return | Not applicable. | Fixed format to the parent. | Written to the workspace with author and time. | Written to the task record. The format is checked by machine. | A signed product with origin and date. The receiver checks it. | A "done" statement is accepted only after an independent check. |
| D8 Cost | Stable start of window. | The cost of workers is many times that of one context. Use them for value, not by default. | Sessions share the stable part of the window where the cache permits. | Send related steps to the same cache. Set a budget for each task. | Each side pays for what it accepts. Set a size limit on inbound content. | Hard limits on budget and time. The agent has no sense of time. |
| D9 Measurement | The person sees faults. | Compare with and without workers on a task set. | Record which session wrote each item. | Metrics for each task and for each version of the assembled window. | Record what crossed the boundary, in each direction. | Metrics are the only observer. Faults must cause an alarm or a stop. |

What stays the same at all scales [S]:

- A window is always assembled from a store, by a rule, for one piece of work.
- Content that crosses a boundary is data with an origin label.
- State that must survive is in the store, not in a window.
- An item with no effect is removed.

What changes: who assembles the window (person, parent, platform), how much the receiver trusts the sender, and who sees faults.

## 5. Common faults

| Symptom | Probable cause | Action |
|---|---|---|
| The agent repeats earlier actions. | Long uniform history. The goal is far from the end of the window. | Write the plan again (R3.2). Remove old results (R4.1). Restart (D5). |
| The agent ignores an early instruction late in the session. | Drift. Too many instructions. | Decrease standing items (D1). Restart with a handoff note. |
| The agent follows an instruction that makes the work worse. | A standing item with no tested effect. | Test with and without (R9.3). Remove the item. |
| The agent selects the wrong tool, or uses a tool with no need. | Too many tool definitions. Definitions overlap. | Load on demand (R1.6). Merge tools that overlap. |
| The agent works toward a goal that is wrong or impossible. | A wrong item is in a summary or in memory. | Find and correct the item in the store. Restart. Do not continue from the old window. |
| After compaction, the agent does not know which objects it changed. | The summary lost the change list. | Keep the change list in the store (R4.4). |
| After compaction, the agent does not stop when it should. | The summary removed the stop conditions. | Add stop conditions to the summary (R4.3). |
| The agent states that the work is done when it is not. | No independent check. Earlier progress looks like completion. | Structured task list (R5.5). Separate judge (R6.2). |
| The outputs of workers do not fit together. | Parallel writers. Briefs without the earlier decisions. | One writer (R6.3). Put the decisions in the brief (R6.5). |
| Workers do the same work twice, or leave a gap. | Briefs without limits. | Add limits and output format (R6.4). |
| A worker result is correct but the parent uses it incorrectly. | A summary of a summary. | Store the full output. Return its address (R7.3). |
| Cost goes up but results do not get better. | Standing items with no effect. Cache misses. | Do the item test (R9.3). Check the cache read rate (R8.1 to R8.3). |
| Cost for each request goes down but cost for each task goes up. | Reduction removed necessary detail. The agent gets it again. | Measure for each task (R8.5). Make reduction reversible (R4.5). |
| The first response is slow after each step. | The start of the window changes. One-time content is written to the cache. | Make the start stable (R8.1). Apply R8.4. |
| One large result is followed by worse decisions. | The result fills the window. | Result limit and store (R2.1, R2.4). |
| The agent reads a cut result as complete. | The cut is not shown. | Show the cut (R2.3). |
| The agent does an action that came from tool output or from another party. | Data was read as an instruction. | Origin labels (R2.8). Confirm sensitive actions through a different channel. |
| A session in a shared workspace changes the work of another session. | No claim on the item. No single writer. | Atomic claim (scale C, D3). One writer for each part. |
| A new session does the work of the old session again. | No handoff note, or the note is not read. | Fixed start procedure (R5.4). |
| A part of the system that was necessary now makes work slower. | The model changed. The part is out of date. | Do the tests again. Remove the part (R9.6). |

## 6. Questions to ask of any system

Admission

1. Can you list each standing item with its owner, its reason and its date of last review?
2. For each standing item, is there a test result that shows the effect of the item?
3. What fraction of the window is used before the task starts?
4. Is there a rule for when tool definitions are loaded?

Results

5. Does each tool have a maximum result size? What occurs at the maximum?
6. Does a cut result say that it is cut?
7. Can a large result go to the store and stay out of the window?
8. Does each result have an origin label? Can a result cause an action with no check?

Long sessions

9. Where are the goal and the plan when the window is reduced?
10. What is removed first when the window is reduced? Can it be restored?
11. Which sections does a summary always have?
12. What causes a restart? Who or what decides?
13. What does a new context read first?

Isolation

14. What does a brief to a worker contain?
15. What is the format and the maximum size of a return?
16. How many contexts can write to one product at one time?
17. Is the check on the work done by a different context from the context that did the work?

Cost

18. What is the cache read rate? What changes at the start of the window between steps?
19. Is cost measured for each task?

Measurement

20. Can you run the same task set with one item removed and compare?
21. Is there a test after each reduction?
22. What is done again when the model changes?

Scale

23. If the session stops now, what is lost?
24. When content comes from another session or another organization, how does the receiver know its origin and its age?
25. With no person in the loop, which signal stops a run that has a bad window?

## 7. Limits of this draft

- Rules marked [S] have no direct test.
- Evidence for scales E and F is small. Those columns are mostly reasoned from A to D.
- No tested threshold for compaction or restart applies to all models. Measure your own.
- Sources disagree on a third point: how much context a worker gets (all of it, a short brief, or the product only). R6.5 is a compromise by role.
- One controlled study found that instruction files loaded at the start gave no better results and about 20% more cost. Common practice recommends such files. R1.3 and R1.4 follow the study.
- Sources disagree on two more points. (1) Keep errors in the window, or remove old results: R4.2 is a compromise. (2) Stable window for the cache, or reduction for quality: R4.6 is a compromise.
