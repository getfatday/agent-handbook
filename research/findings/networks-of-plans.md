# Many plans, one architecture: how intersecting trees are detected, shared, merged and pruned

Research draft, session s14a, 2026-11-29. Written blind to any existing body of work on this subject.

**Marks.** SOURCED = stated by a source read this session (source id in brackets; how it was read is in the source table, and nothing is stated more strongly than that reading allows). ASSEMBLED = put together from two or more sourced statements without adding a claim of my own. SYNTHESIS = my own inference; no source says it. BACKGROUND = recalled general knowledge that was not read this session; treat as unverified.

**Reading caveat that applies to everything.** Almost every web source was read through a tool that returns a model-written extract of the page, not the page text. Figures below are as the extract reported them. I did not check them against the originals character by character. Nothing in this document has been tried on a real system.

**Naming.** The body uses no product or company names. Names appear only in the source table.

---

## 1. The pattern in three sentences

1. SYNTHESIS. Every field that has lived with many trees over the same ground ends up converting the forest into a **shared graph**: it gives each node an identity that does not depend on which tree it sits in, and when two nodes have the same identity they become one node with two parents.
2. SYNTHESIS. The graph is kept healthy by a small set of operations (publish, identify, detect, share, merge, prune, re-plan, and un-share), and each one works only when a specific precondition holds: a stable key, a common ancestor or an algebraic merge law, a cost measure, dependency edges, and a named owner of whatever is shared.
3. SYNTHESIS. The fields agree that sharing is a bet and not a virtue: exact sameness is cheap to detect and safe to share, meaning-level sameness is undecidable in general and expensive to get wrong, so mature fields share only what passes a cost test, keep un-sharing cheap, and deliberately leave some duplication in place.

---

## 2. The operations and what each needs

All rows in this table are SYNTHESIS built on the field sections in part 3; the source ids show where each condition was observed.

| # | Operation | What it does | What it needs | What happens without it | Observed in |
|---|---|---|---|---|---|
| 0 | **Publish** | Each tree exposes a summary of its plan (goals, not every step) where others can see it | A summarised plan form; a place to put it; a rule for when to re-publish (only on meaningful change) | Overlap cannot be seen until outputs collide | S12, S28, S57, S8 |
| 1 | **Identify** | Give each node a key that is independent of its position in any one tree | A canonical form: content hash of inputs, a named goal, [removed, 12 item 1] an equivalence class | Sameness has to be judged pairwise, by eye, every time | S14, S29, S31, S38, S13 |
| 2 | **Detect** | Find nodes in different trees with the same or overlapping key | Either key equality (exact), a similarity score with thresholds and a human-review band (fuzzy), or a trial merge that is then built and tested (speculative) | False merges, or missed overlap; a clean textual merge that is semantically broken | S33, S23, S27, S12 |
| 3 | **Share (hoist)** | Replace N copies by one node with N parents; the tree becomes a graph and the shared node moves up a level | A cost test (is holding one shared copy cheaper than N copies?); an interface the consumers agree on; **an owner**; evidence the consumers' needs are the same and stable | Wrong abstraction; coupling; the shared part diverges anyway | [removed, 12 item 2] S42, S21, S18, S19, S47 |
| 4 | **Merge** | Combine two diverged versions of the same thing into one | A common ancestor (three-way), or a merge law that is commutative, associative and idempotent (no ancestor needed), or an ordering over equivalence classes; a policy for conflicts (who resolves) | Conflicts cannot be told from independent changes; or replicas never converge | S27, S17w, S13 [removed, 12 item 3] |
| 5 | **Prune** | Remove branches that are dead, dominated or superseded | A bound or cost measure (dominated), a reachability test from live goals (dead), or a "newer supersedes older" order (superseded); a decider; often a marker left behind so the removal propagates | Stale work keeps consuming budget; or live work is cut | S13, S30, S37, S28, S9b |
| 6 | **Re-plan (incremental)** | When a result arrives, redo only what depends on it | Recorded dependency edges; a test for "did the result actually change" so propagation can stop early | Full re-planning on every change, or stale downstream work | S14, S9b, S12, S57 |
| 7 | **Un-share (fork, inline)** | Split a shared node back into copies when consumers diverge | Cheap copying; permission to do it; a record of the fork so a later merge is possible | Shared part accretes switches for every consumer and no one can leave | S18, S22, S16 |

SYNTHESIS. Three conditions cut across all rows:

- **A decider.** Every field names who rules when the operation is ambiguous: a search algorithm with a cost function, a human resolving a conflict, a maintainer hierarchy, an authority weight on a received plan. None leaves it to the two parties' mutual goodwill at scale.
- **An invariant.** Each field can say what must still be true after the operation ([removed, 12 item 4] build minimality; a canonical reduced form; convergence; "both test suites pass").
- **A budget for the operation itself.** Several fields state outright that finding the best merge is NP-hard, and they choose a cheap heuristic and accept leftover inefficiency.

---

## 3. How each field does it

Each sub-section uses the same headings: Structure / How overlap is detected / How it is merged or shared / How dead branches are pruned / Who decides / Invariant kept / Evidence it works / Limits stated.

### 3.1 Present-day AI agent systems

Kept apart: **documented and running** versus **proposed or single-study**.

**Structure.**
- SOURCED [S1, S59, S11, S49]. The documented default is a single tree: one directing agent decomposes a task, hands sub-tasks to workers, and writes the combined result itself. Published guidance from two leading developers presents this as the place to start.
- SOURCED [S4]. One practitioner report describes a deeper tree: planning agents that can spawn sub-planners, workers that take tasks and push changes without coordinating with one another, and a judging agent that decides at the end of each cycle whether to continue, with each cycle starting fresh.
- SOURCED [S5]. Another report describes no director at all: parallel agents each pick the next obvious problem and claim it by writing a marker file into a shared directory.
- SOURCED [S8]. One shipped (and explicitly experimental) product feature gives a lead plus peers with a shared task list, task states, task dependencies and direct messaging. Its documentation states: one team per session, no nested teams, the lead is fixed.
- ASSEMBLED [S1, S8, S3, S4]. **None of the sources I read documents several independent directing agents, each with its own plan tree, being reconciled into one graph as a running system.** What exists is one tree with sub-trees, or peers under one list.

**How overlap is detected.**
- SOURCED [S1]. In the research system, duplication appeared when the lead gave vague instructions (two workers investigated the same thing); the fix was prevention through sharper task boundaries in the hand-off, not detection afterwards.
- SOURCED [S8, S5]. Claim markers: a task is claimed under a file lock, or by a marker file where the version-control tool rejects the second claimant. This detects "same task id", not "same work under different names".
- SOURCED [S4]. The practitioner report gives no dedicated duplicate-work mechanism; it notes that too little structure produces conflict, duplication and drift.
- SOURCED [S5]. Code-level duplication was handled after the fact by assigning one agent to merge duplicate code.
- SOURCED [S50]. One developer's report on an agent-written codebase describes agents replicating existing patterns, including poor ones, and counters the drift with mechanically enforced layering rules and recurring background tasks that scan for deviations and open small corrective changes.

**How it is merged.**
- SOURCED [S5, S4]. Through ordinary version control: workers pull, merge, push; merge conflicts are described as frequent in one report and minimal in the other. An integrator role for conflict resolution was tried and removed in one report because it created more bottlenecks than it solved.
- SOURCED [S3, S20]. A widely repeated position: keep writing single-threaded (one agent makes the edits; others read, review or advise), because actions carry unstated decisions and parallel writers make conflicting ones.

**How dead branches are pruned.**
- SOURCED [S9b]. One open system's director keeps two ledgers (facts/guesses/plan, and per-step progress) and discards the plan to write a new one when a stall counter passes a threshold.
- SOURCED [S4]. Cycle-level judging plus fresh starts to counter drift.
- SOURCED [S1, S49]. Explicit stopping conditions were needed; agents otherwise kept working after they had enough, and shared-state designs can fall into loops of reacting to each other.

**Who decides.** SOURCED [S1, S8, S4, S9b]. The single director, or the lead; in the flat design, each agent for itself. SOURCED [S4]: without hierarchy agents became risk-averse and avoided hard tasks.

**Invariant kept.** SYNTHESIS. Mostly implicit: "the tests pass" [S5], "one writer" [S3]. No source read states a structural invariant over the task graph comparable to those in 3.3–3.10. The proposal in [S57] comes closest (a dependency graph with node states and seven named graph operations).

**Evidence (what is measured).**
- SOURCED [S1], vendor claim, internal evaluation. Multi-agent beat single-agent by 90.2% on an internal research evaluation; roughly 15 times the tokens of a chat versus about 4 times for a single agent; token use alone explained 80% of performance variance on one browsing benchmark.
- SOURCED [S58], vendor guidance. Typically 3–10 times more tokens than a single agent for equivalent tasks.
- SOURCED [S6], single study (preprint). 260 configurations: change against a single agent ranged from +80.8% on a decomposable task to −70.0% on sequential planning; reported coordination overhead of 58% (independent agents) to 285% (centralised); errors amplified 17.2 times with independent agents versus 4.4 times with a central coordinator; returns diminish once a single agent already scores about 45%.
- SOURCED [S7], single study. 14 failure modes across 1,600+ annotated traces from seven frameworks; failure rates between 41% and 86.7%; the categories are system design, misalignment between agents, and verification; step repetition was the largest single mode at 15.7%. The category shares differ between the paper's own figures.
- SOURCED [S48], single study. Two agents given compatible features on the same repository succeeded about 30% less often (abstract) than one agent doing both; most common symptoms were work overlap (33.2%) and divergent architecture (29.7%); communication reduced merge conflicts but did not raise success; agents spent up to about 20% of steps communicating.
- SOURCED [S51], single study, abstract only. Replayed merges of concurrently open agent-written change requests: 41.7% textual conflict for pairs from different agents against 19.8% for pairs from the same agent; about 42% of conflicts were structural (modify/delete, add/add).
- SOURCED [S57], single study, proposed method. A jointly maintained task graph cut tokens to about 148K per task against 297K–419K for the baselines, and overwrites to 4.3 per trial against 22.8 and 35.4; three small coding tasks, four workers plus a lead, ten trials per condition.
- SOURCED [S5, S4], practitioner reports. Scale figures only (about 2,000 sessions and just under $20,000 for a 100,000-line program; hundreds of concurrent workers and over a million lines). Neither reports a duplicate-work rate.

**Limits stated.** SOURCED [S1]: not a fit where all agents need the same context or where there are many dependencies; workers cannot coordinate with each other; execution is synchronous. SOURCED [S3]: open problems are how a child surfaces a discovery that should change a sibling's work, and how to transfer context without overwhelming the receiver. SOURCED [S5]: when every agent hit the same blocking bug, sixteen agents gave no benefit until the task was re-cut with an external reference implementation so that failures could be localised to different files.

**Proposed only (titles seen, not read).** Hierarchical-task-network orchestration for agents; "decoupled" orchestration; task-adaptive orchestration; decomposition-and-deduction for knowledge sharing. I can say nothing about their content.

### 3.2 Distributed problem solving (the 1980s–90s ancestor)

SYNTHESIS. This is the closest old match to "several directors, each with its own plan, becoming aware of each other", and it is absent from the current agent write-ups I read.

- **Structure.** SOURCED [S12]. Each node has a local plan and exchanges a summary of it. A *partial global plan* is a named record that points to the local plans it covers, names the larger goal they jointly serve, orders the planned actions, and carries a rating.
- **Overlap detected.** SOURCED [S12]. On receiving a plan summary a node compares its goals with those of plans it knows, using domain knowledge of how goals relate; plans that could join into one larger result are grouped. Action ratings favour work on data no other node has processed.
- **Merged.** SOURCED [S12]. By grouping into one partial global plan and re-ordering actions with a hill-climbing swap procedure; a local optimum is accepted on purpose because the situation changes too fast for exhaustive optimisation to pay.
- **Pruned.** SOURCED [S12]. A node drops redundant work once it receives the result from another node.
- **Who decides.** SOURCED [S12]. A separate *meta-level organisation*: some nodes have authority over others' plans; a received plan's rating is weighted by the sender's authority and adopted only if it then beats the local one. Equal-authority nodes exchange and use information as they see fit.
- **Invariant.** SOURCED [S12]. None global; plans are deliberately partial. Deviation thresholds limit re-publication; time cushions make plans robust.
- **Evidence.** SOURCED [S12], simulation only, one domain. Four-node scenario: simulated solution time 81 with local-only planning against 46–62 with coordination [removed, 12 item 5].
- **Limits stated.** SOURCED [S12]. "Sometimes it is better to accept minor inefficiencies in coordination" than to pay to remove them.
- Also SOURCED [S43] (tertiary): task allocation by announce–bid–award, where any node can be manager or contractor and contractors can sub-contract, giving a hierarchy.

### 3.3 Version control and integration trees

- **Structure.** SOURCED [S27 [removed, 12 item 6]]. A graph of versions; two lines of work diverge from a point and may be recombined, so history is a directed acyclic graph, not a tree.
- **Overlap detected.** SOURCED [S27]. By comparing both sides to the point where they diverged. Where several common ancestors exist, they are themselves merged into a virtual base. Renames are detected by a similarity threshold (identity by resemblance, not by key).
- **Merged.** SOURCED [S27]. Fast-forward when one side is an ancestor of the other; otherwise a three-way merge. Non-overlapping changes combine automatically. [removed, 12 item 7]
- **Pruned.** SOURCED [S27, S28]. A strategy exists that keeps one side entirely and records the other as superseded. In a large kernel project, work that misses the merge window waits for the next cycle, regressions are reverted during stabilisation, and staging code that shows no progress is removed.
- **Who decides.** SOURCED [S27, S28]. On conflict the tool stops and a human resolves. At scale, a hierarchy of maintainers each owning a subsystem tree; the top maintainer personally selected about 1.3% of 9,500+ changes in one release, trusting the rest to the chain below.
- **Invariant.** SYNTHESIS. Every merge records both parents, so the common ancestor of any future merge is always recoverable.
- **Evidence.** SOURCED [S28]. Roughly 13,000 changes per release cycle and about 1,000 a day during the merge window, with an *integration preview tree* that combines all subsystem trees ahead of the window specifically so that conflicts between trees are found early. SOURCED [S46], survey analysis: three or fewer active branches, merging to the main line at least daily and no separate integration phase are associated with better delivery performance.
- **Limits stated.** SOURCED [S23], single study of nine projects: about 17% of merges had textual conflicts; about 33% of merges reported clean then failed to build or failed tests; textual conflicts persisted 9.8 days on average (median 1.6). The proposed remedy is to perform likely merges speculatively in the background and build and test the result. [removed, 12 item 8]

### 3.4 Build systems

- **Structure.** SOURCED [S14]. A dependency graph of keys and tasks. Two separable parts: a scheduler (what order) and a rebuilder (is this key out of date).
- **Overlap detected.** SOURCED [S14, S29]. By hashing: a result is identified by its key plus hashes of its inputs, command and declared environment; a content-addressed store maps hash to content. Two users or two trees that need the same thing compute the same hash.
- **Shared.** SOURCED [S14]. Stored results are reused instead of rebuilt; with "shallow" builds, intermediate results need not even exist locally.
- **Pruned.** SOURCED [S14]. *Early cut-off*: if a rebuilt task's output is unchanged, nothing downstream is rebuilt.
- **Who decides.** SOURCED [S14]. Mechanical; no judgement.
- **Invariant.** SOURCED [S14]. *Minimality*: each task runs at most once, and only if it transitively depends on something that changed.
- **Evidence.** [removed, 12 item 9] I did not read a measured cache-hit study.
- **Limits stated.** SOURCED [S29]. Sharing is wrong whenever the hash omits something that affects the output: an untracked tool outside the workspace, or an input modified during the build. SYNTHESIS: sharing by key is only as sound as the declaration of inputs is complete.

### 3.5 Package dependency resolution

- **Structure.** SOURCED [S16]. A graph of packages and version constraints; many dependants may need the same package.
- **Overlap detected.** By name: identity is declared, not inferred (SYNTHESIS from S16).
- **Merged.** SOURCED [S16]. Find one version satisfying all dependants. Under four ordinary assumptions (dependencies on specific versions, all must be installed, versions differ in their own dependencies, two versions of one package cannot coexist) the problem is NP-complete, shown by reduction from 3-SAT.
- **Pruned / escaped.** SOURCED [S16]. Three exits: resolve by minimum versions (no search), allow several versions to coexist (that is, decline to merge), or treat incompatible major versions as different packages.
- **Who decides.** [removed, 12 item 10]
- **Invariant.** [removed, 12 item 11]
- **Evidence / limits.** ASSEMBLED [S16]. The useful lesson is that **forcing every consumer onto one shared copy is what makes the problem hard; permitting controlled duplication makes it easy.**

### 3.6 Compilers and query planners

- **Structure.** [removed, 12 item 12]
- **Overlap detected.** SOURCED [S42] (tertiary): data-flow analysis of which expressions are already available at a point. SOURCED [S15] (abstract only): an equality graph compactly represents an equivalence relation over many expressions. SOURCED [S21] (abstract only): common sub-expressions are found within one query or across a batch of queries.
- **Shared.** SOURCED [S42]: compute once, hold the result, reuse, **only when** holding it costs less than recomputing [removed, 12 item 13]. SOURCED [S21]: exhaustive sharing across queries was long thought impractical (doubly exponential search); cost-based heuristics that bolt onto an existing optimiser made it practical, with "significant benefits" on a standard decision-support workload for an acceptable increase in optimisation time.
- **Merged.** SOURCED [S15]: rewrite rules are applied to *add* equivalent forms without destroying the old ones; the best form is selected at the end. SYNTHESIS: merging here is non-destructive until extraction, which is why rule order stops mattering.
- **Pruned.** [removed, 12 item 14]
- **Who decides.** [removed, 12 item 15]
- **Invariant.** [removed, 12 item 16]
- **Limits stated.** [removed, 12 item 17] SYNTHESIS: every working system here restricts itself to a rule set under which equivalence is checkable, and gives up on the rest.

### 3.7 Search and planning

- **Structure.** SOURCED [S32] (tertiary): hierarchical task networks decompose compound tasks into partially ordered simpler tasks under constraints; the general problem is undecidable and restricted forms range from NP-complete upward.
- **Overlap detected.** SOURCED [S13]: actions in separately generated plans are mergeable if they fall into the same equivalence class. [removed, 12 item 18]
- **Merged.** SOURCED [S13]: plans for separate goals are combined and mergeable actions replaced by one cheaper action. Finding the optimal merge is NP-hard even with one plan per goal; it becomes polynomial when the equivalence classes can be consistently ordered across the combined plan; otherwise a near-optimal algorithm or branch-and-bound over alternative plans is used. [removed, 12 item 19]
- **Pruned.** SOURCED [S13]: best-first branch and bound with an admissible lower bound; in the paper's experiments about 250 nodes were expanded out of a space of roughly 250 million at the largest size. SOURCED [S30] (tertiary): sampling-based tree search does not hard-prune; it grows the tree asymmetrically toward promising branches [removed, 12 item 20].
- **Who decides.** [removed, 12 item 21]
- **Invariant.** With an admissible bound, the optimum is never pruned [S13].
- **Evidence.** [removed, 12 item 22]
- **Limits stated.** SOURCED [S25, S38]: **the same position can behave differently depending on the path that reached it**, so treating two nodes as one because their state matches can give wrong answers. SYNTHESIS: this is the cleanest statement anywhere of why "looks the same" is not "is the same": identity must include whatever history still matters.

### 3.8 Data structures that share and merge

- **Canonical decision diagrams.** SOURCED [S31] (tertiary). Two rules (merge structurally identical sub-graphs; remove a node whose children are identical) produce a form that is unique for a given variable order, so equivalence becomes an identity check. Size depends heavily on the order chosen; finding the best order is NP-hard. SYNTHESIS: sharing is automatic once a canonical order exists, and how much sharing you get depends on a global ordering decision made before any merging.
- **Persistent structures.** SOURCED [S40] (tertiary). Unchanged parts are shared between versions; only the path from the change to the root is copied. [removed, 12 item 23]
- **Log-structured merge trees.** SOURCED [S37] (tertiary). Sorted runs are merged in the background; [removed, 12 item 24] deletions are written as markers that are discarded during merging. [removed, 12 item 24]
- **Replicated data types.** SOURCED [S17w] (tertiary; the primary report was blocked). If the merge function is commutative, associative and idempotent and updates only move upward in a partial order, replicas converge with no coordinator and no common ancestor. Structures that support removal keep markers for removed elements, and these can grow without bound unless extra machinery is added. SYNTHESIS: convergence is guaranteed; that the converged result is what anyone intended is not.

### 3.9 Record linkage (added field: the discipline of fuzzy "same")

- SOURCED [S33] (tertiary). [removed, 12 item 25] Probabilistic linkage weights each field's agreement into a score, with two thresholds: above the upper, link; below the lower, reject; **in between, send to a human**. Tightening thresholds trades false links for missed links. Because comparing every pair is too expensive, candidates are first restricted to blocks sharing a discriminating field, at the price of missing matches where that field differs [removed, 12 item 25].
- SYNTHESIS. This is the best-developed model for detecting that two plan nodes written in different words are the same need: a score, two thresholds, a review band, and a cheap pre-filter.

### 3.10 Programme management and systems engineering

- **Structure.** SOURCED [S35] (tertiary). A [removed, 12 item 26] tree of scope. Two rules: [removed, 12 item 26] no two elements overlap in scope, because overlap causes duplicated work [removed, 12 item 26].
- SYNTHESIS. Those rules are stated *within one tree*. Across two programmes each with its own tree, nothing in the rule detects overlap; that takes a separate function.
- **Overlap detected across programmes.** SOURCED [S56]. One national audit body does this as a standing annual review of fragmentation, overlap and duplication across government: 2,148 matters and recommendations from 2011 to 2026 and about $774.3 billion in financial benefits claimed (the auditor's own figure). SYNTHESIS: detection is by a body outside every programme, with authority to report but not to merge.
- **Shared.** SOURCED [S55]. [removed, 12 item 27] One economic model cites a break-even at two to three products, from another model's data; its own examples are hypothetical; it states that a product line "is not always the best economic choice".
- **Pruned / diverged.** SOURCED [S47] (abstract only). Seven case studies of complex product families: commonality is highest at planning and drops significantly through the lifecycle, for good and bad reasons; development is mostly sequential and reuses the previous product's baseline more than it designs for future sharing; differences in timing between family members change who gains and who pays.
- **Who decides.** [removed, 12 item 28] SYNTHESIS: the sources read do not say how that authority is constituted; I did not find a primary source on this.
- **Evidence against.** SOURCED [S19] (summary page only). A defence research institute found joint combat-aircraft programmes historically had substantially higher acquisition cost growth than single-service ones, that the maximum theoretical savings were too small to offset it, and recommended avoiding such joint programmes unless the participants have identical, stable requirements.

### 3.11 Software architecture practice

- **Share.** [removed, 12 item 29]
- **When.** [removed, 12 item 30]
- **Un-share.** SOURCED [S18], practitioner essay. Wrong abstractions arise in a recognisable sequence (extract; a near-fit arrives; a parameter and a conditional are added; repeat; sunk cost prevents retreat). The remedy is to inline the shared code back into each caller, delete what each does not use, and re-extract from what remains.
- **Deliberate duplication.** SOURCED [S22], case studies of two systems, subjective ratings. Eleven patterns of intentional copying (forking for platform or experimental variation, templating, customisation). Share of sampled copies judged good ranged from 33% to 71% across four samples.
- **Who decides / structure follows organisation.** SOURCED [S45]. A design's structure copies the communication structure of the organisation that made it; because the first design is rarely the best, the organisation must stay small and re-arrangeable. SYNTHESIS: two plans directed separately will produce two architectures unless a communication path between the directors exists; the overlap is a property of the organisation before it is a property of the code.
- **Coordination cost.** [removed, 12 item 31]

### 3.12 Fields considered and set aside

- AND/OR trees: no source read; omitted rather than described from memory.
- Biological and neural pruning, phylogenetic networks: analogies without a decider or cost function I could tie to a source; dropped.
- Schema and ontology matching: likely relevant to fuzzy identity; not read; record linkage (3.9) stands in.

---

## 4. Evidence for (that treating many trees as one shared graph pays)

1. SOURCED [S14, S29]. Build systems achieve minimal rebuilds and cross-user reuse purely from key identity plus dependency edges. Mechanism well specified; no measured study read.
2. SOURCED [S28]. A project with about 13,000 changes per cycle integrates many independently directed trees using an owner hierarchy plus an early-integration preview tree. Process documentation, not a controlled study.
3. SOURCED [S46]. Few branches and at-least-daily merging correlate with better delivery performance. Survey correlation.
4. SOURCED [S21]. Sharing sub-plans across a batch of queries gives significant benefit at acceptable planning cost once done by cost-based heuristic. Abstract only.
5. SOURCED [S13]. Merging separately made plans with a good bound explores a tiny fraction of the space (hundreds of nodes out of hundreds of millions). One domain.
6. SOURCED [S12]. Exchanging plan summaries cut simulated solution time from 81 to 46–62. Simulation, one domain.
7. SOURCED [S57]. For language-model agents, a jointly maintained task graph roughly halved tokens and cut overwrites about five- to eight-fold against baselines. Single study, three small tasks.
8. SOURCED [S56]. Institutional overlap review claims about $774.3 billion in benefits over fifteen years. Self-reported by the reviewer.
9. SOURCED [S50]. Mechanically enforced layering plus continuous small clean-ups kept a roughly million-line agent-written codebase workable. Vendor report, one team.

SYNTHESIS. The support is strongest where identity is exact and mechanical (items 1, 4, 5) and weakest where identity is a judgement about meaning (items 7–9).

---

## 5. Evidence against, and the costs of merging and sharing

1. **Shared programmes can cost more than separate ones.** SOURCED [S19]. Joint aircraft programmes: higher cost growth than single-service programmes; theoretical savings too small to offset; avoid unless requirements are identical and stable. (Summary page only; figures not seen.)
2. **Commonality decays.** SOURCED [S47]. Planned sharing declined significantly over the lifecycle in seven product families. (Abstract only.)
3. **The wrong abstraction is worse than duplication.** SOURCED [S18 [removed, 12 item 32]]. Practitioner essay [removed, 12 item 32]; not measured.
4. **Much duplication is deliberate and judged good.** SOURCED [S22]. 33%–71% of sampled copies rated good; subjective, two systems.
5. **Forcing one shared version is computationally hard; allowing duplicates is the escape.** SOURCED [S16].
6. **Optimal merging is NP-hard.** SOURCED [S13] (plan merging), [S31] (best ordering for canonical sharing), [S21] (exhaustive multi-query sharing doubly exponential). ASSEMBLED: every field settles for heuristics.
7. **Sharing a result has a holding cost.** SOURCED [S42]. [removed, 12 item 33]
8. **"Same" is not reliably detectable.**
   - [removed, 12 item 34]
   - SOURCED [S25, S38]: same state, different history, different behaviour.
   - SOURCED [S29]: same key, different untracked input, wrong reuse.
   - SOURCED [S23]: about a third of textually clean merges were broken at build or test.
   - SOURCED [S33]: fuzzy matching always trades false links against missed links and needs a human band.
9. **Coordination itself costs.** SOURCED [S6]: 58%–285% overhead; up to −70% on sequential tasks. SOURCED [S48]: about 30% lower success for two cooperating agents than one. SOURCED [S1, S58]: 3–15 times the tokens. [removed, 12 item 35] SOURCED [S12]: accept minor inefficiency over paying to remove it. SOURCED [S4]: a dedicated integrator became the bottleneck and was removed.
10. **Parallel duplicate effort is sometimes the right choice.** SOURCED [S24] (abstract only): running several approaches to the same objective is justified when the advance sought is large, it is uncertain which approach is best, and trying is cheap relative to the whole. SOURCED [S8, S59]: agent guidance deliberately runs competing hypotheses or repeated attempts in parallel. SYNTHESIS: early in a plan's life, duplication buys information; merging then destroys it.
11. **But "independent" duplicates are less independent than assumed.** SOURCED [S52]: 27 separately written versions of one specification, a million tests; coincident failures far more frequent than independence predicts; independence rejected at the 1% level. SYNTHESIS: for agents built on the same model this is likely stronger, not weaker; that is untested here.
12. **Convergence without intent.** SOURCED [S17w]; SYNTHESIS for the inference. A lawful merge guarantees the replicas agree, not that the agreed result is right.
13. **Structure mirrors organisation.** SOURCED [S45]. Hoisting a shared component without changing who talks to whom tends not to hold.

---

## 6. Where the fields disagree

All SYNTHESIS, each resting on the sections cited.

| Question | One answer | The opposite answer |
|---|---|---|
| When to merge | As early and often as possible (3.3: daily; preview tree) | As late as possible (3.6: keep all equivalents and choose at the end; [removed, 12 item 36] 3.10: parallel efforts under uncertainty) |
| Is duplication waste? | Yes, eliminate it (3.4 minimality; 3.10 no-overlap rule) | No, it is an option worth holding (3.5 coexisting versions; 3.11 forking; item 10 above) |
| Does merging need a common ancestor? | Yes (3.3 three-way) | No, design the data so any two states merge (3.8 replicated types) |
| Who decides? | A cost function, mechanically (3.4, 3.6, 3.7) | A human or an authority hierarchy (3.3 conflicts, 3.2 authority weights, 3.9 review band, 3.10) |
| Is pruning destructive? | Yes: cut and forget (3.7 branch and bound) | No: starve but keep (3.7 sampling search), or mark and remove later (3.8 deletion markers; 3.3 superseded history retained) |
| Global optimum? | Guaranteed by an admissible bound (3.7) | Explicitly given up; local improvement only (3.2, 3.6 heuristics) |
| Central or flat? | Central coordination contains errors better (S6: 4.4x vs 17.2x) [removed, 12 item 37] | Central integrator is a bottleneck (S4); flat peers under one list ship (S8, S5) |

SYNTHESIS. The disagreements line up on one axis: **how exact identity is, and how costly a wrong merge is to undo.** Where identity is a hash and reuse is reversible, fields merge eagerly and mechanically. Where identity is a judgement and the shared thing becomes something others build on, fields delay, score, review and keep the exit open.

---

## 7. What is unknown or untested for agent systems

All SYNTHESIS unless marked.

1. **Cross-tree reconciliation is undocumented.** No source read describes several independently directed plan trees being reconciled as a running system (ASSEMBLED from S1, S3, S4, S8). The nearest are a shared list under one lead and a single study of a jointly edited graph.
2. **No canonical identity for a plan node.** Task ids detect "same ticket", not "same need". Whether a model-written summary can serve as a reliable key (stable across wording, with a known false-match rate) is not measured in anything I read.
3. **No duplicate-work rate.** Practitioner reports give scale and cost; none gives the fraction of work that was redundant. S57 measures overwrites and discarded characters; S48 measures work overlap as a failure symptom. There is no accepted metric.
4. **No common ancestor for plans.** Code has one through version control. Two plans written separately from two conversations have none, so three-way merge does not apply; whether an ancestor can be reconstructed, or whether plans should be built as lawfully mergeable structures, is untested.
5. **No cost model for hoisting.** Nothing read says when N agent-run initiatives should share a component, in terms an agent could compute. The human-engineering evidence (S19, S47, S55) suggests the answer depends on requirement stability, which agents are not shown to estimate.
6. **Ownership of the shared part.** Every old field names an owner. Agent write-ups show a fixed lead (S8) or none (S5). Who owns a component hoisted out of two agents' plans, and what happens when that owner's context ends, is not addressed.
7. **Sibling discovery.** SOURCED [S3] as an open problem: how a child reports a finding that should change a sibling's work.
8. **Correlated blind spots.** If duplicates are run on purpose for diversity, how correlated are the failures of agents on the same model? S52 says correlation is high even for separate human teams; no agent figure was found.
9. **Whether early integration transfers.** Speculative merge-and-test (S23) is cheap for agents in principle; whether it restores the roughly 30% loss in S48 is untested.
10. **Scale-neutrality.** The measured agent studies use two to five agents on tasks of minutes (S48, S57). The large practitioner runs (S4, S5) are unmeasured for duplication. Nothing connects the two.
11. **Un-sharing by agents.** No source describes an agent system detecting that a shared component has become a wrong abstraction and splitting it.

---

## 8. Source table

"Extract" = model-written extract returned by the fetch tool (not page text). "Tertiary" = encyclopaedia article.

| Id | Finding used | Figure | Source | How read |
|---|---|---|---|---|
| S1 | One lead, parallel workers; duplication from vague hand-offs; cost and limits | 90.2%; ~15x and ~4x tokens; 80% of variance | https://www.anthropic.com/engineering/multi-agent-research-system | Extract of full page. Vendor claim |
| S2 | Parallel sub-agents make conflicting unstated decisions | none | https://cognition.com/blog/dont-build-multi-agents | Extract of full page. Vendor opinion, 2025-06-12 |
| S3 | Single-threaded writes; manager-child delegation live; sibling discovery unsolved | none used | https://cognition.com/blog/multi-agents-working | Extract of full page. Vendor opinion, 2026-04-22 |
| S4 | Flat locks failed; planner/worker/judge; integrator removed | 20 agents → throughput of 2–3; >1M lines | https://cursor.com/blog/scaling-agents | Extract of full page. Vendor report |
| S5 | No director; marker-file claims; same-bug stall; duplicate-code clean-up agent | ~2,000 sessions; just under $20,000; 100,000 lines | https://www.anthropic.com/engineering/building-c-compiler | Extract of full page. Vendor report |
| S6 | Coordination helps decomposable, hurts sequential tasks | 260 configs; +80.8% to −70.0%; 58%/285% overhead; 17.2x/4.4x; ~45% | https://arxiv.org/abs/2512.08296 | Extract, first ~100k of ~145k characters. Single preprint |
| S7 | Failure taxonomy for multi-agent systems | 14 modes; 1,600+ traces; 41%–86.7%; 15.7% | https://arxiv.org/abs/2503.13657 | Extract, first ~100k of ~138k characters. Single study |
| S8 | Shared task list, claims under file lock, dependencies, limits | 3–5 teammates suggested | https://code.claude.com/docs/en/agent-teams | Full page text returned. Vendor documentation; feature marked experimental |
| S9 | Director plans, tracks, re-plans | none | https://arxiv.org/abs/2411.04468 | Abstract only |
| S9b | Two ledgers; re-plan on stall count | stall count > 2 (from a diagram) | https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/ | Extract of full page. Vendor article |
| S10 | Reasoning as a graph with aggregation (not used in body beyond context) | 62% quality gain, >31% cost cut on sorting | https://arxiv.org/abs/2308.09687 | Abstract only |
| S11 | Manager-with-tools versus hand-off; parallelism only in code | none | https://openai.github.io/openai-agents-python/multi_agent/ | Extract of full page. Vendor documentation |
| S12 | Partial global plans; authority weights; accept inefficiency | 81 vs 46/48/62 | https://scispace.com/pdf/partial-global-planning-a-coordination-framework-for-40hqwd365y.pdf | Extract of nearly full paper (references cut). Tables partly garbled |
| S12b | Same, earlier paper | none | https://ijcai.org/proceedings/1987/183 | Abstract only |
| S13 | Plan merging; NP-hard; ordering restriction; branch and bound | ~250 expanded of ~250 million | https://www.cs.umd.edu/~nau/papers/yang1992merging.pdf | Extract of full paper |
| S14 | Scheduler/rebuilder; minimality; early cut-off; traces; shallow builds | none | https://www.microsoft.com/en-us/research/wp-content/uploads/2018/03/build-systems.pdf | Extract of nearly full paper |
| S15 | Equality graphs; equality saturation | none | https://arxiv.org/abs/2004.03082 | Abstract only |
| S16 | Version selection NP-complete; three exits | none | https://research.swtch.com/version-sat | Extract of full page |
| S17 | Primary report on replicated data types | — | https://inria.hal.science/inria-00555588/document | NOT READ (access denied) |
| S17w | Merge law; convergence; removal markers | none | https://en.wikipedia.org/wiki/Conflict-free_replicated_data_type | Extract. Tertiary |
| S18 | Duplication cheaper than wrong abstraction; inline and re-extract | none | https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction | Extract of full page. Practitioner essay |
| S19 | Joint programmes did not save money | none on page | https://www.rand.org/pubs/monographs/MG1225.html | Extract of summary page only; report not read |
| S20 | Read tasks parallelise; writes should be centralised | none | https://www.langchain.com/blog/how-and-when-to-build-multi-agent-systems | Extract of full page. Vendor opinion |
| S21 | Multi-query optimisation practical with heuristics | none in abstract | https://arxiv.org/abs/cs/9910021 | Abstract only |
| S22 | Deliberate cloning patterns | 71%, 42%, 33%, 58% rated good | https://cormack.uwaterloo.ca/~migod/papers/2008/emse08-ClonePatterns.pdf | Extract, first ~100k of ~142k characters |
| S23 | Textual and higher-order merge conflicts; speculative analysis | ~17%; ~33%; 9.8 days mean, 1.6 median; 9 systems | https://homes.cs.washington.edu/~mernst/pubs/vc-conflicts-fse2011.pdf | Extract of full paper. Single study |
| S24 | When parallel R&D is justified | none | https://www.rand.org/pubs/research_memoranda/RM2482.html | Abstract only |
| S25 | Same position, different history | none | https://webdocs.cs.ualberta.ca/~mmueller/ghi.html | Extract of short page; the papers it lists not read |
| S26 | Six modular operators; inversion | none | https://www.realoptions.org/papers2009/8.pdf | Extract of full paper. Secondary account; original book not read |
| S27 | Fast-forward, three-way, virtual base, strategies, rename similarity | none | https://git-scm.com/docs/git-merge | Extract of full page |
| S28 | Maintainer chain; merge window; preview tree; reverts | ~1.3% of 9,500+; ~13,000 per cycle; ~1,000/day | https://docs.kernel.org/process/2.Process.html | Extract of full page |
| S29 | Action hash and content store; when sharing is wrong | none | https://bazel.build/remote/caching | Extract of full page. Vendor documentation |
| S30 | Sampling tree search; asymmetric growth | none | https://en.wikipedia.org/wiki/Monte_Carlo_tree_search | Extract. Tertiary |
| S31 | Reduction rules; canonicity; ordering NP-hard | none | https://en.wikipedia.org/wiki/Binary_decision_diagram | Extract. Tertiary |
| S32 | Task networks; undecidable in general | none | https://en.wikipedia.org/wiki/Hierarchical_task_network | Extract. Tertiary |
| S33 | Thresholds, review band, blocking | none | https://en.wikipedia.org/wiki/Record_linkage | Extract. Tertiary |
| S34 | Program equivalence undecidable | none | https://en.wikipedia.org/wiki/Rice%27s_theorem | Extract. Tertiary |
| S35 | 100% rule; no-overlap rule | 80-hour heuristic | https://en.wikipedia.org/wiki/Work_breakdown_structure | Extract. Tertiary |
| S36 | Independence assumption in multi-version software | none | https://en.wikipedia.org/wiki/N-version_programming | Extract. Tertiary |
| S37 | Compaction; supersession; deletion markers; policy trade | none | https://en.wikipedia.org/wiki/Log-structured_merge-tree | Extract. Tertiary |
| S38 | Position table; tree becomes graph; history caveat | 0–50% up to 5x | https://en.wikipedia.org/wiki/Transposition_table | Extract. Tertiary |
| S39 | Extract on third occurrence | none | https://en.wikipedia.org/wiki/Rule_of_three_(computer_programming) | Extract. Tertiary |
| S40 | Structural sharing; mergeable versions | none | https://en.wikipedia.org/wiki/Persistent_data_structure | Extract. Tertiary |
| S41 | Communication overhead with headcount | none | https://en.wikipedia.org/wiki/Brooks%27s_law | Extract. Tertiary |
| S42 | Shared sub-expression only when cheaper | none | https://en.wikipedia.org/wiki/Common_subexpression_elimination | Extract. Tertiary |
| S43 | Announce–bid–award; sub-contracting | none | https://en.wikipedia.org/wiki/Contract_Net_Protocol | Extract. Tertiary |
| S44 | Platform versus product engineering | none | https://en.wikipedia.org/wiki/Product-family_engineering | Extract. Tertiary |
| S45 | Design copies communication structure | none | https://www.melconway.com/Home/Committees_Paper.html | Extract of full page |
| S46 | Few branches, daily merge | ≤3 branches; daily | https://dora.dev/capabilities/trunk-based-development/ | Extract of full page. Survey-based |
| S47 | Commonality diverges over lifecycle | 7 case studies | https://dspace.mit.edu/handle/1721.1/53209 | Abstract only |
| S48 | Two cooperating coding agents do worse than one | 652 task pairs; ~30% lower (abstract; ~50% in introduction, unreconciled); 33.2%; 29.7%; ~20% of steps | https://arxiv.org/html/2601.13295 | Extract, first ~100k of ~158k characters. Single study |
| S49 | Five coordination patterns and their failure modes | none | https://claude.com/blog/multi-agent-coordination-patterns | Extract of full page. Vendor guidance, 2026-04-10 |
| S50 | Mechanical layering; drift clean-up tasks | ~1M lines; ~1,500 merged changes; 3→7 engineers | https://openai.com/index/harness-engineering/ | Extract of full page. Vendor report, 2026-02-11 |
| S51 | Conflict rates between concurrent agent-written changes | 41.7% vs 19.8%; ~42% structural; 747 pairs | https://arxiv.org/abs/2607.04697 | Abstract only. Single preprint |
| S52 | Independently written versions fail together | 27 versions; 1M tests; 551 two-way coincidences; α=0.01 | https://www.kth.se/social/files/564df871f2765419e306178d/KnightLeveson.pdf | Extract of an excerpt |
| S53 | Single-repository model (not used: specifics not on page) | — | https://research.google/pubs/pub45424/ | Landing page only |
| S54 | Classification of merge techniques | none | https://core.ac.uk/download/49669102.pdf ; abstract of the survey itself at https://scilit.com/publications/adb90d71903403b7dff89c8fb4195375 | Extract of full paper (secondary); survey abstract only |
| S55 | Product-line economics; not always the best choice | break-even 2–3 products (cited from another model); examples hypothetical | https://www.sei.cmu.edu/documents/746/2005_005_001_14579.pdf | Extract, first ~100k of ~131k characters |
| S56 | Standing audit of overlap across programmes | 2,148 items; ~$774.3 billion | https://www.gao.gov/duplication-cost-savings | Extract of landing page. Self-reported |
| S57 | Jointly maintained task graph for agent teams | ~148K vs 297K–419K tokens; 4.3 vs 22.8/35.4 overwrites; 80% vs 34–74% accuracy | https://arxiv.org/html/2605.06320 | Extract of full paper. Single preprint, proposed method |
| S58 | When multiple agents help; token multiple | 3–10x | https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them | Extract of full page. Vendor guidance |
| S59 | Orchestrator-workers; sectioning and voting | none | https://www.anthropic.com/engineering/building-effective-agents | Extract of full page. Vendor guidance |

### Not read (wanted, and why not)

- Primary report on conflict-free replicated data types (S17): access denied.
- The foundational query-optimiser framework papers (memo of equivalent groups, cost-bound pruning): one fetch failed, one page not found. Statements about them are marked BACKGROUND.
- A widely discussed practitioner essay on running a "town" of coding agents with a merge queue: fetch failed.
- The original book on modularity and design rules; the full merging survey; the original multi-query optimisation paper; the papers solving the history-interaction problem; the full joint-aircraft report; the full single-repository article; the generalised partial-global-planning and task-environment modelling work: titles or abstracts only.
- Four 2025–2026 agent-orchestration preprints surfaced in search (hierarchical-task-network orchestration, decoupled orchestration, task-adaptive orchestration, decompose-deduce-distribute): search-result titles only.
- No primary source read on programme-level authority over shared components (who owns a platform), nor on AND/OR graph search.

---

## 9. What in this document is synthesis

- The three-sentence pattern (part 1) and the whole operations table (part 2), including the choice of eight operations and the "un-share" operation as a first-class member.
- The claim that the fields' disagreements line up on one axis (exactness of identity × cost of undoing a wrong merge) (part 6).
- The claim that distributed problem solving (3.2) is the closest precedent and is missing from current agent write-ups.
- Reading record linkage (3.9) as the model for fuzzy plan identity.
- Reading the history-interaction problem (3.7) as the general statement of "looks the same is not the same".
- All of part 7 except item 7.
- Every sentence marked SYNTHESIS inline. No source read states the general pattern as a whole.

---

## 10. Corrections and limits added when this draft was brought onto the tracker

Added 2026-11-29 by a different session from the one that wrote parts 1 to 9, for the ticket "How do networks of projects with several directing parties merge, prune and combine their plans, in AI systems and in other fields?" (issue 106). Parts 1 to 9 above are the draft byte for byte as it was found at `/home/claude/passes/s14a/draft.md` (sha256 `44e34189868185432f9d0fdf4432ded0e09fb10830355d03fc4de1182efdef7c`); nothing in them was edited. Where a line below disagrees with a line above, the line below is the one to read.

**What this check was.** A reading of the draft against itself and against the ticket: each mark against the "How read" cell of its source row, figures against each other, counted lists against their counts, body citations against the source table, the body for product names. **What it was not.** No source was fetched again to check a claim, so no figure, quotation or finding above is confirmed by this check, and no "how read" mark is made stronger. Two exceptions, neither a confirmation of the original: one model-written extract of the abstract page of S6 was fetched to check the figure "260 configurations", and the extract gave 260. I could not find the brief the writing session was given, nor a record of the tools it had; "written blind" in the draft's first line is that session's own statement.

### 10.1 Marks that overstate; read them as corrected here

1. **Quotations are not verified as verbatim.** Every source except S8 was read through a model-written extract. The words in quotation marks from S12 (3.2 Limits), S21 (3.6 "significant benefits"), S26 (3.11 "creates a new source of visible information") and S55 (3.10 "is not always the best economic choice") are as an extract gave them. Read each as a paraphrase.
2. **Part 5 item 6, heading "Optimal merging is NP-hard".** Only S13 (plan merging) is cited for that. S31 is an encyclopaedia article about the best variable order, not about merging. S21 (abstract only) is cited for a doubly exponential search space of exhaustive methods, which is not a statement of NP-hardness. Read the heading as: one paper states NP-hardness for plan merging; two weaker sources state related hardness for neighbouring problems. The same limit applies to "Several fields state outright that finding the best merge is NP-hard" in part 2.
3. **Part 5 item 9, "SOURCED [S1, S58]: 3–15 times the tokens".** This joins two figures with different baselines: S58 gives 3 to 10 times a single agent; S1 gives about 15 times a chat and about 4 times a chat for a single agent (3.1 Evidence). No source read gives a range of 3 to 15. Read it as ASSEMBLED and not as one range.
4. **The S48 figure.** The source row says "~30% lower (abstract; ~50% in introduction, unreconciled)". 3.1 carries "(abstract)"; part 5 item 9 ("about 30% lower success") and part 7 item 9 ("the roughly 30% loss") do not. Both carry the same unreconciled limit.
5. **Part 7 item 8, "S52 says correlation is high even for separate human teams".** What 5.11 reports from S52 (read as an extract of an excerpt) is that coincident failures were more frequent than independence predicts and that independence was rejected at the 1% level. "Correlation is high" is stronger than that. Read it as "failures were not independent".
6. **Part 7 item 10, "tasks of minutes (S48, S57)".** No task duration for S48 or S57 is reported anywhere in the draft or its source table. Unsupported as written.
7. **Part 4 item 1, "Build systems achieve minimal rebuilds and cross-user reuse".** S14 and S29 are reported in 3.4 as specifying the mechanism and defining minimality as a property; the draft itself says no measured study was read. Read "achieve" as "are specified to give".
8. **Part 4 closing line, "The support is strongest where identity is exact and mechanical (items 1, 4, 5)".** Item 1 has no measurement read, item 4 rests on an abstract only, item 5 is one paper's experiments in one domain. The line can be read only as "the mechanism is most precisely specified there", not as strongest measured support.
9. **3.4 Evidence, "SYNTHESIS. Ubiquity in practice".** This is recalled general knowledge, not an inference from sources read. By the draft's own definitions it is BACKGROUND.
10. **3.6, the S15 sentences.** S15 was read as an abstract only. The detail given (rules add equivalent forms without destroying the old ones; the best form is selected at the end) and the SYNTHESIS built on it ("which is why rule order stops mattering") rest on an abstract. I did not check whether the abstract holds that detail. Treat as unverified.
11. **3.3 Limits, "SOURCED [S54]: the survey's authors called for more empirical research".** By the source row this comes from the survey's abstract only, or from a secondary account.
12. **3.2 Evidence, S12.** The source row says "Tables partly garbled". The figures 81 and 46–62 and "a central organisation had the lowest actual run time" were read from those tables. Part 6's "had the lowest run time (S12)" carries the same limit.
13. **3.1 Structure, "two leading developers".** "Leading" is the writer's judgement, not a source's. Of the four sources cited, three (S1, S49, S59) are one vendor's.
14. **3.10 Pruned / diverged, S47,** and **part 5 item 1, S19,** are marked in the body as abstract only and summary page only. Part 7 item 5 leans on both ("the human-engineering evidence (S19, S47, S55) suggests") without repeating that limit.

### 10.2 Statements that disagree with each other inside the draft

1. **"Every field names who rules ... None leaves it to the two parties' mutual goodwill at scale"** (part 2) and **"Every old field names an owner"** (part 7 item 6) against: 3.2, "Equal-authority nodes exchange and use information as they see fit"; 3.8, replicated data types converge "with no coordinator"; 3.10, "the sources read do not say how that authority is constituted"; and 3.1, the flat design where each agent decides for itself. The two universal statements do not hold over the draft's own sections. Read "every" as "most of the fields read".
2. **Part 1 sentence 1, "Every field ... ends up converting the forest into a shared graph".** Record linkage (3.9) and the cross-programme audit in 3.10 are not described as doing so. The universal is wider than the sections under it. It is marked SYNTHESIS; it is one writer's reading of twelve fields, most through encyclopaedia articles.
3. **3.3, changes per release.** "about 1.3% of 9,500+ changes in one release" and "Roughly 13,000 changes per release cycle" are both given from S28 with no word on why they differ. Not reconciled; I did not re-read S28.
4. **Part 9, "All of part 7 except item 7"** is synthesis: part 7 item 1 is marked ASSEMBLED in place.

### 10.3 Sentences with no mark

These carry none of the draft's four marks. Read each as SYNTHESIS or BACKGROUND, not as sourced: 3.5 "Who decides" and "Invariant"; 3.6 "Structure", "Pruned. By cost at extraction.", "Who decides" and "Invariant"; 3.7 "Who decides"; 3.10 "Who decides. A programme or platform authority."

### 10.4 The source table

- 62 rows. Read as full page text: 1 (S8). Not read: 1 (S17). Landing page only and not used: 1 (S53). The rest are model-written extracts, of which 9 are abstract only (S9, S10, S12b, S15, S21, S24, S47, S51, and the survey half of S54) and 1 a summary page only (S19).
- **Not primary sources.** 16 rows are encyclopaedia articles (S17w, S30 to S44) and 2 are secondary accounts (S26, S54). Everything in 3.8 and 3.9, and much of 3.6, 3.7, 3.10 and 3.11, rests on these. The draft marks each as tertiary or secondary in place; it does not name a primary source for those claims.
- Rows never cited in the body: S2, S9, S10, S12b, S36, S53 (and S17, not read). They support nothing above.
- Several rows carry 2026 dates or identifiers (S3, S49, S50, S51, S57). They are kept as the draft gave them; not checked.

### 10.5 Against the ticket

- **The ticket asks for one row for each pattern** with: field, source, whether it is a merge, a pruning or a combining, what is acted on, who decides, at what event, what record is left, and whether a result was measured. **The draft does not have that table.** Part 2 has one row per operation (eight operations, of which three are named merge, prune and share) with what it does, what it needs, what happens without it, and source ids. Part 3 gives, per field, structure, detection, merging, pruning, who decides, invariant, evidence and limits. "At what event" and "what record is left" are not columns or headings anywhere; they appear only in passing (for example: on conflict the tool stops; a merge records both parents; deletion markers; a stall counter passing a threshold). I did not build the table: filling the event and record cells would need claims the draft does not make, from sources I did not read.
- **The ticket's question is about several parties each directing their own plan.** The draft's own finding (3.1, part 7 item 1) is that no source it read documents that for AI agent systems as a running system; its AI rows are one tree with sub-trees, peers under one list, and one single-study proposal. Rows from other fields are present (3.2 to 3.11).
- **Products and designs.** Parts 1 to 9 name no product or company outside the source table (checked by search for the names in the table's addresses) and recommend none. Part 2 is a general pattern marked SYNTHESIS; nothing above proposes a design for this handbook or its map.
- Nothing above has been tried on a real system, and this section tested nothing.

---

## 11. Second pass: primary sources read, claims withdrawn, and the table of patterns

Added 2026-11-29 by a third session (not the writer of parts 1 to 9, not the writer of part 10), for issue 106. Parts 1 to 10 above are unchanged. **Where a line here disagrees with a line above, this part is the one to read; a claim this part withdraws is no longer a claim of this file.**

**What this pass was.** (a) For each of the 18 source rows that part 10 found to be encyclopaedia or secondary, an attempt to read the primary source. (b) A second reading of the sources behind each pattern, asking only: what is acted on, who decides, at what event, what record is left, and was anything measured. (c) The table the ticket asks for, in 11.4.

**How sources were read in this pass, and what that allows.** Two ways only.
- *Repository file, read directly, in part.* The file was downloaded from the project's own public repository and the passages named were read as text by me. Quotations from these are verbatim.
- *Extract.* The fetch tool returned a model-written answer to my questions about the page, not the page text. Words in quotation marks are as the extract gave them and were not checked against the page. Several long documents were returned only for their first 100,000 characters; each is marked.
- One page (S8) came back as full page text, as it did for the first session.
- Refused or failed in this pass: three hosts could not be fetched at all (the report host for P16's first address, a university mirror of the same report, and the host first tried for P13); one university address returned a login page; one repository address failed. Direct download works here only for one code-hosting site. Nothing was installed or run from any source. Nothing here has been tried on a real system.

### 11.1 Sources added in this pass

| Id | What it is | Address | How read |
|---|---|---|---|
| P1 | Merge documentation of a distributed version-control tool (`git-merge.adoc`, `merge-strategies.adoc`) | https://github.com/git/git/tree/master/Documentation | Repository files, read directly, in part: description, "fast-forward merge", "true merge", and the strategy entries for the default strategy and for `ours`. Branch `master` as of 2026-11-29 |
| P2 | A kernel project's process document (`Documentation/process/2.Process.rst`) | https://github.com/torvalds/linux/blob/master/Documentation/process/2.Process.rst | Repository file, read directly, in part: the lines on the release cycle, merge window, regressions, subsystem trees, next trees and staging. Same file as S28, which the first session read as an extract of the rendered page |
| P3 | Source of the orchestrator of one open multi-agent system (`_magentic_one_orchestrator.py`) | https://github.com/microsoft/autogen/blob/main/python/packages/autogen-agentchat/src/autogen_agentchat/teams/_group_chat/_magentic_one/_magentic_one_orchestrator.py | Repository file, read directly, in part: the stall counter, the re-planning branch and the ledger update |
| P4 | A build tool's remote-caching document (`docs/remote/caching.mdx`) | https://github.com/bazelbuild/bazel/blob/master/docs/remote/caching.mdx | Repository file, read directly, in part: overview of the cache and "known issues". Same document as S29 |
| P5 | Tutorial text in the source of an equality-graph library (`src/tutorials/_01_background.rs`) | https://github.com/egraphs-good/egg/blob/main/src/tutorials/_01_background.rs | Repository file, read directly, in part |
| P6 | Source and internals manual of one compiler (`gcc/gcse.cc` header and `want_to_gcse_p` comments; `gcc/doc/passes.texi` entry) | https://github.com/gcc-mirror/gcc/blob/master/gcc/gcse.cc | Repository files, read directly, in part (lines 1 to 260 and 808 to 840 of the first; the pass entry of the second). A mirror of the project's repository |
| P7 | Bryant, "Graph-Based Algorithms for Boolean Function Manipulation", 1986 | https://www.cs.cmu.edu/~bryant/pubdir/ieeetc86.pdf | Extract of the paper |
| P8 | O'Neil, Cheng, Gawlick, O'Neil, "The Log-Structured Merge-Tree (LSM-Tree)" | https://www.cs.umb.edu/~poneil/lsmtree.pdf | Extract, first 100,000 of 117,503 characters |
| P9 | Fellegi and Sunter, "A Theory for Record Linkage", 1969 | https://cs.cornell.edu/~shmat/courses/cs6434/fellegi-sunter.pdf | Extract of the paper (a course copy) |
| P10 | Smith, "The Contract Net Protocol", 1980 | https://www.reidgsmith.com/The_Contract_Net_Protocol_Dec-1980.pdf | Extract of the paper (the author's own copy) |
| P11 | Erol, Hendler, Nau, "Complexity results for HTN planning", 1996 | https://www.cs.umd.edu/~nau/papers/erol1996complexity.pdf | Extract of the paper |
| P12 | Rice, "Classes of Recursively Enumerable Sets and Their Decision Problems", 1953 | https://www.ams.org/journals/tran/1953-074-02/S0002-9947-1953-0053041-6/S0002-9947-1953-0053041-6.pdf | Extract of the paper |
| P13 | Kocsis and Szepesvári, "Bandit based Monte-Carlo Planning" | https://cs.nyu.edu/~shasha/papers/uct.pdf | Extract of the paper (a course copy) |
| P14 | Kishimoto and Müller, "A General Solution to the Graph History Interaction Problem", 2004 | https://cdn.aaai.org/AAAI/2004/AAAI04-102.pdf | Extract of the paper |
| P15 | A space agency's Work Breakdown Structure Handbook, 2021 | https://www.nasa.gov/wp-content/uploads/2023/08/nasa-work-breakdown-structure-handbook.pdf | Extract, in two calls covering characters 0 to 100,000 and 100,000 to the end (125,763) |
| P16 | Shapiro, Preguiça, Baquero, Zawirski, "Conflict-free Replicated Data Types" (conference paper; the report S17 is still not read) | https://www.cs.tufts.edu/~nr/cs257/archive/marc-shapiro/CRDTs_SSS-2011.pdf | Extract of the paper (a course copy) |
| P17 | Driscoll, Sarnak, Sleator, Tarjan, "Making Data Structures Persistent", 1989 | https://www.cs.cmu.edu/~sleator/papers/another-persistence.pdf | Extract, first 100,000 of 109,296 characters |
| P18 | Collette, Iacono, Langerman, "Confluent Persistence Revisited", 2011 | https://arxiv.org/abs/1104.3045 | Abstract page only. The abstract does not define the term; nothing is taken from it |

Read again in this pass, as extracts, with the questions above: S1, S4, S5, S12 (first 100,000 of 103,643 characters), S13, S14 (first 100,000 of 102,742), S16, S18, S21 (abstract page only), S22 (first 100,000 of 142,294), S23, S46, S50, S55 (first 100,000 of 131,087), S56, S57. S8 again as full page text.

Looked for and not obtained: the book behind S26 (two publisher or index pages held only a citation or an abstract; one repository address failed); the survey behind S54 (an index page gave part of its abstract and no text); the book behind S41 (search found only encyclopaedia pages and write-ups); the book behind S39 (not looked for online; it is a printed book); any primary definition of the "100% rule" (it is not in P15).

### 11.2 The 18 rows that were encyclopaedia or secondary: what became of each

"Withdrawn" means: no primary source for it was read, so it is no longer a claim of this file. A withdrawn claim may well be true; this file does not say.

| Row | Disposition | What now stands, and on what |
|---|---|---|
| S17w | Replaced by P16 | P16, extract: the merge is a least upper bound, which is "commutative", "idempotent" and "associative"; state is "monotonically non-decreasing across updates"; convergence "does not require to solve consensus". **Corrected:** "no common ancestor" is not a statement of P16 as read; it is my inference from the definition and is SYNTHESIS. **Corrected:** P16 as read does not say removal markers "grow without bound"; it names a "tombstone set" and says a known garbage-collection algorithm "may be adapted" to discard such entries. |
| S30 | Replaced by P13 | P13, extract: selection maximises an estimated value plus a bonus that depends on visit counts; the rule "never stops exploring", so weak actions are sampled less, not cut; the tree is built "in an incremental manner". **Withdrawn:** "this can miss trap lines". |
| S31 | Replaced by P7 | P7, extract: a reduced graph has no vertex whose two children are the same and no two vertices with isomorphic sub-graphs; "every function has a unique representation" under one shared variable order, so "testing for equivalence simply involves testing whether the two graphs match exactly"; size "is highly sensitive to this ordering". **Corrected:** the paper as read calls finding the best order "coNP-Complete", not NP-hard. |
| S32 | Replaced by P11 | P11, extract: plan existence is undecidable in general ("strictly semi-decidable"); restricted forms run from polynomial time (primitive, totally ordered, propositional) through NP-complete (primitive networks) to EXPSPACE-complete (regular). **Corrected:** "range from NP-complete upward" becomes "from polynomial upward". Added from P11: "if subtasks in the expansions for different tasks can be interleaved, then planning is undecidable". |
| S33 | Replaced in part by P9 | P9, extract: three decisions (link, possible link, non-link); pairs scored by the ratio of two probabilities; two thresholds; the middle decision "will require expensive manual linkage operations"; blocking restricts comparison to a subspace and treats pairs outside it as "implicit positive non-links", lowering one error and raising the other. **Withdrawn:** "deterministic linkage requires exact identifier agreement"; "robust systems make several blocking passes". |
| S34 | Replaced in part by P12 | P12, extract: "no nontrivial class is completely recursive". **Withdrawn as a sourced claim:** "whether two programs compute the same function is undecidable in general". P12 as read does not speak of program equivalence. 3.6 "Limits stated" and part 5 item 8, first bullet, now rest on P12's theorem only; the step to program equivalence is unverified BACKGROUND. |
| S35 | Replaced in part by P15 | P15, extract: the structure is "a product-oriented family tree"; a proper one does not allocate "a single element of work scope to two or more WBS elements"; its dictionary is to "eliminate duplication and overlap of work assignments". **Withdrawn:** the "100% rule" (not found in either part of P15); "unclear responsibility" as the reason; "deliverable-oriented" (P15 says product-oriented). Part 2's mention of "the 100% rule" as an invariant goes with it. |
| S36 | Struck | Never cited in the body. |
| S37 | Replaced in part by P8 | P8, extract: a memory component is merged into a disk component by a "rolling merge" when it "reaches a threshold size near the maximum allotted"; a "delete node entry" migrates outward and "annihilates the associated entry when it is encountered". **Withdrawn:** "newer entries supersede older" (not in P8 as read); "merging often costs writes and saves reads; merging rarely does the reverse". What P8 gives instead: inserts become much cheaper and "indexed finds requiring immediate response will lose I/O efficiency in some cases". The SYNTHESIS built on the withdrawn sentence ("when to merge is a tunable cost trade") is withdrawn with it. |
| S38 | Replaced in part by P14 | P14, extract: a transposition table is "a large cache that keeps results of previous searches"; cached results "may be unreliable because they ignore the path used to reach the position"; the remedy stores with each entry "an additional 64-bit field to encode a signature of the path" and verifies by search before reuse. S25 (the author's own page, extract) still stands beside it. **Withdrawn:** the speed-up figures "0–50% ... up to five times"; "a table keyed by a hash of the position"; "turns the search tree into a graph" (P14 says the state space is "a directed graph"; it does not say the table makes it one). |
| S39 | Not replaced | **Withdrawn:** the rule "tolerate two copies, extract on the third" (3.11 "When"; part 5 item 3 keeps only S18; part 6 row 1 loses "wait for the third copy"). |
| S40 | Replaced in part by P17 | P17, extract: a structure is persistent if it "allows access to any version, old or new, at any time"; earlier methods copy "the entire access path and all other changed nodes"; the authors' method copies a node only when it is full. **Withdrawn:** "the strongest form allows two versions to be merged" (not in the part of P17 read; P18's abstract does not define it). S40 was also cited in 3.3 for "history is a directed acyclic graph"; that now rests on P1 alone ("a merge commit that has both of them as its parents"). |
| S41 | Not replaced | **Withdrawn:** 3.11 "Coordination cost" and its mention in part 5 item 9. |
| S42 | Replaced by P6, for one compiler | P6, read directly: the pass builds "the hash table of expressions", performs data-flow analysis, deletes "the redundant instructions" and copies the value to a new register; "excessive PRE and Hoisting of constant leads to increased register pressure"; the distance an expression may be moved is limited by its cost. **Narrowed:** "share only when holding it costs less than recomputing" is now: one compiler's source limits sharing by a cost-and-distance rule and names register pressure and spilling as the cost of overdoing it. "Spills can be slower than recomputing" as a general statement is withdrawn. |
| S43 | Replaced by P10 | P10, extract: "Individual nodes are not designated a priori as managers or contractors; these are only roles"; "A contractor may further partition a task and award contracts to other nodes"; "The manager can also terminate contracts with a termination message". |
| S44 | Replaced in part by S55 | S55 (a primary report, extract, already in the table): products are built from a core asset base, "a collection of artifacts that have been designed specifically for use across the portfolio". **Withdrawn:** "common and variable requirements, reference architecture, variability model" and the two-process description. |
| S26 | Not replaced | **Withdrawn:** the six operators and everything said of "inversion" (3.11 "Share"; part 2 row 3 loses S26 as an observation). |
| S54 | Not replaced | **Withdrawn:** the classification of merge methods (3.3 "Merged", second sentence) and "the survey's authors called for more empirical research" (3.3 "Limits"). |

Also withdrawn, because they name no source read: the two BACKGROUND statements (3.6 "Pruned", the memo of equivalent groups; 3.4 "Evidence", as part 10 re-marked it) and the eight unmarked sentences listed in 10.3. Where one of those is a "who decides" cell, 11.4 gives what a source read in this pass says instead.

**Source ids in parts 1 to 9 after this table.** Wherever parts 1 to 9 cite one of these ids, including the "Observed in" column of part 2 and the tables of part 6, read: S17w as P16, S30 as P13, S31 as P7, S32 as P11, S33 as P9, S34 as P12, S35 as P15, S37 as P8, S38 as P14 (with S25), S40 as P17, S42 as P6, S43 as P10, S44 as S55, each only as far as the row above says the primary source carries the claim. S26, S36, S39, S41 and S54 fall away and support nothing.

**What still rests on less than a full reading of a primary source** (unchanged, stated so it is not missed): S9, S10, S12b, S15, S21, S24, S47, S51 are abstracts only; S19 is the publisher's summary page of a report not read; S52 is an extract of an excerpt; S12, S14, S22, S55, P8, P15, P17 and S6, S7, S48 were returned only in part. Each is a primary source or its publisher's own page; none is a full reading.

### 11.3 What the second reading changed or settled in parts 1 to 10

1. **Two change counts from one source (10.2 item 3): settled.** P2, read directly: "of the over 9,500 patches which went into the 2.6.38 kernel, only 112 (around 1.3%) were directly chosen by" the top maintainer; and separately "A typical release can contain about 13,000 changesets". The first is one named release; the second is a typical one.
2. **3.3 "Evidence", the preview tree "specifically so that conflicts between trees are found early".** P2 says developers "will be interested in what other changes are pending to see whether there are any conflicts to worry about" and that reviewers and testers "want access to the changes in their integrated form". "Specifically" is stronger than the text.
3. **3.1 "Pruned", the stall rule.** P3, read directly: the test is `if self._n_stalls >= self._max_stalls`; the counter rises when the progress ledger reports no progress or a loop, and otherwise falls by one, not below zero. The draft's "stall count > 2" came from a diagram.
4. **3.1 and part 2 on S57.** S57, second extract: the seven operators are DISCOVER, ASSIGN, CLAIM, COMPLETE, RELEASE, CLOSE, VERIFY. None merges and none removes; "Nodes are never deleted". So S57 is a jointly kept graph that combines discovered sub-tasks; it is not evidence of merging or pruning by agents.
5. **Part 7 item 10, "tasks of minutes" (10.1 item 6).** Now supported for S57 only: 2.1 to 5.3 minutes per task for the proposed method, by the second extract. Still unsupported for S48.
6. **3.3 "Limits", S23.** Second extract: "about 33%" is of 399 merges from three of the nine systems; the paper's conclusion gives 16% where its section gives about 17%; the tool was evaluated only in a way the paper calls "preliminary and qualitative".
7. **3.3 "Evidence", S46.** The page read does not call its evidence a survey; it says "Analysis of DORA data from 2016 and 2017".
8. **3.2, S12.** Second extract: the four figures are 81 (local only), 46 (lateral), 48 (central), 62 (ring), simulated time units. The other columns were not reliably readable, so "a central organisation had the lowest actual run time" is **withdrawn**. The plan record as read is a tuple of name, creation time, pointers to component plans, goals, long-term strategy and planned interactions; ratings are used to weigh plans but "carries a rating" as a field is not confirmed. The paper gives no value for the deviation threshold.
9. **3.5.** S16, second extract: the page names no record of the chosen versions.
10. **3.11, S22.** Second extract: the four shares are 71.2%, 41.9%, 32.9% and 57.7%, judged by the paper's two authors, who call the judgement "subjective".

### 11.4 One row for each pattern

**Reading the table.** *Kind* is the ticket's three words, used so: **merge** = two diverged versions or plans of the same thing are made one; **pruning** = a branch, unit or copy is removed, stopped or left to die; **combining** = separate parts are brought into one whole or one shared copy. Where a pattern is none of the three, the cell says so and says what it is. *Measured* says what the source read reports, not what is true of the field. **nf** = not found in the source read. A cell is filled only from a source read in this pass or from the draft's sourced lines; nothing is filled from general knowledge. No row is given for a withdrawn claim.

**Rows from AI agent systems.** None of these sources describes several parties each directing their own plan and reconciling them; each is one lead with workers, peers under one list, or a proposal (3.1, part 7 item 1).

| # | Pattern | Source, how read | Kind | What is acted on | Who decides | At what event | What record is left | Measured or only described |
|---|---|---|---|---|---|---|---|---|
| A1 | The lead compiles its workers' results | S1, extract (twice) | Combining | The findings each worker returns | The lead agent | When workers return; the lead "decides whether more research is needed"; the loop ends "once sufficient information is gathered" | The lead's plan saved to memory; a later pass adds source locations to the report. A record of the compiling itself: nf | Vendor's internal evaluation of the whole system (90.2%; token multiples). The compiling step is not measured |
| A2 | Sharper task boundaries in the hand-off, after workers duplicated each other | S1, extract | None of the three: prevention | The task description given to each worker | Whoever writes the lead's instructions | After duplication was seen | nf | Described; one example of duplication, no rate |
| A3 | Claim by lock file | S5, extract (twice) | None of the three: a claim that prevents a second copy | A named task | Each agent for itself; the version-control tool makes the second claimant pick another task | On taking a task; the lock is removed after the agent pulls, merges and pushes | A text file in a tasks directory; commit history showing locks taken and released; per-run logs | Described; no duplicate-work rate |
| A4 | Each worker pulls, merges and pushes | S5, S4, extracts | Merge | A worker's changes against the shared line | The worker itself resolves conflicts (both sources) | On finishing a task (S5); nf (S4) | Commits | Described: conflicts "frequent" (S5), "minimal" (S4); no rate in either |
| A5 | A separate integrator role, tried and removed | S4, extract | Merge | Workers' changes; conflict resolution and quality control | The integrator, until removed | nf | nf | Described: it "created more bottlenecks than it solved" |
| A6 | One agent given the job of coalescing duplicate code | S5, extract | Combining | Code that re-implements existing functions | The person running the system assigned the role; the agent chose what to coalesce | nf (a standing role) | nf beyond commits | Described |
| A7 | A judge at the end of each cycle, then a fresh start | S4, extract | Pruning (of a run's accumulated state) | Whether the run goes on | A judging agent | End of each cycle | nf | Described |
| A8 | Shared task list with claims and dependencies | S8, full page text | None of the three: a claim | A task (pending, in progress, completed; blocked while a dependency is open) | The lead assigns, or a team member claims for itself under a file lock | A member claims the next unassigned, unblocked task after finishing one; a completed task unblocks its dependants | A task-list directory that "stays on disk after the session ends"; a team configuration file removed when the session ends | Described; the feature is marked experimental |
| A9 | The lead synthesises the members' findings | S8, full page text | Combining | Members' findings | The lead | "when finished"; in one example, "after they finish" | nf | Described |
| A10 | Shutting a team member down | S8, full page text | Pruning | A member's session | The person asks; the lead sends a shutdown request; the member "can approve, exiting gracefully, or reject with an explanation" | On request | The configuration is updated as members leave | Described |
| A11 | The plan is replaced when a stall counter reaches its limit | P3, repository file read directly; S9b, extract | Pruning (the plan in force is replaced) | The task ledger's facts and plan | The orchestrator's code | The counter reaches the set maximum | A log line ("Stall count exceeded, re-planning with the outer loop..."); the new facts and plan are assigned over the old in the orchestrator's state and sent to the group; that the old plan is kept anywhere: nf in the part read | Code and vendor article; no measurement of the rule read |
| A12 | Recurring background tasks that find deviations and open small corrective changes | S50, extract (twice) | Nearest is pruning (deviating copies are refactored away); the source uses neither word | Code that departs from stated rules | Background agent tasks; a person may review; most changes are "automerged" | "On a regular cadence"; who starts them: nf | The change requests; updated quality grades; rules kept in the repository | Vendor report, one team; not measured |
| A13 | A jointly kept task graph (proposed) | S57, extract (twice) | Combining (sub-tasks found by workers join one graph). No operator merges or removes | Nodes (sub-tasks) and dependency edges | A worker proposes a node and the lead accepts or rejects; only the lead assigns, releases, closes or adds verification | A stalled node is released when a heartbeat flags it | The graph itself, called "an evolving record", returned at the end; a change log: nf | Measured by its authors: about 148K tokens against 297K to 419K; 4.3 overwrites a trial against 22.8 and 35.4; three small tasks, ten trials per condition |

**Rows from other fields.**

| # | Field | Pattern | Source, how read | Kind | What is acted on | Who decides | At what event | What record is left | Measured or only described |
|---|---|---|---|---|---|---|---|---|---|
| B1 | Distributed problem solving | Related local plans are grouped into one partial global plan | S12, extract (twice) | Combining | Plans of several nodes whose goals relate; their planned actions are joined and sorted by estimated end time | Each node, under a separate organisation that sets authority: a received plan's rating times an authority weight must beat the local one | When a node receives plan information | The partial global plan: name, creation time, pointers to the plans it covers, goals, strategy, planned interactions | Simulation, one domain: 81 against 46, 48 and 62 |
| B2 | Distributed problem solving | A node aborts work another node has already done | S12, extract | Pruning | The node's activities in the overlapping area | The node | When the other node's partial result arrives | nf | One simulated example |
| B3 | Distributed problem solving | Announce, bid, award; a manager may end a contract | P10, extract | Award: none of the three (allocation). Termination: pruning. Combining of results: "not in document" | A task; a contract and its sub-contracts | The manager; "satisfactory" is task-specific | Award when a satisfactory bid arrives; termination at the manager's decision, conditions not given | Award message; interim and final reports; a contract structure listing manager, report recipients, results and sub-contracts | Described; an illustrative simulation, no figures |
| B4 | Version control | Three-way merge against the common ancestor | P1, repository files read directly | Merge | Two lines of history since they diverged | The tool, where changes do not overlap; "a merge stops if there's a conflict that cannot be resolved automatically", and the person resolves | When the merge command is run | "a new commit along with the names of the two parent commits and a log message"; the prior tip is saved; on conflict the index "records up to three versions" and the files carry conflict markers. A fast-forward makes no new commit | Described here. Conflict rates measured separately in S23 |
| B5 | Version control | A merge that keeps one side whole | P1, repository file read directly | Pruning | The other branches' changes, "effectively ignoring all changes from all other branches" | The person who picks the strategy | At the merge | A merge whose result is the current side's tree; "meant to be used to supersede old development history of side branches" | Described |
| B6 | Version control at scale | A chain of maintainers' trees pulled upward in a merge window | P2, repository file read directly | Combining | Patches each maintainer has selected in a subsystem tree | Each subsystem maintainer selects; the top maintainer agrees to pull, and "trusts the subsystem maintainers" | "When the merge window opens", about two weeks in each cycle | The trees; patches carried with "authorship information and other metadata" | Counts given, not a study: 112 of over 9,500 patches in one release chosen directly at the top; about 13,000 changesets in a typical release |
| B7 | Version control at scale | A tree that gathers all subsystem trees ahead of the window | P2, repository file read directly | Combining (a trial one) | All subsystem trees, as "a snapshot of what the mainline is expected to look like" | That tree's maintainer assembles it | Before the merge window | The assembled trees, announced on mailing lists | Described |
| B8 | Version control at scale | Reverting regressions; removing staging code with no progress | P2, repository file read directly | Pruning | Patches that cause regressions; staging drivers "not seeing regular progress" | nf | "during the stabilization period"; "eventually" | nf | Described |
| B9 | Version control | Likely merges done speculatively in the background, then built and tested | S23, extract (twice) | Merge (a trial one) | Pairs of developers' committed work, on clones | The tool makes the trial; the developer decides the real merge | "In a continual" way; the trigger: nf | Relationship states shown to the developer (same, ahead, behind, textual, build or test conflict) | History of nine systems measured (about 17%; about 33% of 399; 9.8 days mean). The tool itself: "preliminary and qualitative" |
| B10 | Version control | Few branches, merged to the main line at least daily | S46, extract (twice) | Merge | Each developer's small batch of work | Each developer | "At least once a day" | nf | The page cites analysis of its own data for 2016 and 2017; the method is not on the page |
| B11 | Build systems | A shared store of results keyed by hash | S14, extract (twice); P4, repository file read directly | Combining (one stored result serves many builds and users) | The outputs of a build action | The build tool, mechanically | When an action's hash is found in the cache, its output is retrieved; new outputs are uploaded | "The action cache, which is a map of action hashes to action result metadata" and "a content-addressable store (CAS) of output files"; traces of keys and dependency hashes | Described; S14 as read reports no measurements |
| B12 | Build systems | Early cut-off | S14, extract (twice) | Pruning | Tasks downstream of a rebuilt task | The build system | When a rebuilt task's result is unchanged | The traces | Described |
| B13 | Package resolution | One version chosen to satisfy every dependant | S16, extract (twice) | Merge | The dependants' version constraints | The package manager's algorithm | At install (the page's example) or build | "Not on page" | A proof (NP-complete under four assumptions); nothing measured |
| B14 | Package resolution | Several versions allowed to coexist | S16, extract (twice) | None of the three: a merge declined | The same constraints | The design of the package manager | nf | nf | Described |
| B15 | Compilers | Redundant computations of one expression replaced by one | P6, repository files read directly | Combining | Expressions computed more than once in a function | The compiler pass; candidates limited by a cost-and-distance rule | During that pass of compilation, run once | A hash table of expressions during the pass; a lasting record: nf | The source comment reports a study of substitutions per pass (1,208 in the first, 577 in the second, falling after) |
| B16 | Compilers | Equality saturation: equivalent forms are added, not replaced | P5, repository file read directly; S15, abstract only | Merge (of equivalence classes), non-destructive | Classes of equivalent expressions | The rewrite rules, mechanically; then "a procedure for picking a single represented term ... that is optimal according to some cost function" | Each rule match unions classes; extraction comes after | The graph, which keeps every equivalent form | Described in the part read |
| B17 | Query planning | Sub-expressions shared across a batch of queries | S21, abstract only | Combining | "common sub-expressions, either within a single query, or across multiple" | Cost-based heuristics | nf | nf | The abstract claims "significant benefits" on one benchmark's queries; no figures in it |
| B18 | Planning | Separately made plans merged by replacing mergeable actions | S13, extract (twice) | Merge | Actions in the same equivalence class across plans, replaced by one cheaper action | The algorithm | After a plan has been made for each goal | The merged plan itself; a separate record: "not in document" | One domain: 250 nodes expanded of 250,592,571 at the largest size |
| B19 | Planning | Best-first branch and bound | S13, extract (twice) | Pruning | Partial merged plans (search nodes) | A lower bound on cost | During the search | nf | The same experiment |
| B20 | Search | Sampling tree search | P13, extract | Nearest is pruning, but soft: weak branches are sampled less and never cut | Actions at each node | A formula over value estimates and visit counts | Each sampled episode | A value estimate and visit counters per state and action | Measured on random game trees and one stochastic domain |
| B21 | Search | A cache of results for positions reached by different paths, with a path signature | P14, extract; S25, extract | Combining (one stored result serves several paths) | A position's stored result | The program; a stored result met by a new path is verified by search before reuse | On reaching a stored position | The table entry plus a 64-bit signature of the path | Measured on problems in two games; overhead called "negligible" |
| B22 | Data structures | Reduction of a decision graph | P7, extract | Merge (isomorphic sub-graphs) and pruning (a vertex whose two children are the same) | Vertices of the graph | The reduction procedure | At the end of the main routines that build a graph | An integer label per vertex and one representative per label | Measured: verification of arithmetic units up to 64 bits |
| B23 | Data structures | Persistent structures: versions share unchanged nodes | P17, extract of part | Combining (sharing) | Nodes of the structure | The update procedure | Each update | Version stamps, a version list, access arrays per version | Analytical bounds; no experiment in the part read |
| B24 | Data structures | Rolling merge between components | P8, extract of part | Merge | Entries of a smaller component into a larger one | The system | The smaller component passes a threshold size | A checkpoint log holding, among other things, the merge cursor positions | Analytical; "no experimental measurements" |
| B25 | Data structures | Deletion by a marker that meets its entry during merging | P8, extract of part | Pruning | The entry to be deleted | The system | During merges; when the marker itself is discarded: not stated | The marker, until then | Analytical |
| B26 | Data structures | Replicas merged by a least upper bound | P16, extract | Merge | The states of two replicas | The merge method; no consensus | A replica "occasionally sends its local state to some other replica, which merges the state thus received" | A record of the merge: nf. For removals, a tombstone set | Definitions and proofs only |
| B27 | Record linkage | Two records judged to be one unit, by score and two thresholds | P9, extract | Combining | A pair of records | The linkage rule; the middle band goes to manual work | For each pair compared | "Not in document" | A mathematical theory; no empirical result |
| B28 | Programme management | No work in two elements of one tree; changes to the tree under formal approval | P15, extract of both parts | None of the three: a rule against overlap inside one tree. Overlap between two projects' trees: "not in document" | The elements of one project's structure | The project manager approves; for some, the programme office | Revision "at major transitional points"; on changes of scope | A dictionary entry per element with "Date, revision number, revision authorization and approved changes" | Described |
| B29 | Programme management | A standing yearly review of overlap across programmes | S56, extract (twice) | None of the three: detection and recommendation. The reviewer does not merge | Programmes of many agencies | The legislature and the agencies act; the reviewer identifies | Yearly | The yearly reports; a searchable list of recommendations | The reviewer's own figures: 2,148 items, about $774.3 billion |
| B30 | Product-line engineering | A core asset base built for use across a set of products | S55, extract of part (twice) | Combining | "a collection of artifacts that have been designed specifically for use across the portfolio" | "organizational decision makers"; no role named | The scenarios modelled: a new line, a new product, a new version, converting existing products | The asset base, said to include the scope definition and a production plan | An economic model with hypothetical examples; break-even "between two and three products", from another model's data |
| B31 | Product families | Planned commonality falls over the lifecycle | S47, abstract only | None of the three: divergence observed | Shared parts of a product family | nf | nf | nf | Seven case studies, by the abstract |
| B32 | Software practice | Inline a wrong abstraction back into its callers, then extract again | S18, extract (twice) | None of the three: un-sharing | Shared code that has gathered parameters and conditionals | The individual programmer; no role or review named | When you find yourself "passing parameters and adding conditional paths through shared code" | "Not on page" | An opinion essay; nothing measured |
| B33 | Software practice | Deliberate forking, with a possible later merge | S22, extract of part (twice) | The fork: none of the three (a deliberate copy). Later: merge, or one replaces the other | A driver, a platform variant, an experimental copy | "developers"; no role named | Examples only: a new hardware family; an experiment that must not risk the stable version | The paper says groups of cloned drivers "should be clearly identified" and differences documented; in one system authors "explicitly reference the file they have duplicated" | Two systems, four samples: 71.2%, 41.9%, 32.9%, 57.7% judged good, by the authors, "subjective" |

**No row, and why.** The operator the draft called "inversion" and the "extract on the third copy" rule (withdrawn, 11.2). The joint-programme finding (S19) and the case for parallel efforts (S24) are evidence about cost, not patterns with a decider and an event, and neither was read beyond a summary or abstract. Single-threaded writing (S3, S20) is a prevention; the draft gives no event or record for it and it was not read again. Hierarchical task networks (P11) describe a structure and its complexity; as read they say nothing of merging, pruning or combining.

**What the table shows about its own gaps.** These are counts of the cells above, not a claim about the fields. "What record is left" is nf, "not in document" or "not on page" in 15 of 46 rows (in one of them, "nf beyond commits"). "At what event" is wholly nf in 5 rows and nf in part in several more. Among the merge rows, a record that names both things merged is stated for the version-control tool (B4: both parents and a message). In the AI-system rows that remove something (A7, A10, A11), no source read says what is kept of the removed plan, state or member itself.

### 11.5 Against the ticket, after this pass

- **Every claim names a primary source and says how it was read.** After 11.2, each claim still standing as SOURCED or ASSEMBLED rests on a source that is the project's, author's or publisher's own text, with its reading stated (extract, part, abstract only, summary page only, or repository file read directly). Claims for which no such source was read are withdrawn, not kept with a warning. Statements marked SYNTHESIS are the first writer's inferences, or mine where I say so; each names the sections or sources it is drawn from, and no source states them.
- **One row for each pattern.** 11.4: 13 rows from AI agent systems, 33 from other fields.
- **No product recommended, no design proposed.** This part names projects and papers only in the source table of 11.1 and recommends none. It proposes nothing for this handbook or its map.
- **Not done in this pass.** No source was read in full as page text except S8 and the repository passages named. S17, S53 and the four preprints named by title in 3.1 remain unread. Nothing was tested.

---

## 12. Passages removed

Added 2026-11-29 by a fourth session (not the writer of any part above), for issue 118 on the ticket of issue 106. It removed from parts 1 to 9 the sentences that part 11 withdrew, and the parts of the first writer's synthesis that rested only on one of them. It did no research, read no source and reviewed nothing else. Parts 10 and 11 were not edited; they describe parts 1 to 9 as they stood at commit `8bd72fe`, where the removed text can still be read. Parts 1 to 9 are therefore no longer the first session's draft byte for byte.

**Why.** The ticket's first "Resolved when" line reads "Every claim in it names a primary source and says how that source was read". Part 11 withdrew these claims because no primary source for them was read, and left them printed in place. A sentence with no source is still a claim: the handbook's manual on evidence gives a claim with no pointer that opens the lowest grade and the basis GUESS, and has no class of passage that is not a claim (ARA-005 Sections 2 and 4). So they were taken out, not kept with a rule for reading them. Removal does not say that any of them is false (11.2: "A withdrawn claim may well be true; this file does not say").

**Removed, by heading and first words.** Each place carries a marker that names its item here. "11.2 Sxx" names the row of 11.2 that withdrew the claim.

| Item | Where | What was removed (first words) | Why |
|---|---|---|---|
| 1 | Part 2, row 1 (Identify), "What it needs" | "a position hash," | Synthesis resting only on item 18 (11.2 S38). |
| 2 | Part 2, row 3 (Share), "Observed in" | "S26," | 11.2 S26: "part 2 row 3 loses S26 as an observation". |
| 3 | Part 2, row 4 (Merge), "Observed in" | ", S54" | 11.2 S54: not replaced; supports nothing. |
| 4 | Part 2, "An invariant" | "the 100% rule;" | 11.2 S35: "Part 2's mention of "the 100% rule" as an invariant goes with it". |
| 5 | 3.2 Evidence | "; a central organisation had the lowest actual run time among coordinated variants" | 11.3 item 8: withdrawn, columns not reliably readable. |
| 6 | 3.3 Structure, the citation | ", S40" | 11.2 S40: the sentence now rests on P1 alone, which 11.2 reads for S27. |
| 7 | 3.3 Merged, second sentence | "SOURCED [S54] (secondary, summarising the standard survey): merge methods are classed as textual, syntactic, semantic or structural" | 11.2 S54. |
| 8 | 3.3 Limits stated, last sentence | "SOURCED [S54]: the survey's authors called for more empirical research" | 11.2 S54. |
| 9 | 3.4 Evidence | "SYNTHESIS. Ubiquity in practice;" | 10.1 item 9 re-marked it BACKGROUND; withdrawn by 11.2, "Also withdrawn". "I did not read a measured cache-hit study" stays. |
| 10 | 3.5 Who decides | "A solver, or a fixed rule." | Unmarked sentence (10.3); withdrawn by 11.2, "Also withdrawn". |
| 11 | 3.5 Invariant | "One version per package (or per major line)." | The same. |
| 12 | 3.6 Structure | "Expression or plan trees." | The same. |
| 13 | 3.6 Shared | "; too many held values cause spills that can be slower than recomputing" | 11.2 S42: withdrawn as a general statement. |
| 14 | 3.6 Pruned (two statements) | "By cost at extraction." and "BACKGROUND (not read; the two primary sources failed to load): rule-based optimisers keep a memo of groups" | The first is unmarked (10.3), the second BACKGROUND; both withdrawn by 11.2, "Also withdrawn". |
| 15 | 3.6 Who decides | "A cost model." | Unmarked (10.3); withdrawn. |
| 16 | 3.6 Invariant | "Semantics preserved by every rewrite." | Unmarked (10.3); withdrawn. |
| 17 | 3.6 Limits stated | "SOURCED [S34] (tertiary): whether two programs compute the same function is undecidable in general." | 11.2 S34: withdrawn as a sourced claim; "unverified BACKGROUND". |
| 18 | 3.7 Overlap detected, second sentence | "SOURCED [S38] (tertiary): a table keyed by a hash of the position recognises a state reached by a different order of moves." | 11.2 S38 withdrew "a table keyed by a hash of the position", the subject of the sentence; the whole sentence was removed. |
| 19 | 3.7 Merged, last sentence | "SOURCED [S38]: reuse of stored results turns the search tree into a graph." | 11.2 S38. |
| 20 | 3.7 Pruned | ", and this can miss trap lines" | 11.2 S30. |
| 21 | 3.7 Who decides | "A bound, or a visit-count formula balancing exploitation against exploration." | Unmarked (10.3); withdrawn. |
| 22 | 3.7 Evidence | "SOURCED [S38] (tertiary): reported speed-ups from 0–50% in complex positions up to five times in simple ones." | 11.2 S38. |
| 23 | 3.8 Persistent structures | "The strongest form allows two versions to be merged." | 11.2 S40. |
| 24 | 3.8 Log-structured merge trees (three statements) | "newer entries supersede older;", "Merging often costs writes and saves reads; merging rarely does the reverse." and "SYNTHESIS: *when* to merge is a tunable cost trade, not a correctness question." | 11.2 S37; the synthesis "is withdrawn with it". |
| 25 | 3.9 (two statements) | "Deterministic linkage requires exact identifier agreement." and "; robust systems make several blocking passes" | 11.2 S33. |
| 26 | 3.10 Structure (three statements) | "deliverable-oriented", "children account for exactly 100% of the parent, and", "and unclear responsibility" | 11.2 S35. The sentence still says "Two rules" and now gives one. |
| 27 | 3.10 Shared | "Product-line engineering separates building the shared platform (common and variable requirements, reference architecture, variability model) from building each product on it." and the citation "[S44] (tertiary)," | 11.2 S44: the list and the two-process description are withdrawn. |
| 28 | 3.10 Who decides | "A programme or platform authority." | Unmarked (10.3); withdrawn. The synthesis after it stays and now refers to an authority the line no longer names. |
| 29 | 3.11 Share | "SOURCED [S26] (secondary account of the standard text on modularity). Six operators on a modular design" (the whole bullet) | 11.2 S26. |
| 30 | 3.11 When | "SOURCED [S39] (tertiary). A practitioner rule: tolerate two copies, extract on the third" (the whole bullet) | 11.2 S39. |
| 31 | 3.11 Coordination cost | "SOURCED [S41] (tertiary). Adding people to a late project delays it" (the whole bullet) | 11.2 S41. |
| 32 | Part 5 item 3 | ", S39" and "and rule of thumb" | 11.2 S39: "part 5 item 3 keeps only S18". |
| 33 | Part 5 item 7 | "Past a point, recomputing is cheaper." | The general statement of item 13 again (11.2 S42). The heading and its citation stay; 11.2 gives what one compiler's source says. |
| 34 | Part 5 item 8, first bullet | "SOURCED [S34]: undecidable in general for programs." | 11.2 S34. |
| 35 | Part 5 item 9 | "SOURCED [S41]: communication overhead with headcount." | 11.2 S41. |
| 36 | Part 6, row "When to merge" | "3.11: wait for the third copy;" | Synthesis resting only on item 30 (11.2 S39). |
| 37 | Part 6, row "Central or flat?" | "and had the lowest run time (S12)" | Synthesis resting only on item 5 (11.3 item 8). |

Counts: 31 statements in part 3 (21 that carried a source mark, 2 BACKGROUND, 8 unmarked); 4 repeats of them in part 5; 7 parts of the first writer's synthesis (4 in part 2, 1 in 3.8 and 2 in part 6); 2 citations (items 6 and 27).

**Read and left in place, with the reason.**
- **The source table of part 8.** It is the first session's record of what it read, and was not edited. Its rows for S26, S36, S39, S41 and S54 now support nothing in the body. Its "Finding used" and "Figure" cells still name withdrawn claims in a few words: "100% rule" (S35), "Program equivalence undecidable" (S34), "supersession; ... policy trade" (S37), "tree becomes graph" and "0–50% up to 5x" (S38), "mergeable versions" (S40). Read none of these as a claim of this file. The line under "Not read" that says "Statements about them are marked BACKGROUND" points to a statement that is item 14.
- **Sentences that part 11 corrected and did not withdraw.** They still stand in parts 1 to 9 in the first wording, and 11.2 and 11.3 govern them: 3.8 replicated types, "no common ancestor" (the third session's inference, not the source's) and "these can grow without bound" (not in P16 as read); 3.8 decision diagrams and part 5 item 6, "NP-hard" (P7 as read: "coNP-Complete"); 3.7 Structure, "from NP-complete upward" (P11: from polynomial upward); 3.3 Evidence, "specifically"; 3.1 Pruned, the stall rule; 3.2 Structure, "carries a rating" (not confirmed); 3.6 Shared, "only when holding it costs less than recomputing" (narrowed to one compiler).
- **Limits that part 10 stated and nobody withdrew.** 10.1 items 1 to 8, 10, 13 and 14 and 10.2 items 1, 2 and 4, among them "tasks of minutes (S48, S57)" in part 7 item 10, which 11.3 item 5 leaves unsupported for S48, and the 3.6 synthesis "which is why rule order stops mattering", which rests on an abstract.
- **Synthesis that leans on a removed sentence and on something else.** Part 1 sentence 3, "meaning-level sameness is undecidable in general", and the 3.6 synthesis under "Limits stated": by 11.2 they rest on P12's theorem; the step from it to program equivalence has no source read. Part 2 row 5, "newer supersedes older": 3.3 "Pruned" still holds a superseding strategy on S27. Part 6, row "Who decides?": its "(3.4, 3.6, 3.7)" now points to two removed cells; 11.4 gives what the sources say there. Part 6, row "Is duplication waste?", "3.10 no-overlap rule": the rule stays on P15.

**What still does not meet the letter of "every claim names a primary source".** Every statement marked SYNTHESIS in parts 1 to 7 and 9: each is an inference that names the sections it is drawn from, and no source states it. The corrected sentences listed above, until they are reworded to what 11.2 says. The words in the source table listed above. The weak readings 11.2 lists (8 abstracts, 1 summary page, 1 extract of an excerpt, several sources returned in part).

**Not done.** No source was read or fetched. Parts 1 to 9 were searched for each id and phrase that 11.2, 11.3 and 10.3 withdraw, and each hit was read; they were not checked sentence by sentence against every source row. Nothing here has been tried on a real system.
