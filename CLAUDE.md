# Agent Handbook: instructions for a session

1. Read `HANDOFF.md` first. It holds the state, the next free numbers and the open items.
2. Read `library/front/KERNEL.md` before judging or changing any rule. Open manual sections only as it points you to them.
3. Before changing anything under `library/`, read `library/front/read.html` Section 7. All ten of its change rules bind you, among them: glossary first, add at ends, never renumber, give every difference a D number. Give every term decision an N number as well: that is the practice of `library/front/log.html`, not a rule Section 7 states.
4. One writer at a time in `library/`. Never merge two manuals in parallel.
5. Before committing a library change, run `python3 tools/chk.py library` and fix what it reports.
6. Before designing anything, look for an existing, tested solution and build from it (ARA-004).
7. Do not add held-out test cases or their answer keys to this repository.
8. Say plainly what was tested and what was not. Nothing here has been run on a real system.
9. Update `HANDOFF.md` before you stop.
10. For how this effort is run today (the briefs, the roles as practised, the known faults), read `operations/README.md`.
