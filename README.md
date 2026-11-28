# Agent Handbook

A practical handbook for setting up and maintaining AI agent environments at any scale. Tool-neutral rules, an audit you can run on your own setup, and a feedback loop so the rules are corrected by real use.

> **Status: unproven.** Nothing in this handbook has been run on a real system yet. Most of its principles are marked SYNTHESIS: assembled from research and reasoning, not measured. The numbers in worked examples are illustrations, not tested thresholds. The point of this repository is to change that, one field record at a time.

## What is here

| Path | What it is |
|---|---|
| `library/` | The handbook: twelve manuals (ARA-001 to ARA-012, "Agent Rule Architecture") and their front pages. Open `library/index.html` in a browser, or read the plain-text forms below. |
| `library/front/KERNEL.md` | **Start here.** The first reading level: twenty principles, thirty signs, and a path for one person with one session. |
| `library/front/SYMPTOMS.md` | A lookup of every fault row in every manual. Use it when the kernel does not name your problem. |
| `library/front/GLOSSARY.md` | Every term, defined once. |
| `library/sessions/sN/` | Each manual with its sources, its build transcript and the research summary it came from. |
| `tools/` | The mechanical checks run on the library before each publish. |
| `research/drafts/` | The blind research drafts that later manuals were merged from. |
| `HANDOFF.md` | Current state, how a change is made, and what is open. Read this before changing anything. |

## How to read it

The handbook is built for progressive disclosure. Read the kernel. Open a manual section only when the kernel points you there and your situation needs it. On held-out test cases, a reader who works this way returned the same findings as a reader of all twelve manuals, having read about a tenth as much. Those tests measure whether readers agree; they do not show that following the rules makes a system behave better.

## What the manuals cover

1. Where a rule lives and what enforces it
2. Coordination between sessions
3. Standing: who a session acts for and who is present
4. Looking for existing solutions before building
5. Evidence, citation and trust in claims
6. Improving the rules from cases
7. The person: oversight, approval and capacity
8. The working context
9. Verifiable work and the loop
10. Tools and interfaces
11. Records, privacy and retention
12. Trust and risk: how authority to act alone is earned, bounded and withdrawn

## What good looks like

Success here is not adoption. It is rules gaining evidence:

- **Findings the owner accepts.** When an audit raises ten findings and the owner rejects six, the rules are wrong.
- **Symptoms that stay fixed.** A rule was applied to a named problem; did the problem come back?
- **Rules moving off SYNTHESIS.** Each field record promotes or demotes a rule.
- **Rules nobody cites.** Candidates for removal.
- **Gaps reported and closed**, especially by people who did not write this.

## What is planned

- An audit that reads a repository, reports where it departs from the handbook, and changes nothing.
- A small, private-by-default feedback record so results from real use can come back.
- A written process for turning a reported gap into a reviewed change.

## How it was made

Each manual came from a research session that was not shown the existing library, followed by a merge into the library by one session at a time, an independent review, and fixes. Differences between manuals are numbered and logged (`library/front/log.html`) instead of being silently resolved. The whole library was written by AI sessions under one person's direction; sources were mostly read through model-written extracts of web pages, and each manual's sources page says how each source was read.

## Contributing

Not open yet: there is no licence and no contribution process. Both are coming. Until then, issues describing where a rule was wrong, unclear or missing in your own use are the most useful thing you can send.
