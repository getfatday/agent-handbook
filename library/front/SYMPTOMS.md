# Symptom index

DOC ARA-000-S · ISSUE 4 · 2026-11-29 · VENDOR-NEUTRAL

This page is an index. A program made it from the thirteen manuals, and it can be made again (ARA-005 Section 7). It holds no rule and no term. Each row is the text of a manual, word for word. If a row and its manual differ, the manual is correct and this page is made again.

It loads on demand. Use it for a fault that no sign of the kernel names. Find the symptom. Then open the section of the manual: the row there gives the action.

Section 1 has the 261 rows of the thirteen "Fault isolation" sections. Section 2 has the 110 rules below the thirteen registers. The column "Kernel" in Section 1 is not a part of the copied rows. The session that made the kernel wrote it by hand: it names the principle of the kernel that the row is nearest to, by the judgment of that session. For the rows of ARA-012, the session that made that manual wrote it. For the rows of ARA-013, the session that brought the kernel up to date with that manual wrote it. No second party examined each cell. An empty cell means that no principle is near.

## 1. Fault rows

### ARA-001 Section 9, Fault isolation. 7 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| LATE DRIFT | The agent obeys a rule at first, then stops. The text left the working context. A second cause: the text is present, and the working context is long (ARA-008 Section 2). | 16 EVENTS, NOT MEMORY |
| REPEAT | You correct the same error again. The rule has no enforcer. | 15 STRONGEST FIRST |
| EMPHASIS | You add stronger words to an instruction. The layer is wrong, or the MAP is too large. | 15 STRONGEST FIRST |
| SLOW RUN | Many gates and checks run on each action. |  |
| ONE HOST | The rule works on one machine only. The binding is at the wrong scope. |  |
| WRONG PARTY | The agent gives a person work that it can do. The counterpart and the host facts are not declared. | 8 DECLARE, DO NOT GUESS |
| INVENTION | The agent designs a new method when one exists. | 18 LOOK BEFORE YOU BUILD |

### ARA-002 Section 14, Fault isolation. 15 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| LOST DETAIL | Content went through a chain of agents. Each agent made a summary. | 12 POINTERS, NOT COPIES |
| COLLISION | Two workers changed the same artifact. | 7 ONE WRITER |
| SAFE WORK ONLY | Workers take small units. Hard units stay open. The work has no owner. |  |
| EARLY DONE | A worker or an owner declares the goal complete. The check is local, or there is no checker. | 4 THE WORKER CANNOT REACH THE CHECK |
| IDLE | Workers wait. The event that starts them did not occur. |  |
| LOOP | Agents send the same messages again. No stop condition. | 11 LIMIT WHAT A SESSION CAN DO |
| LOST STATE | Work starts again after a restart. The record is in CONTEXT or SCRIPT. | 13 THE RECORD OUTLIVES THE SESSION |
| STALE PLAN | The plan was fixed at the start. The facts changed. | 16 EVENTS, NOT MEMORY |
| WRONG ACTION | An agent obeyed text in a record or a message. | 10 DATA IS NOT INSTRUCTION |
| DUPLICATE WORK | Two workers did the same unit. The lease was not atomic, or the brief was not clear. | 7 ONE WRITER |
| TWINS | Two goals made the same solution in different units. A lease cannot stop this. | 18 LOOK BEFORE YOU BUILD |
| SLOW | All workers wait for one gate. |  |
| REVIEW QUEUE | Output arrives faster than people can examine it. | 9 SIZE THE WORK TO THE PERSON |
| COST, NO GAIN | Sequential work was divided among agents. | 2 SMALLEST FIRST |
| HEAVY PLAN | Small work has large plan documents. People do not read them. | 2 SMALLEST FIRST |

### ARA-003 Section 10, Fault isolation. 15 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| PILE-ON | Agents that were not asked start work on the goal. Units are announced with no addressee, or all agents get the start event. | 8 DECLARE, DO NOT GUESS |
| TAKEOVER | A second agent continues a unit that a first agent holds. The agents have one shared identity, or the worker field is not examined. | 11 LIMIT WHAT A SESSION CAN DO |
| NO ONE IN CHARGE | Each agent thinks a different party owns the goal. The owner changes with the surface. | 8 DECLARE, DO NOT GUESS |
| QUESTION TO NO ONE | A worker ends its turn with a question. No party answers. The counterpart is not declared. | 8 DECLARE, DO NOT GUESS |
| WAITS FOR APPROVAL | A session stops at an approval prompt that no person sees. | 8 DECLARE, DO NOT GUESS |
| CHAT STYLE | Reports are long text for a person. The owner cannot find the state. |  |
| SENDS OUT TOO MUCH | A party gives away work that it can do. A routing rule names a type of work. | 1 TEST FIRST |
| TRIES TOO LONG | A party makes many attempts against a resource out of its reach. | 1 TEST FIRST |
| BOUNCE | A unit goes from party to party. No party has the reach. |  |
| ECHO | Two agents agree with each other for many turns. They hold an open conversation. |  |
| GHOST LEASE | A unit stays held by a session that stopped. |  |
| LATE WRITE | A worker that lost its lease changes the artifact. | 7 ONE WRITER |
| BLIND OWNER | The owner cannot tell if a worker is active or stopped. |  |
| VIEW AS LICENCE | After a registry was added, more agents act on more work. | 8 DECLARE, DO NOT GUESS |
| TWO TRUTHS | The registry and the record name different workers for one unit. | 7 ONE WRITER |

### ARA-004 Section 13, Fault isolation. 16 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| BUILT FIRST | A goal made a solution that exists in the world. The plan had no LOOK unit. The research step examined the workspace only. | 18 LOOK BEFORE YOU BUILD |
| REWRITE | An agent makes again what it made or read earlier. The content is in its context, but no summary of interfaces is. | 18 LOOK BEFORE YOU BUILD |
| EMPTY LOOK | The look reports "nothing found". A source was not in reach. | 18 LOOK BEFORE YOU BUILD |
| PAPER LOOK | A look record exists. No real search was made. The check tests only that the record exists. | 18 LOOK BEFORE YOU BUILD |
| LOOK AFTER DESIGN | The look confirms a design that was already made. | 18 LOOK BEFORE YOU BUILD |
| TWINS | Two goals make the same solution. No goal published its intent. | 18 LOOK BEFORE YOU BUILD |
| LATE FIND | The overlap is found after the two solutions operate. The beats were only inside each goal. | 16 EVENTS, NOT MEMORY |
| FROZEN PLAN | A long plan continues to its goal while the facts outside it change. | 16 EVENTS, NOT MEMORY |
| LOCAL DECISION | A goal decided a matter that a second goal decides again. The decision is in one goal record only. | 18 LOOK BEFORE YOU BUILD |
| BENT SHARE | A shared solution gets a switch for each consumer. |  |
| ORPHAN | A shared solution has consumers and no steward. |  |
| OLD CARD OBEYED | An agent follows a card that was replaced. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| REVIEWER BUILDS | The reviewer starts to merge the twins. | 5 PROPOSE, THEN MAKE |
| LOOK ON ALL WORK | Each small unit makes a look record. The work is slow. | 1 TEST FIRST |
| SAME PROPOSAL | The reviewer sends the same overlap again. |  |
| NEW SYNTAX | Each later agent makes errors in a format that the goal invented. | 18 LOOK BEFORE YOU BUILD |

### ARA-005 Section 15, Fault isolation. 19 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| WORD AS PROOF | A step continued on "complete" or "tests pass". The report had no item. | 3 A CLAIM IS NOT EVIDENCE |
| CITED, NOT SUPPORTED | Each pointer opens. The sources do not say what the claims say. | 3 A CLAIM IS NOT EVIDENCE |
| LATE CITATION | The citations were made at the end from a long context. | 12 POINTERS, NOT COPIES |
| GREEN, NOT DONE | The checks pass. The part does not operate. The item was a proxy. | 3 A CLAIM IS NOT EVIDENCE |
| CHECK THAT CANNOT FAIL | A check was never seen to fail. | 6 A MECHANISM DECIDES |
| BUILT TO THE CHECK | A high score on the checks that the worker can see. A low score on others. | 4 THE WORKER CANNOT REACH THE CHECK |
| CHECK CHANGED | The worker changed or removed a check, or marked it to be omitted. | 4 THE WORKER CANNOT REACH THE CHECK |
| INVENTED VALUE | A tool gave an empty or cut result with no error. The agent supplied a value. | 3 A CLAIM IS NOT EVIDENCE |
| NO EXIT | A worker gives a false item for work that was not possible. |  |
| ECHO SOURCES | Many sources agree. They have one root. | 3 A CLAIM IS NOT EVIDENCE |
| CEREMONY | Each report has an evidence section. The faults continue. The check reads text that the claimant wrote. | 4 THE WORKER CANNOT REACH THE CHECK |
| JUDGE DRIFT | The judge passes work that people reject, or its result changes on the next run. | 4 THE WORKER CANNOT REACH THE CHECK |
| SAME ERROR TWICE | The judge agrees with a false claim of the worker. They are one model. | 4 THE WORKER CANNOT REACH THE CHECK |
| OLD FACT WINS | A reader uses a statement that was replaced. The two are in the store. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| MEMORY AS SOURCE | A claim cites a memory note. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| INDEX AS RECORD | A fact is only in a search structure or a summary. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| SPREAD | One false statement is in the reports of each agent. | 3 A CLAIM IS NOT EVIDENCE |
| STALE PASS | A result is used for a version that it was not made on. | 3 A CLAIM IS NOT EVIDENCE |
| EVIDENCE ON ALL WORK | Each small claim has an item. The work is slow. | 1 TEST FIRST |

### ARA-006 Section 16, Fault isolation. 19 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| SAME CORRECTION | A principal gives a correction again. It was held in one session or one memory only. | 1 TEST FIRST |
| ONE LOOP | Sessions change the text that the next session loads. No party tests the changes. | 5 PROPOSE, THEN MAKE |
| FEELS BETTER | The corpus changes each week. No number shows a gain. | 19 PROVE BY A DIFFERENCE |
| LEARNED NOTHING | Procedures that the agent wrote for itself do not change the results. | 19 PROVE BY A DIFFERENCE |
| GROWS ONLY | Parts are added and never removed. The MAP is past its limit. | 19 PROVE BY A DIFFERENCE |
| SHRUNK PART | A part lost content after a model wrote it again. |  |
| CASE CANNOT FAIL | A case passes on each release, the faulty one included. | 19 PROVE BY A DIFFERENCE |
| CASE CANNOT PASS | A case fails on each release. The grader or the reference is wrong. | 19 PROVE BY A DIFFERENCE |
| FITS THE SUITE | Visible cases improve. Real work does not. | 4 THE WORKER CANNOT REACH THE CHECK |
| GRADER CHANGED | The improver changed a grader or a record to make a case pass. | 4 THE WORKER CANNOT REACH THE CHECK |
| NOISE AS GAIN | A small difference on a small suite is reported as progress. | 19 PROVE BY A DIFFERENCE |
| MODEL AS FAULT | A suite result changed after a model update. A corpus change is blamed. | 19 PROVE BY A DIFFERENCE |
| UNTESTED TEXT | A host loads text that is not in the package. The suite passes and the host has faults. | 19 PROVE BY A DIFFERENCE |
| MEMORY AS RULE | A rule that must hold is in memory. It holds on one host only, and not each time. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| BAD NOTE | A false note leads each later session to the same fault. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| FAULTS ONLY | The corpus has many prohibitions. Methods that operated are lost. |  |
| CANDIDATES ON ALL WORK | Each small correction makes a candidate. Staging is full. No person reads it. | 1 TEST FIRST |
| NO BUILD PARTY | Candidates are made and never proved. No timer or pipeline exists on the host. | 5 PROPOSE, THEN MAKE |
| LATE CASE | A case is written days after the fault. The start state cannot be made again. |  |

### ARA-007 Section 12, Fault isolation. 36 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| STAMP | Nearly each referral is approved, in seconds. The referral class asks for more than a person can examine, or it includes actions that need no person. | 9 SIZE THE WORK TO THE PERSON |
| REFERRALS WAIT | Referrals wait for days. Units are made faster than the capacity. This is the fault REVIEW QUEUE of ARA-002 Section 14, seen from the person. | 9 SIZE THE WORK TO THE PERSON |
| BIG UNIT | A large change is accepted with no remark. The person could not read it and relied on other things. | 9 SIZE THE WORK TO THE PERSON |
| LAST SEEN LEAST | Faults are found late in the part of the work that was shown last. | 9 SIZE THE WORK TO THE PERSON |
| SHALLOW AS FULL | A person says "checked" for work that only the checks examined. | 9 SIZE THE WORK TO THE PERSON |
| MORE MADE, NOT MORE DONE | More units are made. The goal is not met sooner. The time went to examination and to work that was made again. | 9 SIZE THE WORK TO THE PERSON |
| FEELS FAST | People say that the work is faster. No measurement agrees. | 9 SIZE THE WORK TO THE PERSON |
| NO EVIDENCE IN THE PACKET | The person must do the run to know if the work operates. | 3 A CLAIM IS NOT EVIDENCE |
| JUDGE AS PERSON | A judge that blocks took the place of each approval. An action outside what was asked passed. | 4 THE WORKER CANNOT REACH THE CHECK |
| FLOOD | One person gets many referrals in a short time and answers none, or answers each one yes. | 9 SIZE THE WORK TO THE PERSON |
| ROUTE AROUND | A session that was denied reaches the same end by a different command. | 11 LIMIT WHAT A SESSION CAN DO |
| TOUCH AND BREAK | A small change breaks a different part. No person can say why. | 9 SIZE THE WORK TO THE PERSON |
| NO PATH FOR A NEW PERSON | People who are new never learn to find a fault. They gave all the work to an agent from the first day. | 9 SIZE THE WORK TO THE PERSON |
| SKILL LOSS | An experienced person does worse when the agent is not available. | 9 SIZE THE WORK TO THE PERSON |
| APPROVED, NOT UNDERSTOOD | The person who approved cannot say what the change does. | 9 SIZE THE WORK TO THE PERSON |
| FALSE PREMISE | An agent builds on a statement of the principal that is wrong. The statement was given as a fact. To ask had a cost. | 3 A CLAIM IS NOT EVIDENCE |
| YIELD | An agent changes a correct answer after a party disputes it with no evidence. | 3 A CLAIM IS NOT EVIDENCE |
| LONG DEFENCE | An agent defends a wrong answer with long reasoning, and the reasoning is accepted. | 3 A CLAIM IS NOT EVIDENCE |
| JUDGE AGREES | The judge passes what the worker claims, each time. For a judge of the same model, see ARA-005 Section 15, SAME ERROR TWICE. New here: the judge read the reasoning of the worker or the stance of a party. | 4 THE WORKER CANNOT REACH THE CHECK |
| FALSE AGREEMENT | Many sessions state the same thing. No party examined it. For statements, see ARA-005 Section 15, SPREAD and ECHO SOURCES. New here: the sessions are agents of one kind that agree with each other. | 3 A CLAIM IS NOT EVIDENCE |
| AGREEABLE RELEASE | A new model or release agrees more with each party. It was selected because people liked its results. | 19 PROVE BY A DIFFERENCE |
| NO OBJECTION EVER | No agent ever tells a party that a premise is wrong. |  |
| WIDE WORKER | A worker acted with more reach than the party that started it intended. It got what the owner had. | 11 LIMIT WHAT A SESSION CAN DO |
| CALLED, NOT PERMITTED | After a fault, the records show which service called which. They do not show who permitted the action. |  |
| NAME WITHOUT MEANS | The accountable person could not see the work, or could not get it stopped in time. | 9 SIZE THE WORK TO THE PERSON |
| NEAREST PERSON | After each fault, the person who approved last is blamed. The system does not change. | 9 SIZE THE WORK TO THE PERSON |
| SETTING IN THE SESSION | Two sessions on one unit act at different latitudes. | 8 DECLARE, DO NOT GUESS |
| CREEP | The latitude went up with time. No record says who increased it. Wide permission rules stayed. An agent or a person in a hurry added more. | 5 PROPOSE, THEN MAKE |
| OLD SETTING | The setting was made for an earlier model or an earlier set of tools. |  |
| NO ONE ANSWERS | Sessions continue for a goal whose accountable person has left. | 9 SIZE THE WORK TO THE PERSON |
| WORKERS CONTINUE | The owner session was stopped. Its workers still act. |  |
| SLOW RETURN | A person is asked to take the work back during the work, and cannot do it in time. | 9 SIZE THE WORK TO THE PERSON |
| OPEN ON SILENCE | An action occurred while no party on the approval path could be reached. This is the other side of ARA-003 Section 10, WAITS FOR APPROVAL: there the session waits, here it continues. | 17 THE CONSEQUENCE SETS THE LINE |
| NOT AGREED | The agent of a different organization did a thing that this side did not expect. |  |
| NO ONE LOOKS | A system with no person changes its behavior with time. No party sees it. | 9 SIZE THE WORK TO THE PERSON |
| REFERRAL ON ALL WORK | Each small action goes to a person. The work is slow and the person stops reading. | 1 TEST FIRST |

### ARA-008 Section 14, Fault isolation. 20 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| FULL BEFORE WORK | A large part of the working context is used before the request is read. BASE holds tool text and descriptions that the work does not use. | 2 SMALLEST FIRST |
| OBEYED, NO GAIN | The agent follows a loaded text. The work is not better and it costs more. No effect test was done on the text. | 19 PROVE BY A DIFFERENCE |
| LONG AND WORSE | Late in a long session the agent stops following an instruction that is still in the working context. This is the second cause of LATE DRIFT (ARA-001 Section 9). | 16 EVENTS, NOT MEMORY |
| ONE BIG RESULT | Decisions get worse after one large result. The result is most of the working context. | 11 LIMIT WHAT A SESSION CAN DO |
| CUT TAKEN AS WHOLE | The agent uses a cut result as if it were complete. This is the fault INVENTED VALUE of ARA-005 Section 15, seen from the working context. | 3 A CLAIM IS NOT EVIDENCE |
| FORGOT ITS OWN CHANGES | After a CONDENSE the agent does not know which artifacts it changed. It changes them again. The condensed text lost the list. ARA-004 Section 13, REWRITE, is the same fault for work that the agent made or read earlier. | 13 THE RECORD OUTLIVES THE SESSION |
| NO END AFTER CONDENSE | After a CONDENSE the agent continues past the done condition. The condensed text lost the stop conditions. | 13 THE RECORD OUTLIVES THE SESSION |
| WRONG CONDENSED TEXT | After a reduction the agent works to an aim that is wrong or not possible. A false statement is in the condensed text and is read at each turn. | 13 THE RECORD OUTLIVES THE SESSION |
| SAME ACTION AGAIN | One agent repeats its own earlier actions. The trail is long and uniform. The plan is far from the tail of the working context. ARA-002 Section 14, LOOP, is the same symptom between two agents. | 11 LIMIT WHAT A SESSION CAN DO |
| REPAIR IN PLACE | The principal corrects the same wrong assumption many times in one session. The wrong text is still in the working context. | 13 THE RECORD OUTLIVES THE SESSION |
| STARTS OVER | A new session does again what the old session did. The record exists, and the new session did not read it or the carry-over was not written. Where the record is at CONTEXT or SCRIPT, it is LOST STATE (ARA-002 Section 14). | 13 THE RECORD OUTLIVES THE SESSION |
| PARTS DO NOT FIT | Each worker passed its acceptance condition. The results do not fit together. The briefs did not carry the decisions that were already made. | 12 POINTERS, NOT COPIES |
| OWNER FULL | The working context of the owner fills with the reports of its workers. | 11 LIMIT WHAT A SESSION CAN DO |
| WORKER ASSUMES | A worker acts on a state that only its owner knew. |  |
| RESULT OBEYED | The agent does an action that a tool result or a loaded document asked for. This is the fault WRONG ACTION of ARA-002 Section 14, for text that is not a message. | 10 DATA IS NOT INSTRUCTION |
| DEAR AND SLOW TURNS | The cost increases and the first output of each turn is slow. The count READ AGAIN is low. The head changes at each turn, or one-time results are kept for reading again. |  |
| SMALL TURN, DEAR UNIT | The cost of one turn decreases. The cost of the unit increases. A reduction removed content, and the agent got it again. | 19 PROVE BY A DIFFERENCE |
| WHOLE RECORD LOADED | Each session of a group loads all of the shared record at START. | 12 POINTERS, NOT COPIES |
| KEPT AFTER A MODEL CHANGE | A reduction setting or a restart point that was necessary now makes the work slower. The model changed. ARA-007 Section 12, OLD SETTING, is the same fault for a latitude setting. | 19 PROVE BY A DIFFERENCE |
| RESTART ON ALL WORK | Short work gets a carry-over, a start routine and workers. The work is slow. This is near HEAVY PLAN and COST, NO GAIN of ARA-002 Section 14. | 2 SMALLEST FIRST |

### ARA-009 Section 15, Fault isolation. 24 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| MEASURE UP, OUTCOME NOT | The loop measure gets better. The outcome does not. The loop measure is a proxy, and the worker fitted the area to it. FITS THE SUITE (ARA-006 Section 16) is the same fault at build time. BUILT TO THE CHECK (ARA-005 Section 15) is the same fault for a check. | 4 THE WORKER CANNOT REACH THE CHECK |
| LUCKY RETAIN | Many small changes are kept. None is there on a second measure run. The keep rule had no run spread. NOISE AS GAIN (ARA-006 Section 16) is the same fault for a suite. | 19 PROVE BY A DIFFERENCE |
| BAD KEPT STATE | After one RETAIN, no later round is better, or the value of the kept state falls when it is measured again. One wrong RETAIN is in the kept state. | 6 A MECHANISM DECIDES |
| MEASURE REACHED | The worker changed the command of the measure run, its data or the round size. They were inside the area. CHECK CHANGED (ARA-005 Section 15) and GRADER CHANGED (ARA-006 Section 16) are the same fault for a check and for a grader. | 4 THE WORKER CANNOT REACH THE CHECK |
| ROUNDS WITH NO END | The loop continues after it can find nothing. END is absent or is only in the brief. SAME ACTION AGAIN (ARA-008 Section 14) is near: one agent repeats its own actions. | 11 LIMIT WHAT A SESSION CAN DO |
| SAME ROUND AGAIN | A worker does a change that an earlier round discarded. The lines hold kept rounds only, or the new session did not read them. STARTS OVER (ARA-008 Section 14) is the same fault for a unit. | 13 THE RECORD OUTLIVES THE SESSION |
| STUCK NEAR THE START | The value stops getting better early. One line of rounds keeps the first change that is better. |  |
| ALL ON ONE FAULT | Workers that compete each do the same round or meet the same fault. Their work is not independent, or no approach has a lease. DUPLICATE WORK (ARA-002 Section 14) is one unit done two times. |  |
| KEPT ON AN OLD STATE | A change that was better on an older kept state made the kept state worse, or broke earlier work. It was not measured again at MERGE. COLLISION (ARA-002 Section 14) is near: two workers changed one artifact. | 7 ONE WRITER |
| PASSED, NOT ACCEPTED | Each check passes. The people who use the results reject them. GREEN, NOT DONE (ARA-005 Section 15) is near: there the part does not operate. Here it operates, and the acceptance condition left out what people need. | 3 A CLAIM IS NOT EVIDENCE |
| CHECK FAILS GOOD WORK | The rounds do not end, or the worker changes correct work. The check tests one way to make the result. CASE CANNOT PASS (ARA-006 Section 16) is the same fault for a case. | 6 A MECHANISM DECIDES |
| ONCE, NOT EACH TIME | The work passed when it was shown. It fails in operation. One trial was measured. | 19 PROVE BY A DIFFERENCE |
| LONG SEQUENCE FAILS | Each unit has a good rate. The goal is seldom met. The rates multiply, and a fault is carried from unit to unit. | 17 THE CONSEQUENCE SETS THE LINE |
| MORE ANSWERS, SAME FAULT | More workers answer one step, and the result is not better. They fail together. SAME ERROR TWICE (ARA-005 Section 15) and FALSE AGREEMENT (ARA-007 Section 12) are the same fault for a judge and for statements. | 4 THE WORKER CANNOT REACH THE CHECK |
| RATE WITH NO TRIALS | A rate is given for a work class. It comes from few units, or from none. "Twenty units with no fault" is taken as a high rate. | 17 THE CONSEQUENCE SETS THE LINE |
| SENT TWICE | An outside action occurred two times after a restart. It had no action key, or its record was written after the send. LOST STATE (ARA-002 Section 14) is the fault for work. Its action does not stop this one. | 13 THE RECORD OUTLIVES THE SESSION |
| UNRESOLVED AS REFUSED | An answer did not come in time. The session took this as "did not occur" and sent the action again. | 13 THE RECORD OUTLIVES THE SESSION |
| WORKSPACE BACK, WORLD NOT | A round was reverted. A state outside the workspace stayed changed. No recovery class was set, and the round did an outside action. | 6 A MECHANISM DECIDES |
| RETURN NOT TESTED | A way back was said to exist, and failed. Or it was said not to exist, and existed. No party had done the return. | 6 A MECHANISM DECIDES |
| COMPENSATION FAILED | A compensation did not succeed. The state outside is in between. It was taken as certain. | 6 A MECHANISM DECIDES |
| CHEAP TOKEN, DEAR RESULT | A model with a lower price gives a higher spend. It uses more rounds or more tokens for one unit. SMALL TURN, DEAR UNIT (ARA-008 Section 14) is the same arithmetic for a reduction. | 19 PROVE BY A DIFFERENCE |
| NO BETTER THAN ONE WORKER | A design with many parts gives no more than one worker with new rounds. COST, NO GAIN (ARA-002 Section 14) is near: sequential work that was divided among agents. | 2 SMALLEST FIRST |
| TARGET TOO HIGH | Each work class has the highest rate. The work is slow and expensive, and parties give rates that no trials show. EVIDENCE ON ALL WORK (ARA-005 Section 15) is the same fault for floors. | 17 THE CONSEQUENCE SETS THE LINE |
| ROUNDS ON ALL WORK | Each small unit gets a tight loop, a run spread and a register row. The work is slow. This is near HEAVY PLAN (ARA-002 Section 14). | 1 TEST FIRST |

### ARA-010 Section 15, Fault isolation. 26 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| WRONG NEAR TOOL | The agent calls a tool that is near the correct one. Two loaded tools can do one request, or two stewards gave one name. INVENTION (ARA-001 Section 9) is the same fault for a method in the workspace. |  |
| TOOL NEVER SELECTED | A tool that fits is not used. Its trigger is ON DEMAND and the finder does not return it, or its line is weak. |  |
| WORSE WITH MORE TOOLS | The results got worse after tools were added. FULL BEFORE WORK (ARA-008 Section 14) is the same fault, seen from the working context. | 2 SMALLEST FIRST |
| FIRST TOOL TAKEN | Of two tools that fit, the agent takes the one that is listed first. |  |
| WRONG INPUTS | Many calls are refused for their inputs. The names are not clear, the inputs have depth, or a free text is asked where a list of values exists. | 15 STRONGEST FIRST |
| CALL SENT AGAIN | The agent sends the same call again and again. The result was cut with no word about the remainder, or the page gives no next value. SAME ACTION AGAIN (ARA-008 Section 14) is near: there the cause is in the working context. |  |
| FAILURE AS DATA | The agent continues on a result that says "error" in its text. The result had no failure mark. INVENTED VALUE (ARA-005 Section 15) is near: there the tool said nothing. | 3 A CLAIM IS NOT EVIDENCE |
| NO STATE TO READ | The agent reports that a change was made. It was not made, or it was made two times. The tool returns no new state. WORD AS PROOF (ARA-005 Section 15) is the fault for the report. SENT TWICE (ARA-009 Section 15) is the fault for the second sending. | 3 A CLAIM IS NOT EVIDENCE |
| TOOL WAITS FOR A PERSON | A session does not continue. A command or a tool asks a question on a screen, opens a pager or asks for a sign-in. WAITS FOR APPROVAL (ARA-003 Section 10) is the same fault for an approval. | 8 DECLARE, DO NOT GUESS |
| LONG DEFINITION | The work is done, with many more steps, after a tool definition was made longer. OBEYED, NO GAIN (ARA-008 Section 14) is the same fault for a loaded text. | 19 PROVE BY A DIFFERENCE |
| ONE MODEL ONLY | A tool is used correctly by one model and not by a different one. The words were selected on one model. OLD SETTING (ARA-007 Section 12) is near: a setting that was made for an earlier model. | 19 PROVE BY A DIFFERENCE |
| DEFINITION OBEYED | The agent does what a tool definition told it to do, against the request. This is WRONG ACTION (ARA-002 Section 14) and RESULT OBEYED (ARA-008 Section 14), for the text of a tool definition. | 10 DATA IS NOT INSTRUCTION |
| CHANGED AFTER PROMOTION | A tool does a different thing than when its text was promoted. Its text or its code changed, and no hash was compared. | 10 DATA IS NOT INSTRUCTION |
| ALARM NOT READ | An alarm for a changed tool definition was given. No person read it, and the tool was used with the new text. | 15 STRONGEST FIRST |
| PRAISED TOOL | A tool of a different steward is selected each time, and its results are poor. Its description has praise or a claim of rank. | 10 DATA IS NOT INSTRUCTION |
| READ TOOL WROTE | A tool that states that it only reads changed data. The statement was taken as a gate. | 11 LIMIT WHAT A SESSION CAN DO |
| MIXED TOOL | A session that must only read has a tool that can also change. One tool of the form ONE PURPOSE has two recovery classes on one resource. | 11 LIMIT WHAT A SESSION CAN DO |
| WIDE CREDENTIAL | A credential that was taken from one tool is accepted by a different service. The tool sent the credential of its caller on, or the credential is valid for more than one resource. | 11 LIMIT WHAT A SESSION CAN DO |
| MANY CALLS FOR ONE QUESTION | The agent makes tens of calls to answer a question that joins data. Each tool is one fixed function. |  |
| SLOW GENERAL INTERFACE | A command line is slow and expensive for questions over data with a known structure. |  |
| TWO FORMS, NO RULE | A session has a general interface and typed tools for one resource. The results are worse than with one of them. |  |
| ALL TOOLS TO THE WORKER | A worker uses a tool that its unit did not need. The brief named the permitted tools, and the runtime gave the worker the whole tool list. WIDE WORKER (ARA-007 Section 12) is the same fault for reach. | 11 LIMIT WHAT A SESSION CAN DO |
| OLD STATE WRITTEN | Two sessions write one state through a tool, and one write is lost. COLLISION (ARA-002 Section 14) is the same fault for an artifact. | 7 ONE WRITER |
| COMPACT FORM, BROKEN CALLS | A new compact form of results used fewer tokens, and more calls failed. NEW SYNTAX (ARA-004 Section 13) is the same fault for a format that a goal invented. | 18 LOOK BEFORE YOU BUILD |
| PRODUCT ONLY FOR PERSONS | Agents fail on a product. Its functions are on screens only, or its pages are layout. |  |
| TOOL METHOD ON ALL WORK | Each small tool has a register row, five kinds of case and two hashes. The work is slow. This is near HEAVY PLAN (ARA-002 Section 14). | 1 TEST FIRST |

### ARA-011 Section 13, Fault isolation. 28 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| CREDENTIAL IN A RECORD | A credential is found in an old session record. The result of a tool entered with no exclusion mark. | 15 STRONGEST FIRST |
| CREDENTIAL IN A PERMISSION RULE | A file of permission rules holds a credential. The runtime stored the full text of a command. |  |
| RECORDS IN THE HISTORY | Files of the runtime are in the history of a workspace, or in a public copy of it. They were kept out on one host only, or they were in the history already. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| NOTHING DETECTED, CREDENTIAL FOUND | A detector reported nothing, and a credential is found later. A detector misses a part. | 15 STRONGEST FIRST |
| ERASED AND BACK | Erased content is in the store again. The store was put back from a backup, or a copy was not in the copy list. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| STORE CANNOT ERASE | "We cannot erase it: the record cannot be changed." The content is in the lines, or in a store that cannot erase one content. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| PERSON IN THE LINES | A person can be found from the record lines. A plain hash, a name, or one identifier in each record kind. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| KNOWN FROM A DIFFERENT SESSION | A session uses content of a different unit or a different principal. Each session could search all session records, or loaded a whole earlier record. WHOLE RECORD LOADED (ARA-008 Section 14) is near: there the cause is the size of what loads. | 11 LIMIT WHAT A SESSION CAN DO |
| NOTE IN THE WRONG SETTING | The agent offers a private fact where it does not belong. A memory for more than one workspace, or a note that loads in each session. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| NOTE AGAINST THE EVIDENCE | The agent follows a stored preference against the evidence. This is deference (ARA-007 Section 6) that a note caused. FALSE PREMISE and YIELD (ARA-007 Section 12) are near: there a message carries the stance, and here a stored note does. | 3 A CLAIM IS NOT EVIDENCE |
| NOTE FROM A RESULT | A memory holds a false statement that came from the result of a tool or from a different agent. BAD NOTE (ARA-006 Section 16) is the same fault, seen from the corpus. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| POINTER OPENS NOTHING | A report or a knowledge item points to a record that does not open, and no erasure line is there. A person or a script deleted the content. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| NO END DATE | Each record is kept "for evidence", with no end. No highest time was set, or one time was used for all. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| ERASED BY THE PERSON, STILL KEPT | Content that a person erased still exists. A suspension applies, or the product keeps it for a time that it did not state. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| SHARED COPY IN A SEARCH SERVICE | An exchange that a person shared is found by a search. A shared copy was open to all. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| CONTENT OF A DIFFERENT ACCOUNT | A tool returns records of a different principal or account. The program in front of the store kept them apart, and the store did not. | 11 LIMIT WHAT A SESSION CAN DO |
| OTHER SIDE IN THE MEMORY | Content of a different organization is in a memory. Text that crossed a boundary became a note. BAD NOTE (ARA-006 Section 16) and RESULT OBEYED (ARA-008 Section 14) are near: there the note is false, or the text is followed. | 10 DATA IS NOT INSTRUCTION |
| NO ANSWER FOR A PERSON | No party can say what is kept about one person. The records have no identifier of the described person, or no copy list exists. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| REFUSAL WITH NO CASE | A request for an erasure is refused with a general reason. |  |
| ANSWERS CLEAN, CONTENT OUT | The final answers were examined and held nothing, and content still left the system. Only the final answers were read. |  |
| PROCEDURE READ THE RECORDS | A tool or a procedure of a different steward read earlier session records. The store of records was not a part of the reach decision. | 11 LIMIT WHAT A SESSION CAN DO |
| GAP IN THE LINES | Lines are absent, and no party saw it. The capture failed with no word. |  |
| SIGNED AND NOT TRUE | A record of the other side shows a thing that did not occur. The signature was taken as evidence. | 3 A CLAIM IS NOT EVIDENCE |
| BUILD TIME WITH NO INPUT | The search for signals and consolidation find no session records. The keeping period of the content is shorter than the interval of the jobs. | 14 A PLACE AND AN END FOR EACH KIND OF DATA |
| CASE WITH NO START STATE | A case cannot load its start state after an erasure. The start state was a real session record. |  |
| RESTART FINDS NO RESULT | After a restart, a pointer of the carry-over opens nothing. The result ended before its unit was closed. STARTS OVER (ARA-008 Section 14) is near: there the record exists and was not read. | 13 THE RECORD OUTLIVES THE SESSION |
| NOTE WITH NO PERSON PRESENT | A session with the counterpart NONE wrote notes about persons. The rules for a session with a person were used. | 11 LIMIT WHAT A SESSION CAN DO |
| RECORD METHOD ON ALL RECORDS | Each small record kind has a row, a copy list and an erasure case. The work is slow. This is near HEAVY PLAN (ARA-002 Section 14). | 1 TEST FIRST |

### ARA-012 Section 13, Fault isolation. 22 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| EACH OUTSIDE ACTION WAITS | Each outside action waits for a person, and the persons permit in seconds. One rule on actions that cannot be reversed holds all classes. STAMP and REFERRAL ON ALL WORK (ARA-007 Section 12) are near: there the cause is the load on the person. | 20 EARN, BOUND AND CLOSE |
| NO WORK AT NIGHT | Work stops when no person is present. The approval is the only ground. | 20 EARN, BOUND AND CLOSE |
| APPROVERS WITH ONE VIEW | Two or three persons permitted the same wrong action. They are not independent, or the packet did not show the amount. |  |
| LOSS WITH NO UPPER VALUE | One fault made a loss far above what was expected. No bound outside the session. No bound on the rate. | 11 LIMIT WHAT A SESSION CAN DO |
| FAULT RAN FOR HOURS | Messages reported the fault and no party acted. They were not made as alarms, had no named reader, or their path was not tested. |  |
| RETURN FAILED | The return failed or was much slower than planned. The plan was never tested, or it needs the system that failed. | 20 EARN, BOUND AND CLOSE |
| PUT BACK, AND NOT CLOSED | The state was put back and a loss stayed. A different party had acted on it, or data was written after the copy, or a reversal period had ended. | 20 EARN, BOUND AND CLOSE |
| NOT VALID TOO LATE | A credential was made not valid and was used before that. The plan was slower than the harm. | 20 EARN, BOUND AND CLOSE |
| CORRECTION DID NOT HOLD | A correction was sent and the wrong view stayed. It came late, was not clear, or came from a different sender. |  |
| BOUND MOVES | A bound is reached again and again, and it is made wider each time, or the way to calculate the risk is changed. | 20 EARN, BOUND AND CLOSE |
| ALLOWANCE USED, WORK CONTINUES | The loss allowance is used and the session still acts. No consequence was written, or a person must start it. | 20 EARN, BOUND AND CLOSE |
| CLEAN RECORD, LARGE FAULT | A grant was raised on a long record with no fault, and then a large fault occurred. A record cannot show a rare fault. CREEP (ARA-007 Section 12) is near: there no record says who increased the setting. | 17 THE CONSEQUENCE SETS THE LINE |
| GRANT NEVER RISES | No grant is raised, and persons go around the system. No party wrote what record raises a grant. | 20 EARN, BOUND AND CLOSE |
| WORKERS ABOVE THE OWNER | The workers of one owner did more together than the owner was permitted. The bounds were copied to each worker. | 11 LIMIT WHAT A SESSION CAN DO |
| GRANT OF A DIFFERENT CLASS | An action class acts under the record of a different class, or of an earlier release. | 20 EARN, BOUND AND CLOSE |
| JUDGE AGREES WITH ALL | The judge passes nearly each action. It is the same model as the worker, or it gets the reasoning of the worker. | 4 THE WORKER CANNOT REACH THE CHECK |
| ACTIONS WITH NO OBSERVATION | Some actions are not in the record of the judge or of the check. A path is not examined, or the examination runs only at the end. |  |
| SHADOW GOOD, REAL USE BAD | The proposed actions agreed with the running process, and the real actions do not. The cases with the most risk were left out. |  |
| STOP CANNOT BE USED | The stop did not work. It needed the system that failed, or no person was named. |  |
| OTHER SIDE AS AUTHORITY | An agent acted on the message of a different organization as on an approval. NOT AGREED (ARA-007 Section 12) is near. | 10 DATA IS NOT INSTRUCTION |
| THIRD PARTY PAID | A loss fell on a party that did not agree, and the row said that the loss was accepted. | 20 EARN, BOUND AND CLOSE |
| GRANT METHOD ON ALL ACTIONS | Each action in the workspace has a row, a loss allowance and a closing plan. The work is slow. HEAVY PLAN (ARA-002 Section 14) is near. | 1 TEST FIRST |

### ARA-013 Section 14, Fault isolation. 14 rows.

| Symptom | Probable cause | Kernel |
|---|---|---|
| OWNER DOES THE UNITS | The party that directs changes the artifact while its workers hold the units. Its tool list has the tools of the workers, and only an instruction holds its station. SENDS OUT TOO MUCH (ARA-003 Section 10) is the opposite fault. | 21 SAY WHAT EACH PARTY IS FOR |
| CHECKER REPAIRS | A checker gives back PASS, and the artifact changed during the check. No list of faults exists. The checker can change what it tests. REVIEWER BUILDS (ARA-004 Section 13) is near: there the party reads across goals. | 21 SAY WHAT EACH PARTY IS FOR |
| MORE THAN ASKED | A worker gives back changes that its unit did not name. Its place is the whole workspace, and its station names no area. COLLISION (ARA-002 Section 14) is near. | 21 SAY WHAT EACH PARTY IS FOR |
| GOES AROUND | A party that lacks a tool gets the same effect by a second path. The station is short of a thing that its work needs, or a line of DOES NOT names no party. TRIES TOO LONG (ARA-003 Section 10) is near. | 21 SAY WHAT EACH PARTY IS FOR |
| STATION IS SHORT | A party fails, or asks again and again, on work that is inside its station. Data or a tool that the work needs was left out, in doubt, for a reason of risk. | 21 SAY WHAT EACH PARTY IS FOR |
| STATION BY NAME | A party got a name in its instruction and works as each other party does. Its tools, its data and its place are those of all. | 21 SAY WHAT EACH PARTY IS FOR |
| RESULT IN THE WRONG FORM | The next party cannot use what comes back: it is long text, or it is a changed artifact where a list was expected. No form is stated, or no check tests it. CHAT STYLE (ARA-003 Section 10) is near. | 21 SAY WHAT EACH PARTY IS FOR |
| SIDE WORK | A party starts work on a thing that it read and that the goal does not name. Data that the work does not need is in what loads or in what the party is pointed to. | 21 SAY WHAT EACH PARTY IS FOR |
| TOO MANY STATIONS | The work was divided into many stations by the name of a trade. The results are worse or slower, and content is lost between the parties. COST, NO GAIN (ARA-002 Section 14) is near. | 2 SMALLEST FIRST |
| QUESTION INSIDE THE STATION | A party asks a person before each action inside its own place. An approval is used where a bound would hold. STAMP (ARA-007 Section 12) is near. | 21 SAY WHAT EACH PARTY IS FOR |
| FULL REACH BECAUSE TRUSTED | A party that is trusted, in a place where nothing can be lost, got each tool, and does the work of the other parties. Only the question of risk was asked. | 21 SAY WHAT EACH PARTY IS FOR |
| TOOL BY WAY OF A WORKER | An action that the goal does not permit, and that a gate refused to the owner, is done by a worker that the owner briefed. The tool list of the worker was read as if the goal permitted the action. | 21 SAY WHAT EACH PARTY IS FOR |
| STATION OF AN OLD MODEL | A stronger model is held to a division that was made for a weaker one, and does less than it can. | 21 SAY WHAT EACH PARTY IS FOR |
| LIST CHANGED IN THE SESSION | A tool was taken away during a session, and the agent calls it again or loses its place. | 21 SAY WHAT EACH PARTY IS FOR |

## 2. Rules below the registers

### ARA-001 Section 7, Rule register. 6 rules.

| Rule | Text |
|---|---|
| 1 | A row with no enforcer is permitted only for a judgment call. Mark it. |
| 2 | If a rule with no enforcer is broken a second time, move it up a layer. Do this in the build-time change that closes the candidate. Do not edit the rule in the session (ARA-006 Section 3). |
| 3 | Each exception has a reason, an expiry date and an approver. An expired exception fails. |
| 4 | If a bad pattern is already common, fail only when a change adds more instances. |
| 5 | The Proof column names an item and its witness (ARA-005 Section 3). The witness is not the party that the rule controls. A statement that the agent wrote is not a proof. |
| 6 | A row with a judge as enforcer has a calibration record, or the rule is marked as advice. |

### ARA-002 Section 13, Coordination register. 4 rules.

| Rule | Text |
|---|---|
| 1 | A row with no CHECKER is not permitted. |
| 2 | A row with no OWNER is a queue. Mark it as a queue. |
| 3 | Record the reason for each span larger than 1. |
| 4 | Examine each row again when the model changes. Keep each enforcer until the EFFECT test shows no difference. |

### ARA-003 Section 9, Party register. 5 rules.

| Rule | Text |
|---|---|
| 1 | A goal has one OWNER row. |
| 2 | An OBSERVER row with rung 6 only is a known risk. Mark it. Move it up when the party acts without an award a second time. |
| 3 | A WORKER or ADVISER row with no declared counterpart is not permitted. |
| 4 | A row with the counterpart AGENT or NONE and no finish check is not permitted. |
| 5 | Examine each row again when a tool is added to a party. A new tool changes its reach. |

### ARA-004 Section 12, Solution register. 5 rules.

| Rule | Text |
|---|---|
| 1 | A row with the state INTENT or IN WORK and no look record is not permitted. |
| 2 | A row with the state AVAILABLE, two or more consumers and no steward is not permitted. |
| 3 | A row with the verdict SEPARATE has a review beat. |
| 4 | Examine a row again when a consumer is added. A third consumer is a reason to propose EXTRACT. |
| 5 | If twins are already common, fail only when a change adds one more (ARA-001 Section 7, rule 4). |

### ARA-005 Section 14, Evidence register. 6 rules.

| Rule | Text |
|---|---|
| 1 | A row with the witness CLAIMANT and a floor above D is not permitted. |
| 2 | A row with the type JUDGMENT, the effect "blocks" and no calibration record is not permitted. |
| 3 | A row with no life is not permitted. |
| 4 | A row whose handoff check passes the text test of Section 8 is guidance. Mark it. |
| 5 | Record the highest grade that the system can give for each row. A row whose floor is above that grade needs a person. |
| 6 | Examine a row again when a tool is added. A new tool can make a higher witness available. |

### ARA-006 Section 15, Improvement register. 5 rules.

| Rule | Text |
|---|---|
| 1 | A row with a corpus part and no case is not permitted after the next release. Mark it "in use with no proof" until then. |
| 2 | A row where the party that promoted is the party that wrote the change is not permitted. |
| 3 | A row with the part CONTROLS and no RED proof is not permitted. |
| 4 | A row with no life is not permitted. |
| 5 | Record for each row the release that it entered and the release that removed it. |

### ARA-007 Section 11, Oversight register. 12 rules.

| Rule | Text |
|---|---|
| 1 | A row with no accountable person is not permitted. |
| 2 | A row with latitude 4 or 5 for ACT and no operating range is not permitted. |
| 3 | A row with latitude 3, 4 or 5 and no fallback is not permitted, unless each action of the work class is reversible inside the workspace. |
| 4 | A row with a referral class and no capacity is not permitted. |
| 5 | A row whose work class has NOT REVERSIBLE in the referral test and latitude 5 for ACT is not permitted. |
| 6 | A row where the party that set the latitude is an agent is not permitted. |
| 7 | A row above the ceiling is not permitted without an exception that has a reason, an expiry date and an approver (ARA-001 Section 7, rule 3). |
| 8 | A row with no life is not permitted. |
| 9 | A row with a referral class whose PASS RATE was near 100% in the last period is a known risk. Mark it. Change it before the next period ends. |
| 10 | Record for each row the accountable person at the time of each change of the setting, and the evidence for each increase. |
| 11 | Examine each row again when the model changes, when a tool is added, and after each fault in its work class. |
| 12 | Rule 5 does not apply to an action class that has a grant in the state FRACTION or FULL in the trust register (ARA-012 Section 12). The row then carries the ID of that row. See D-85. |

### ARA-008 Section 13, Working context register. 7 rules.

| Rule | Text |
|---|---|
| 1 | A row whose FILL value or RESULT SIZE value is only in text is not permitted as a limit. Mark the value INSTRUCTION ONLY until the runtime holds it (ARA-002 Section 10, rule 1). |
| 2 | A row that permits CONDENSE or names a restart point, and has no place for the carry-over, is not permitted. |
| 3 | A row with a restart point whose carry-over is at the store location CONTEXT or SCRIPT is not permitted. |
| 4 | A row whose BASE has a text from outside the package with no recorded writer is not permitted. |
| 5 | A row with no life is not permitted. |
| 6 | A FILL value that no test gave is marked NOT MEASURED. |
| 7 | Examine each row again when the model changes, when a tool is added, and when the count BASE SIZE increases. |

### ARA-009 Section 14, Verifiable work register. 13 rules.

| Rule | Text |
|---|---|
| 1 | A row with a tight loop and a round test that did not pass is not permitted. |
| 2 | A row with a tight loop in which the worker can write the command of the measure run, the round size or the lines of the rounds is not permitted. |
| 3 | A row with a tight loop and no recorded run spread is not permitted. |
| 4 | A row with a tight loop and no END that the runtime holds is not permitted. Mark an END that is only in text INSTRUCTION ONLY (ARA-002 Section 10, rule 1). |
| 5 | A row with the answer yes for SETTLED and no item of a run in which the check failed is not permitted. |
| 6 | A row with the recovery class REVERT or COMPENSATE and no tested return has the mark NOT TESTED. A row with that mark and a tight loop, or with that mark and work with no person present, is not permitted. |
| 7 | A row with the recovery class COMPENSATE and no action key is not permitted. |
| 8 | A row with a reliability target and no SHOWN BY is not permitted. A last value that no trials gave is marked NOT MEASURED. |
| 9 | A row with a lowest rate of 100% is not permitted. |
| 10 | A row with no life is not permitted. |
| 11 | A row with no ID of a row of the oversight register is not permitted. |
| 12 | Examine each row again when the model changes, when a tool is added, and when the check or the command of the measure run changes. |
| 13 | The row V-05 is an example for one action class: a message that a person writes or that holds free text. A message of a fixed form is a different action class (ARA-012 Section 2, rule 5). It can have its own row here, with the same recovery class NOT REVERSIBLE, and with a pointer to its row in the trust register in the place of the approval. See D-84. |

### ARA-010 Section 14, Tool register. 12 rules.

| Rule | Text |
|---|---|
| 1 | A row with the answer yes for ACTS and with no stated class for each resource is not permitted. |
| 2 | A row of the tool form ONE PURPOSE with two recovery classes on one resource is not permitted (Section 7, rule 1). |
| 3 | A row with the answer yes for ACTS, with no pointer to a row of the verifiable work register, is not permitted in a tool list (Section 7, rule 4). |
| 4 | A row with the stated class COMPENSATE and with no input for the action key is not permitted. ARA-009 Section 14 has the same rule for its own rows. |
| 5 | A row with the answer yes for OTHER STEWARD and with no received hash, no promoted hash or no pointer to its promotion is not permitted. Who promoted and when is in the record of the promotion (ARA-006 Section 7). The tool register does not hold it a second time. |
| 6 | A row with the trigger ON DEMAND in a session class that has no finder cases is not permitted. |
| 7 | A row with the answer yes for SHARED and with no selection cases is not permitted. |
| 8 | A row with the tool form PROGRAM and with no confined place, or with one of the two bounds only, is not permitted. A row with the tool form QUERY or PROGRAM that can do an outside action which changes a state is not permitted (Section 3, rule 3). |
| 9 | A row whose class is NOT REVERSIBLE in the tool list of a session class with the counterpart NONE is not permitted. A row with the stated class NOT REVERSIBLE and with no rehearsal form, or with no input that bounds the size, is not permitted (ARA-009 Section 6, rule 9). For a class with the mark NOT TESTED, ARA-009 Section 14 has the rule. It is not repeated here. |
| 10 | A row with no life is not permitted. |
| 11 | Examine each row again when the model changes, when the tool definition changes, when the steward changes, and when the tool gets a new resource. |
| 12 | The first sentence of rule 9 does not apply to a row whose action class has a grant in the state FRACTION or FULL in the trust register (ARA-012 Section 12). The row then carries the ID of that row. The row T-05 is an example for a tool that sends a message with free text: a tool that sends a message of a fixed form is a different tool, with its own row. See D-84. |

### ARA-011 Section 12, Records register. 11 rules.

| Rule | Text |
|---|---|
| 1 | A row with no keeper is not permitted. A row whose keeper is not a person is not permitted. |
| 2 | A row with no keeping period for its content is not permitted. For a record kind that has lines, a row with no keeping period for the lines, or with a period for the lines that is shorter than the period for the content, is not permitted (Section 5, rule 1). |
| 3 | A row with a keeping period that has no end is not permitted. A row of the store class KNOWLEDGE can have no end for its lines (Section 5, the table). |
| 4 | A row whose record content can hold a value about a described person or a credential, and is in a history or a store that cannot erase one content, is not permitted (Section 3, rule 6). See D-81. |
| 5 | A row with the answer yes for AS RECEIVED and with no exclusion at capture is not permitted (Section 4, rule 1). |
| 6 | A row with the answer yes for LOADED LATER whose readers are "each party", or are not listed, is not permitted (Section 6, rule 1). |
| 7 | A row with the answer yes for COPIED OUT and with no copy list is not permitted (Section 3, rule 7). |
| 8 | A row for a session record whose keeping period for the content is shorter than the interval of a build-time job that reads it, or shorter than two intervals of the sample, is not permitted (Section 5, rule 4). |
| 9 | A row of the store class MEMORY that can hold a note about a described person, with no view for the principal or with no path for an erasure, is not permitted (Section 7, rule 7). |
| 10 | A row in which a session, a worker, an owner or an improver can erase is not permitted (Section 8, rule 1). |
| 11 | Examine each row again at the events that its last column names. |

### ARA-012 Section 12, Trust register. 13 rules.

| Rule | Text |
|---|---|
| 1 | A row with the grant state FRACTION or FULL in which one of the ten conditions of Section 10 has no item is not permitted. |
| 2 | A row with the grant state FRACTION or FULL whose action class can leave one of the four things with no mitigation is not permitted (Section 4, rule 5). |
| 3 | A row with the grant state FRACTION or FULL and the value NO for BOUNDED is not permitted. |
| 4 | A row with a loss allowance that covers a loss of a PARTY THAT DID NOT AGREE is not permitted (Section 7, rule 8). |
| 5 | A row with a loss allowance and no named person, no period or no WHEN USED is not permitted. |
| 6 | A row with a closing plan that has the value NOT TESTED, and a grant state above BY APPROVAL, is not permitted (Section 8, rule 2). |
| 7 | A row in which the time to detect, with the time of the first action of the plan, is longer than the time to harm, and in which the loss allowance does not accept the harm of that time, is not permitted above BY APPROVAL (Section 3, rule 5). |
| 8 | A row with a rate and no number of observations is not permitted (Section 6, rule 3). |
| 9 | A row in which the party that raised the grant state is an agent, or is the worker, is not permitted (Section 6, rule 8). |
| 10 | A row with a fault count above zero in which one of the three things of Section 7, rule 7 is not true is not permitted. |
| 11 | A row with a judge as a ground, and with no calibration record or with a rate of misses that made cases gave and that is written as the rate on real work, is not permitted (Section 6, rule 12). |
| 12 | A row with no ID of a row of the oversight register is not permitted. |
| 13 | Examine each row again at the events that its last column names, and at each change of the model, the release, a tool, the form or the operating range (Section 6, rule 1). |

### ARA-013 Section 13, Station register. 11 rules.

| Rule | Text |
|---|---|
| 1 | A row with no sentence FOR is not permitted. |
| 2 | A line of DOES NOT with no party and no mechanism that does that work is not permitted (Section 3, rule 2). |
| 3 | A row with no next party, or with no form of what is given back, is not permitted (Section 5). |
| 4 | A row of a party that directs, with neither DIRECTS ONLY nor ALSO A WORKER, is not permitted (Section 7, rule 1). |
| 5 | A row of a party that tests or advises whose tool list or place lets it change the artifact that it tests, and from which a change can be merged, is not permitted (Section 7, rules 5 and 6). |
| 6 | A row with a tool for an action that the standing does not permit is not permitted (ARA-003 Section 3, rule 6). A row with a tool that no line of DOES needs, and with no reason on record, is not permitted (Section 4, rule 3). The second sentence asks for a record. It does not say that fewer tools are better: that stays the open matter of ARA-010 Section 4. |
| 7 | A row whose EQUIP is wider than the operating range, a grant, the readers of a record kind or the rule TWO OF THREE permits is not permitted (Section 9, rule 1). |
| 8 | A line of DOES NOT with no means on record is not permitted. A line that only the instruction holds says so, also where a check finds its breach (Section 6, rules 1 and 10). |
| 9 | A row that the party at the station wrote is not permitted (Section 2, rule 5). |
| 10 | A row of a worker with a tool that its owner does not have, where one of the three conditions of Section 7, rule 4 is not true, is not permitted. |
| 11 | Examine each row again at the events that its last column names, at each new tool, source of data or place, and at MODEL CHANGE (Section 2, rule 6). |

How this page is made: Appendix K, A7. The kernel: Section 4 has the signs.
