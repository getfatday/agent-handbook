#!/usr/bin/env python3
"""Class K (issue 51): the two gate comment forms, and the selection of class K.

Pull request 1 of the class K mechanism (research/findings/class-k-mechanism.md at 7bcc018,
Sections 2, 3 and 5, accepted on issue 51). Nothing here merges. Two parts:

1. The gate comment forms (Section 2). The workflow .github/workflows/class-k-gate.yml runs
   `classk.py comment` from main's copy of this file. The FIRST LINE of a comment on a pull
   request is one of these two, exactly, and nothing else on that line:

       READY <sha>            a reading that says READY at <sha>      sets gate/reading
       VERDICT ready <sha>    the directing session's ready at <sha>  sets gate/verdict

   <sha> is 40 lowercase hexadecimal characters, the full sha of the pull request's head.
   One space between words, no space before or after, upper and lower case as shown. A
   carriage return at the end of the line (a comment posted with CRLF) is dropped; nothing
   else is. Lines after the first are not read, so the rest of the comment is free.

2. The selection of class K (R3 = research/findings/narrow-merge-class.md at 068a404,
   Section 7, steps 5 and 6; the allowance accepted on issue 51). A pull request is in
   class K at commit S only if, in the file list of S against the base:
     - every file has status "added" (no modification, rename, copy or removal);
     - every filename begins with "research/";
     - no part of any filename is .claude, CLAUDE.md, CLAUDE.local.md or AGENTS.md,
       compared without regard to case;
     - there are at most 3 files, at least 1;
     - the lines added are at most 500 in all, and the lines deleted are 0;
     - every file has a diff that GitHub shows (a "patch"): GitHub gives no patch for a
       binary file or for one whose diff is too large to show, so its text cannot be read
       in the comparison, and it is refused. GitHub still counts the lines of a file too
       large to show; the entry is refused for the missing patch, not because it has no
       lines. This last rule is not in R3; it narrows the class and is this file's choice;
     - the merges of class K in the period are fewer than 5. The count is given by the
       caller (--merged-in-period); `merge` (part 3) counts them from GitHub.
   The file list is of the commit judged, S, not of the pull request's head at the call
   (reading 1 of the research, note (a)): `select` reads GitHub's comparison of the base
   with S, named by its full sha, which does not move when the head branch moves. The
   pull request's own file list (GET /pulls/{n}/files) is never read here.

3. The merge and the stop (pull request 2 of the class K mechanism; the brief on issue 51,
   comment 7323029916). `classk.py merge` is run by .github/workflows/class-k-merge.yml
   and `classk.py stop` by .github/workflows/class-k-stop.yml, each from main's copy, with
   a token of the owner's App (APP_TOKEN) and the job's own read-only token (GH_TOKEN).

   WHAT COUNTS. A status counts only if the App set it (its creator is APP_BOT), and only
   the latest such status of its context at that sha (note 6 of reading 3). A status of
   the same name set by anyone else is never read as one.

   THE STOP'S STATE lives in commit statuses that the App sets at one fixed commit, ANCHOR
   (the first commit of main). GitHub has no call that deletes a commit status, so a
   record, once set, stays. Context class-k/stop: one record per start of the stop, state
   failure, its description the start's key. Context class-k/merge: one reservation per
   merge, set just before the merge call, its description "#<number> <sha>".
   THE CLEAR. The environment's variable CLASS_K_STOPS_CLEARED holds "none" (no record is
   cleared) or the id of one class-k/stop record of the App's. Class K is stopped unless
   it holds "none" and the App has set no record, or it holds the id of the App's newest
   record. So every new record stops class K, whatever the variable holds: a new record is
   the newest, and its id is not the one the variable held. Absent or empty also stops
   class K: the environment must hold the variable, so that a variable of that name at
   the repository or organization level, which `vars` reads when the environment holds
   none, is never read (and class-k-merge.yml refuses while such a variable exists). Only
   the owner sets it: neither the App nor a workflow's own token has a permission that
   writes an environment's variables. Turning class K on again is his act of setting it
   to the id of the newest record, after reading why the records were set.

   A START IS RECORDED, AND THE RECORD STOPS. A start found by `sweep` that the App has not
   yet recorded (its key is the description of no record of the App's) is recorded at
   once, and refuses the merge in the run that found it. A start already recorded stops
   class K through its record, by the clear above, and no longer by itself: so the
   owner's clear turns class K on again after a stop by comment, T5, T2 or an unreserved
   merge, while those stay in the windows that the sweep reads. Two starts are also
   conditions that hold whatever the records: class-k-stop.yml not active, and the
   number of the allowance (the count of the selection).

   THE STARTS. Each is found by `sweep`, which both commands run, so that a merge is
   refused whenever a start holds, even if the stop's own workflow could not run:
     T5      a merge into main by the App whose files, read from the merge commit against
             its first parent, are not class K (the same file rules as `select`);
     unreserved  a merge into main by the App with no reservation (not made by `merge`);
     T2      a merge by the App whose second parent is not a sha it reserved for that
             pull request;
     number  the merges of class K in the last 7 days have reached 5 (the allowance);
     stop workflow  class-k-stop.yml is not active (disabled, or absent from main);
     hand    a comment whose first line is exactly "STOP class K", by anyone, on any issue
             or pull request (read by its own run of class-k-stop.yml, and by every sweep
             for the comments of the last 30 days); or a manual run of class-k-stop.yml.
   A start is recorded once per key. A merge is refused while a start holds that is not
   yet recorded, while the records are not cleared, while class-k-stop.yml is not active,
   and while the number is reached.

Exit codes of the command line: 0 yes (a form, or class K; for merge and stop: done, with
what was done printed); 1 no, with the reasons printed; 2 a fault of the call or of
GitHub's answer (nothing is decided, and nothing is merged). Any failure to read or parse
GitHub's answer is such a fault, among them an answer cut off in its body and no answer
within TIMEOUT seconds: it ends with exit 2 and a message, not a traceback.

Tests: tools/test_classk.py (T0), run by .github/workflows/class-k-t0.yml.
"""
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.request

READING = "gate/reading"
VERDICT = "gate/verdict"
SHA_RE = re.compile(r"[0-9a-f]{40}")
FORMS = (
    (READING, re.compile(r"READY ([0-9a-f]{40})")),
    (VERDICT, re.compile(r"VERDICT ready ([0-9a-f]{40})")),
)

PREFIX = "research/"
INSTRUCTION_PARTS = {".claude", "claude.md", "claude.local.md", "agents.md"}  # casefolded
MAX_FILES = 3
MAX_ADDITIONS = 500
MAX_MERGES_IN_PERIOD = 5  # fewer than this many in the period
GITHUB_COMPARE_FILE_CAP = 300  # GitHub's comparison lists at most 300 files
TIMEOUT = 30  # seconds, given to urlopen: for the connection and for each read of the socket


def parse_comment(body):
    """Return (context, sha) if the first line of body is a gate form, else None."""
    if not isinstance(body, str):
        return None
    first = body.split("\n", 1)[0]
    if first.endswith("\r"):
        first = first[:-1]
    for context, form in FORMS:
        m = form.fullmatch(first)
        if m:
            return context, m.group(1)
    return None


def gate_reasons(sha, head_now):
    """Reasons not to set a gate status at sha, when the pull request's head is head_now."""
    if not isinstance(head_now, str) or not SHA_RE.fullmatch(head_now):
        return ["the pull request's head is not a full sha: %r" % (head_now,)]
    if sha != head_now:
        return ["the comment names %s; the pull request's head is %s" % (sha, head_now)]
    return []


def select_reasons(files, merged_in_period):
    """Reasons that a file list is not class K. An empty list means class K."""
    if not isinstance(files, list):
        return ["the file list is not a list"]
    return file_reasons(files) + count_reasons(merged_in_period)


def file_reasons(files):
    """The file rules of class K alone (no count): used by select and by trigger T5."""
    reasons = []
    if not isinstance(files, list):
        return ["the file list is not a list"]
    if not files:
        reasons.append("no file")
    if len(files) > MAX_FILES:
        reasons.append("%d files, more than %d" % (len(files), MAX_FILES))
    if len(files) >= GITHUB_COMPARE_FILE_CAP:
        reasons.append("the list may be cut at %d files" % GITHUB_COMPARE_FILE_CAP)
    additions = 0
    for f in files:
        if not isinstance(f, dict):
            reasons.append("an entry is not an object")
            continue
        name = f.get("filename")
        if not isinstance(name, str) or not name:
            reasons.append("an entry has no filename")
            continue
        status = f.get("status")
        if status != "added":
            reasons.append("%s: status %r, not 'added'" % (name, status))
        if "previous_filename" in f:
            reasons.append("%s: has a previous filename (%r)" % (name, f.get("previous_filename")))
        if not name.startswith(PREFIX):
            reasons.append("%s: not under %s" % (name, PREFIX))
        parts = name.split("/")
        bad = [p for p in parts if p.casefold() in INSTRUCTION_PARTS]
        if bad:
            reasons.append("%s: a part is an instruction name (%s)" % (name, ", ".join(bad)))
        if any(p in ("", ".", "..") for p in parts):
            reasons.append("%s: an empty, '.' or '..' part" % name)
        a, d = f.get("additions"), f.get("deletions")
        if not isinstance(a, int) or isinstance(a, bool) or a < 0:
            reasons.append("%s: additions not a count (%r)" % (name, a))
        else:
            additions += a
        if d != 0 or isinstance(d, bool):
            reasons.append("%s: deletions %r, not 0" % (name, d))
        if not isinstance(f.get("patch"), str):
            reasons.append("%s: GitHub shows no diff (binary, empty or too large)" % name)
    if additions > MAX_ADDITIONS:
        reasons.append("%d lines added, more than %d" % (additions, MAX_ADDITIONS))
    return reasons


def count_reasons(merged_in_period):
    """Reasons from the count of class K merges in the period (fewer than 5 passes)."""
    reasons = []
    if merged_in_period is None:
        reasons.append("the count of class K merges in the period was not given")
    elif not isinstance(merged_in_period, int) or isinstance(merged_in_period, bool) or merged_in_period < 0:
        reasons.append("the count of class K merges in the period is not a count")
    elif merged_in_period >= MAX_MERGES_IN_PERIOD:
        reasons.append("%d class K merges in the period, not fewer than %d"
                       % (merged_in_period, MAX_MERGES_IN_PERIOD))
    return reasons


class Fault(Exception):
    """A fault of the call or of GitHub's answer: nothing is decided."""


def compare_url(repo, base, sha, api="https://api.github.com"):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo or ""):
        raise Fault("repository %r is not owner/name" % (repo,))
    if not SHA_RE.fullmatch(sha or ""):
        raise Fault("the commit judged must be a full sha, not %r (a name can move)" % (sha,))
    if not re.fullmatch(r"[A-Za-z0-9_./-]+", base or "") or ".." in base:
        raise Fault("base %r is not a plain ref or sha" % (base,))
    return "%s/repos/%s/compare/%s...%s" % (api, repo, base, sha)


def files_of_commit(repo, base, sha, token, opener=None):
    """GitHub's file list of the commit sha against base (three-dot comparison).

    The URL names sha, so the list is of that commit whatever the head branch holds now.
    """
    url = compare_url(repo, base, sha)
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "class-k-selection",
        **({"Authorization": "Bearer " + token} if token else {}),
    })
    opener = opener or (lambda r: urllib.request.urlopen(r, timeout=TIMEOUT))
    try:
        with opener(req) as r:
            data = json.load(r)
    except Exception as e:
        # Any failure to read or parse the answer decides nothing: among them URLError and a
        # timeout (OSError); http.client.IncompleteRead, an answer cut off in its body, and
        # every other http.client.HTTPException; a malformed answer (ValueError).
        raise Fault("comparison %s: %s: %s" % (url, type(e).__name__, e))
    if not isinstance(data, dict) or not isinstance(data.get("files"), list):
        raise Fault("comparison %s: no file list in the answer" % url)
    if data.get("status") not in ("ahead", "diverged"):
        raise Fault("comparison %s: status %r, not ahead or diverged" % (url, data.get("status")))
    return data["files"]


# ---------------------------------------------------------------------------------------
# Part 3: the merge and the stop (pull request 2). See the module's docstring.

ANCHOR = "49c578b5b77c4bc891829a50ae09fee593d7e347"  # the first commit of main (no parent)
STOP_CONTEXT = "class-k/stop"
MERGE_CONTEXT = "class-k/merge"
STOP_WORKFLOW = "class-k-stop.yml"
STOP_LINE = "STOP class K"
RECORD_ISSUE = 51
CHECK_NAME = "check"
CHECK_APP_ID = 15368  # GitHub Actions, the source of "check" in ruleset 28410161
PERIOD = datetime.timedelta(days=7)
SWEEP = datetime.timedelta(days=30)  # how far back the reservations are read for T5 and T2
ANCHOR_ROOM = 900  # GitHub takes at most 1000 statuses per sha and context
MAX_PAGES = 50
API = "https://api.github.com"
REPO_RE = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
APP_BOT_RE = re.compile(r"[a-z0-9][a-z0-9-]*\[bot\]")
VERDICT_DESC_RE = re.compile(r"#([0-9]{1,9}): VERDICT ready, comment [0-9]+")
RESERVATION_RE = re.compile(r"#([0-9]{1,9}) ([0-9a-f]{40})")
NEXT_RE = re.compile(r'<([^>]+)>\s*;\s*rel="next"')


def _d(x):
    return x if isinstance(x, dict) else {}


def parse_time(s):
    """GitHub's time, YYYY-MM-DDTHH:MM:SSZ, as an aware datetime; anything else is a fault."""
    try:
        return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=datetime.timezone.utc)
    except (TypeError, ValueError):
        raise Fault("time %r is not of the form YYYY-MM-DDTHH:MM:SSZ" % (s,))


def by_app(statuses, context, app_bot):
    """The statuses of one context whose creator is the App, newest first (by id).

    A status of the same context set by anyone else is left out: it counts for nothing.
    """
    out = [s for s in statuses if isinstance(s, dict) and s.get("context") == context
           and _d(s.get("creator")).get("login") == app_bot
           and isinstance(s.get("id"), int) and not isinstance(s.get("id"), bool)]
    return sorted(out, key=lambda s: s["id"], reverse=True)


def latest_by_app(statuses, context, app_bot):
    found = by_app(statuses, context, app_bot)
    return found[0] if found else None


def verdict_number(description):
    """The pull request number in the description the gate writes for gate/verdict."""
    m = VERDICT_DESC_RE.fullmatch(description) if isinstance(description, str) else None
    return int(m.group(1)) if m else None


def pr_reasons(pr, repo, default_branch, sha):
    """Reasons not to merge pull request pr at sha (its state, base, head and sha)."""
    if not isinstance(pr, dict):
        return ["GitHub's answer holds no pull request"]
    reasons = []
    if pr.get("state") != "open":
        reasons.append("the pull request is %s, not open" % (pr.get("state"),))
    if pr.get("draft") is not False:
        reasons.append("the pull request is a draft (draft: %r)" % (pr.get("draft"),))
    base = _d(pr.get("base")).get("ref")
    if base != default_branch:
        reasons.append("its base is %r, not %s" % (base, default_branch))
    head = _d(pr.get("head"))
    head_repo = _d(head.get("repo")).get("full_name")
    if head_repo != repo:
        reasons.append("its head is in %r, not %s" % (head_repo, repo))
    if head.get("sha") != sha:
        reasons.append("its head is %s, not %s" % (head.get("sha"), sha))
    return reasons


def check_reasons(check_runs):
    """The latest check run "check" of GitHub Actions at the sha must be completed/success."""
    if not isinstance(check_runs, list):
        return ["no list of check runs"]
    runs = [r for r in check_runs if isinstance(r, dict) and isinstance(r.get("id"), int)]
    if not runs:
        return ["no check run %r at this sha" % CHECK_NAME]
    latest = max(runs, key=lambda r: r["id"])
    if (latest.get("status"), latest.get("conclusion")) != ("completed", "success"):
        return ["the latest %r is %s/%s, not completed/success"
                % (CHECK_NAME, latest.get("status"), latest.get("conclusion"))]
    return []


def switch_is_on(value):
    """The switch CLASS_K_MERGE merges only when it is exactly "on"."""
    return value == "on"


def parse_stop_comment(body):
    """True if the first line of body is exactly STOP_LINE (a final carriage return dropped)."""
    if not isinstance(body, str):
        return False
    first = body.split("\n", 1)[0]
    if first.endswith("\r"):
        first = first[:-1]
    return first == STOP_LINE


def reservation_desc(number, sha):
    return "#%d %s" % (number, sha)


def parse_reservation(description):
    m = RESERVATION_RE.fullmatch(description) if isinstance(description, str) else None
    return (int(m.group(1)), m.group(2)) if m else None


def reservations(anchor_statuses, app_bot):
    """The App's reservations at the anchor, as dicts. A malformed one is a fault."""
    out = []
    for s in by_app(anchor_statuses, MERGE_CONTEXT, app_bot):
        got = parse_reservation(s.get("description"))
        if got is None:
            raise Fault("a reservation by the App has description %r" % (s.get("description"),))
        out.append({"number": got[0], "sha": got[1], "at": parse_time(s.get("created_at")),
                    "id": s["id"]})
    return out


CLEARED_NONE = "none"
CLEARED_ID_RE = re.compile(r"[1-9][0-9]{0,19}")


def clear_value(records):
    """What CLASS_K_STOPS_CLEARED must hold for these records (the App's, newest first)."""
    return str(records[0]["id"]) if records else CLEARED_NONE


def stop_reasons(anchor_statuses, app_bot, cleared):
    """Reasons that class K is stopped, or that a stop could not be recorded.

    Not stopped only if cleared is "none" and the App has set no record, or cleared is the
    id of the App's newest record. Any new record is the newest, so it stops class K.
    """
    reasons = []
    records = by_app(anchor_statuses, STOP_CONTEXT, app_bot)
    newest = ("; the newest is %d (%s), set %s"
              % (records[0]["id"], records[0].get("description"), records[0].get("created_at"))
              if records else "")
    if cleared is None or cleared == "":
        reasons.append("CLASS_K_STOPS_CLEARED is absent or empty: the environment class-k-gate "
                       "must hold it (now %s), so that no variable of that name at another "
                       "level is read" % clear_value(records))
    elif cleared == CLEARED_NONE:
        if records:
            reasons.append("class K is stopped: %d stop record(s) by the App at the anchor, and "
                           "CLASS_K_STOPS_CLEARED is none%s" % (len(records), newest))
    elif isinstance(cleared, str) and CLEARED_ID_RE.fullmatch(cleared):
        if not records:
            reasons.append("CLASS_K_STOPS_CLEARED is %s, and the App has set no stop record at "
                           "the anchor (it must be none)" % cleared)
        elif int(cleared) != records[0]["id"]:
            reasons.append("class K is stopped: %d stop record(s) by the App at the anchor, and "
                           "CLASS_K_STOPS_CLEARED is %s, not the id of the newest%s"
                           % (len(records), cleared, newest))
    else:
        reasons.append("CLASS_K_STOPS_CLEARED is %r: neither none nor the id of a record" % (cleared,))
    for context in (STOP_CONTEXT, MERGE_CONTEXT):
        n = sum(1 for s in anchor_statuses if isinstance(s, dict) and s.get("context") == context)
        if n >= ANCHOR_ROOM:
            reasons.append("the anchor holds %d statuses of %s (any creator); GitHub takes at "
                           "most 1000, so a record may not be settable" % (n, context))
    return reasons


def period_count(resv, merges, now):
    """Merges of class K in the last 7 days: the larger of the App's reservations and the
    App's merges in the period, so a reservation whose merge failed still counts."""
    cutoff = now - PERIOD
    a = sum(1 for x in resv if x["at"] > cutoff)
    b = sum(1 for m in merges if m["merged_at"] > cutoff)
    return max(a, b)


def start_conditions(merges, resv, now, workflow):
    """The starts of the stop that hold, as (key, why). A key is at most 140 characters.

    merges: the App's merges into main, each {"number", "merge_commit", "merged_at",
    "parents", "file_reasons"}; resv: the App's reservations; workflow: {"state",
    "updated_at"} of class-k-stop.yml ("absent" when GitHub does not know it).
    """
    starts = []
    for m in merges:
        n = m["number"]
        if m["file_reasons"]:
            starts.append(("T5 #%d" % n, "the App's merge of #%d (%s) is not class K, read from "
                           "the merge commit against its first parent: %s"
                           % (n, m["merge_commit"], "; ".join(m["file_reasons"]))))
        reserved = {x["sha"] for x in resv if x["number"] == n}
        if not reserved:
            starts.append(("unreserved #%d" % n, "the App merged #%d (%s) with no reservation: "
                           "not by classk.py merge" % (n, m["merge_commit"])))
        elif len(m["parents"]) != 2 or m["parents"][1] not in reserved:
            starts.append(("T2 #%d" % n, "the App's merge of #%d (%s) has parents %s; its second "
                           "parent is not a sha reserved for it (%s)"
                           % (n, m["merge_commit"], m["parents"], ", ".join(sorted(reserved)))))
    count = period_count(resv, merges, now)
    if count >= MAX_MERGES_IN_PERIOD:
        cutoff = now - PERIOD
        recent = [m for m in merges if m["merged_at"] > cutoff]
        if recent:
            key = "number #%d" % max(recent, key=lambda m: m["merged_at"])["number"]
        else:
            key = "number r%d" % max((x for x in resv if x["at"] > cutoff), key=lambda x: x["id"])["id"]
        starts.append((key, "%d merges of class K in the last 7 days: the number of the "
                       "allowance (%d) is reached" % (count, MAX_MERGES_IN_PERIOD)))
    state = _d(workflow).get("state")
    if state != "active":
        starts.append((("stop workflow %s %s" % (state, _d(workflow).get("updated_at") or ""))
                       .strip()[:140],
                       "%s is %s, not active: a stop by hand may not have started" % (STOP_WORKFLOW, state)))
    seen, out = set(), []
    for key, why in starts:
        if key not in seen:
            seen.add(key)
            out.append((key[:140], why))
    return out


def fence(lines):
    """Text from GitHub (file names among it) inside a code block, so no mention or markup acts."""
    body = "\n".join(str(x).replace("```", "'''")[:400] for x in list(lines)[:60])
    return "```text\n%s\n```" % body


class GitHub:
    """A small REST client. Every failure to read or parse an answer is a Fault."""

    def __init__(self, token, opener=None, api=API):
        self.token = token
        self.api = api
        self.opener = opener or (lambda r: urllib.request.urlopen(r, timeout=TIMEOUT))
        self.calls = []

    def call(self, method, path, body=None):
        url = path if path.startswith(self.api + "/") else self.api + path
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(url, data=data, method=method, headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "class-k-merge",
            **({"Content-Type": "application/json"} if data is not None else {}),
            **({"Authorization": "Bearer " + self.token} if self.token else {}),
        })
        self.calls.append((method, url, body))
        try:
            try:
                with self.opener(req) as r:
                    code, raw, headers = getattr(r, "status", 200), r.read(), r.headers
            except urllib.error.HTTPError as e:
                code, headers = e.code, e.headers
                raw = e.read() if e.fp is not None else b""
            parsed = json.loads(raw) if raw else None
        except Exception as e:
            raise Fault("%s %s: %s: %s" % (method, url, type(e).__name__, e))
        return code, parsed, headers

    def get(self, path):
        code, data, _ = self.call("GET", path)
        if code != 200:
            raise Fault("GET %s: %s %s" % (path, code, _d(data).get("message")))
        return data

    def post(self, path, body):
        code, data, _ = self.call("POST", path, body)
        if code not in (200, 201):
            raise Fault("POST %s: %s %s" % (path, code, _d(data).get("message")))
        return data

    def pages(self, path):
        url = path
        for _ in range(MAX_PAGES):
            code, data, headers = self.call("GET", url)
            if code != 200 or not isinstance(data, list):
                raise Fault("GET %s: %s, not a list" % (url, code))
            yield data
            m = NEXT_RE.search((headers.get("Link") if headers is not None else None) or "")
            if not m:
                return
            url = m.group(1)
            if not url.startswith(self.api + "/"):
                raise Fault("a next page outside the API: %r" % url)
        raise Fault("GET %s: more than %d pages" % (path, MAX_PAGES))

    def all(self, path):
        return [x for page in self.pages(path) for x in page]


def anchor_statuses(app, repo):
    return app.all("/repos/%s/commits/%s/statuses?per_page=100" % (repo, ANCHOR))


def merge_facts(app, repo, pr, opener=None):
    """One App merge as start_conditions reads it: parents and the file reasons (T5)."""
    mc = pr.get("merge_commit_sha")
    if not isinstance(mc, str) or not SHA_RE.fullmatch(mc):
        raise Fault("#%s: merge commit %r" % (pr.get("number"), mc))
    commit = app.get("/repos/%s/commits/%s" % (repo, mc))
    parents = [_d(p).get("sha") for p in _d(commit).get("parents") or []]
    if not parents or not all(isinstance(p, str) and SHA_RE.fullmatch(p) for p in parents):
        raise Fault("%s: parents %r" % (mc, parents))
    files = files_of_commit(repo, parents[0], mc, app.token, opener=opener or app.opener)
    return {"number": pr["number"], "merge_commit": mc, "merged_at": parse_time(pr.get("merged_at")),
            "parents": parents, "file_reasons": file_reasons(files)}


def sweep(app, actions, repo, default_branch, app_bot, now, opener=None):
    """Read from GitHub what the starts of the stop need, and find which hold."""
    anchor = anchor_statuses(app, repo)
    resv = reservations(anchor, app_bot)
    numbers = {x["number"] for x in resv if x["at"] > now - SWEEP}
    cutoff = now - PERIOD
    for page in app.pages("/repos/%s/pulls?state=closed&base=%s&sort=updated&direction=desc"
                          "&per_page=100" % (repo, default_branch)):
        done = False
        for p in page:
            if not isinstance(p, dict) or not isinstance(p.get("number"), int):
                raise Fault("a pull request in the list is malformed")
            if parse_time(p.get("updated_at")) <= cutoff:
                done = True  # sorted by updated_at; a merge in the period was updated in it
                break
            if p.get("merged_at") and parse_time(p["merged_at"]) > cutoff:
                numbers.add(p["number"])
        if done:
            break
    merges = []
    for n in sorted(numbers):
        pr = _d(app.get("/repos/%s/pulls/%d" % (repo, n)))
        if pr.get("merged") is True and _d(pr.get("merged_by")).get("login") == app_bot:
            merges.append(merge_facts(app, repo, pr, opener))
    # Stops by hand in the last 30 days, read again here, so that one whose own run of
    # class-k-stop.yml never ran (disabled, or cancelled) still starts the stop.
    since = (now - SWEEP).strftime("%Y-%m-%dT%H:%M:%SZ")
    hands = []
    for c in app.all("/repos/%s/issues/comments?since=%s&sort=created&direction=asc&per_page=100"
                     % (repo, since)):
        if isinstance(c, dict) and parse_stop_comment(c.get("body")) and isinstance(c.get("id"), int):
            hands.append(("hand comment %d" % c["id"], "a stop by hand: comment %s by %s"
                          % (c.get("html_url"), _d(c.get("user")).get("login"))))
    code, wf, _ = actions.call("GET", "/repos/%s/actions/workflows/%s" % (repo, STOP_WORKFLOW))
    if code == 404:
        workflow = {"state": "absent", "updated_at": ""}
    elif code == 200 and isinstance(wf, dict):
        workflow = {"state": wf.get("state"), "updated_at": wf.get("updated_at")}
    else:
        raise Fault("the state of %s: %s" % (STOP_WORKFLOW, code))
    return {"anchor": anchor, "resv": resv, "merges": merges, "workflow": workflow,
            "count": period_count(resv, merges, now),
            "starts": start_conditions(merges, resv, now, workflow) + hands}


def record_starts(app, repo, app_bot, starts, anchor, target_url):
    """Set one class-k/stop record at the anchor for each start not yet recorded."""
    have = {s.get("description") for s in by_app(anchor, STOP_CONTEXT, app_bot)}
    new = [(k, why) for k, why in starts if k not in have]
    for key, _ in new:
        app.post("/repos/%s/statuses/%s" % (repo, ANCHOR), {
            "state": "failure", "context": STOP_CONTEXT, "description": key[:140],
            "target_url": target_url})
    return new


def report_stop(app, repo, app_bot, new, run_url):
    """A comment on issue 51 for the starts just recorded, with what turns class K on again."""
    if not new:
        return
    records = by_app(anchor_statuses(app, repo), STOP_CONTEXT, app_bot)
    value = clear_value(records)
    app.post("/repos/%s/issues/%d/comments" % (repo, RECORD_ISSUE), {"body": (
        "**Class K stopped.** New stop record(s), set by the App as commit statuses `%s` at `%s`:\n\n"
        "%s\n\nStop records by the App at that commit now: %d; the id of the newest: **%s**. "
        "Class K merges nothing until the owner, after reading why, sets the variable "
        "`CLASS_K_STOPS_CLEARED` of the environment `class-k-gate` to %s. A record set after "
        "this one has another id and stops class K again. Run: %s"
        % (STOP_CONTEXT, ANCHOR, fence("%s: %s" % kw for kw in new), len(records), value, value,
           run_url))})


def comment(app, repo, number, text):
    app.post("/repos/%s/issues/%d/comments" % (repo, number), {"body": text})


def _common(env):
    repo, app_bot = env.get("REPO") or "", env.get("APP_BOT") or ""
    default = env.get("DEFAULT_BRANCH") or ""
    if not REPO_RE.fullmatch(repo):
        raise Fault("REPO %r is not owner/name" % repo)
    if not APP_BOT_RE.fullmatch(app_bot):
        raise Fault("APP_BOT %r is not an App's bot login" % app_bot)
    if not re.fullmatch(r"[A-Za-z0-9_./-]+", default):
        raise Fault("DEFAULT_BRANCH %r" % default)
    return repo, app_bot, default


def cmd_merge(env, opener=None, now=None):
    """Act on the App's gate/verdict at SHA: merge class K, or say why not (see the docstring)."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    repo, app_bot, default = _common(env)
    sha, sender, run_url = env.get("SHA") or "", env.get("SENDER"), env.get("RUN_URL") or ""
    if not SHA_RE.fullmatch(sha):
        raise Fault("SHA %r is not a full sha" % sha)
    if sender != app_bot:
        print("nothing done: the status was set by %r, not by %s" % (sender, app_bot))
        return 0
    app = GitHub(env.get("APP_TOKEN"), opener)
    actions = GitHub(env.get("GH_TOKEN"), opener)
    statuses = app.all("/repos/%s/commits/%s/statuses?per_page=100" % (repo, sha))
    verdict = latest_by_app(statuses, VERDICT, app_bot)
    if verdict is None:
        print("nothing done: no %s by %s at %s" % (VERDICT, app_bot, sha))
        return 0
    number = verdict_number(verdict.get("description"))
    if number is None:
        raise Fault("the App's %s at %s has description %r" % (VERDICT, sha, verdict.get("description")))
    reasons = []
    if verdict.get("state") != "success":
        reasons.append("the App's latest %s is %s" % (VERDICT, verdict.get("state")))
    reading = latest_by_app(statuses, READING, app_bot)
    if _d(reading).get("state") != "success":
        reasons.append("the App's latest %s is %s" % (READING, _d(reading).get("state", "absent")))
    reasons += pr_reasons(app.get("/repos/%s/pulls/%d" % (repo, number)), repo, default, sha)
    runs = _d(actions.get("/repos/%s/commits/%s/check-runs?check_name=%s&app_id=%d&filter=all"
                          "&per_page=100" % (repo, sha, CHECK_NAME, CHECK_APP_ID))).get("check_runs")
    reasons += check_reasons(runs)
    sw = sweep(app, actions, repo, default, app_bot, now, opener)
    files = files_of_commit(repo, default, sha, app.token, opener=app.opener)
    reasons += select_reasons(files, sw["count"])
    reasons += stop_reasons(sw["anchor"], app_bot, env.get("CLASS_K_STOPS_CLEARED"))
    # A start not yet recorded refuses this merge, and is recorded below. A start already
    # recorded stops class K through its record (stop_reasons), so the owner's clear holds.
    recorded = {s.get("description") for s in by_app(sw["anchor"], STOP_CONTEXT, app_bot)}
    reasons += ["a start of the stop holds, not yet recorded: %s" % why
                for key, why in sw["starts"] if key not in recorded]
    # Held whatever the records: the stop's own workflow not active. (The number of the
    # allowance is held by the count in select_reasons above.)
    if sw["workflow"]["state"] != "active":
        reasons.append("%s is %s, not active: a stop by hand may not start"
                       % (STOP_WORKFLOW, sw["workflow"]["state"]))
    report_stop(app, repo, app_bot,
                record_starts(app, repo, app_bot, sw["starts"], sw["anchor"], run_url), run_url)
    if not switch_is_on(env.get("CLASS_K_MERGE")):
        if reasons:
            comment(app, repo, number, "**Class K, at `%s`: would not merge.** The switch "
                    "`CLASS_K_MERGE` is not `on`, so nothing was merged. Why not:\n\n%s\n\nRun: %s"
                    % (sha, fence(reasons), run_url))
        else:
            comment(app, repo, number, "**Class K, at `%s`: would merge.** The switch "
                    "`CLASS_K_MERGE` is not `on`, so nothing was merged. Run: %s" % (sha, run_url))
        print("switch not on: %s" % ("would not merge" if reasons else "would merge"))
        return 0
    if not reasons:
        # The last reads before the merge call: the stop's records and the head, again.
        reasons += stop_reasons(anchor_statuses(app, repo), app_bot, env.get("CLASS_K_STOPS_CLEARED"))
        head = _d(_d(app.get("/repos/%s/pulls/%d" % (repo, number))).get("head")).get("sha")
        if head != sha:
            reasons.append("the head moved to %s" % head)
    if reasons:
        comment(app, repo, number, "**Class K, at `%s`: not merged.** Why not:\n\n%s\n\nRun: %s"
                % (sha, fence(reasons), run_url))
        print("not merged:\n  " + "\n  ".join(reasons))
        return 0
    app.post("/repos/%s/statuses/%s" % (repo, ANCHOR), {
        "state": "pending", "context": MERGE_CONTEXT, "description": reservation_desc(number, sha),
        "target_url": run_url})
    code, data, _ = app.call("PUT", "/repos/%s/pulls/%d/merge" % (repo, number), {
        "sha": sha, "merge_method": "merge",
        "commit_title": "Class K: merge #%d at %s" % (number, sha)})
    merged = _d(data).get("sha")
    if code != 200 or _d(data).get("merged") is not True or not SHA_RE.fullmatch(merged or ""):
        comment(app, repo, number, "**Class K, at `%s`: not merged.** GitHub answered the merge "
                "call with %s:\n\n%s\n\nRun: %s" % (sha, code, fence([_d(data).get("message")]), run_url))
        print("not merged: GitHub answered %s %s" % (code, _d(data).get("message")))
        return 0
    comment(app, repo, RECORD_ISSUE, "**Class K merged #%d** at `%s`, as `%s`, by the App "
            "(merges of class K in the last 7 days, this one included: %d). Run: %s"
            % (number, sha, merged, sw["count"] + 1, run_url))
    comment(app, repo, number, "**Class K, at `%s`: merged** as `%s`. Recorded on #%d. Run: %s"
            % (sha, merged, RECORD_ISSUE, run_url))
    print("merged #%d at %s as %s" % (number, sha, merged))
    # After the merge: T5 and T2 on this merge, and the number, at once (the stop's own
    # workflow, on the push to main, and every later run read them again).
    this = merge_facts(app, repo, {"number": number, "merge_commit_sha": merged,
                                   "merged_at": now.strftime("%Y-%m-%dT%H:%M:%SZ")}, opener)
    resv = sw["resv"] + [{"number": number, "sha": sha, "at": now, "id": 0}]
    starts = start_conditions(sw["merges"] + [this], resv, now, sw["workflow"])
    anchor = anchor_statuses(app, repo)
    report_stop(app, repo, app_bot, record_starts(app, repo, app_bot, starts, anchor, run_url), run_url)
    return 0


def cmd_stop(env, opener=None, now=None):
    """Record the starts of the stop that hold, and a stop by hand (see the docstring)."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    repo, app_bot, default = _common(env)
    event, run_url = env.get("EVENT"), env.get("RUN_URL") or ""
    hand = None
    if event == "issue_comment":
        if not parse_stop_comment(env.get("COMMENT_BODY")):
            print("nothing done: the first line is not exactly %r" % STOP_LINE)
            return 0
        if not re.fullmatch(r"[0-9]+", env.get("COMMENT_ID") or ""):
            raise Fault("COMMENT_ID %r" % env.get("COMMENT_ID"))
        hand = ("hand comment %s" % env["COMMENT_ID"], "a stop by hand: comment %s by %s"
                % (env.get("COMMENT_URL"), env.get("ACTOR")))
    elif event == "workflow_dispatch":
        if not re.fullmatch(r"[0-9]+", env.get("RUN_ID") or ""):
            raise Fault("RUN_ID %r" % env.get("RUN_ID"))
        hand = ("hand run %s" % env["RUN_ID"], "a stop by hand: run %s, started by %s"
                % (run_url, env.get("ACTOR")))
    elif event not in ("push", "schedule"):
        raise Fault("EVENT %r" % event)
    app = GitHub(env.get("APP_TOKEN"), opener)
    actions = GitHub(env.get("GH_TOKEN"), opener)
    new = []
    if hand:
        # Recorded first, before any other read. The anchor is read only so that a re-run
        # does not record the same key twice; if it cannot be read, the stop is set anyway.
        try:
            anchor = anchor_statuses(app, repo)
        except Fault:
            anchor = []
        new += record_starts(app, repo, app_bot, [hand], anchor, env.get("COMMENT_URL") or run_url)
    fault = None
    try:
        sw = sweep(app, actions, repo, default, app_bot, now, opener)
        new += record_starts(app, repo, app_bot, sw["starts"], sw["anchor"], run_url)
    except Fault as e:
        fault = e
    report_stop(app, repo, app_bot, new, run_url)
    issue = env.get("ISSUE_NUMBER") or ""
    if hand and event == "issue_comment" and re.fullmatch(r"[0-9]+", issue) and int(issue) != RECORD_ISSUE:
        comment(app, repo, int(issue), "**Class K: stop recorded** (`%s`); see #%d. Run: %s"
                % (hand[0], RECORD_ISSUE, run_url))
    for key, why in new:
        print("stop recorded: %s: %s" % (key, why))
    if fault:
        raise fault
    if not new:
        print("no new start of the stop")
    return 0


def main(argv, env=os.environ):
    if len(argv) >= 1 and argv[0] == "comment":
        got = parse_comment(env.get("COMMENT_BODY"))
        if not got:
            print("not a gate form: the first line is neither 'READY <sha>' nor 'VERDICT ready <sha>'")
            return 1
        print("%s %s" % got)
        return 0
    if len(argv) >= 1 and argv[0] in ("select", "select-json"):
        args = dict(zip(argv[1::2], argv[2::2]))
        try:
            m = args.get("--merged-in-period")
            merged = int(m) if m is not None else None
            if argv[0] == "select":
                files = files_of_commit(args.get("--repo"), args.get("--base"), args.get("--sha"),
                                        env.get("GH_TOKEN") or env.get("GITHUB_TOKEN"))
            else:
                with open(args["--files"], encoding="utf-8") as fh:
                    files = json.load(fh)
        except (Fault, KeyError, ValueError, OSError) as e:
            print("FAULT: %s" % (e,))
            return 2
        reasons = select_reasons(files, merged)
        for r in reasons:
            print("NOT CLASS K: " + r)
        if reasons:
            return 1
        print("CLASS K: %d file(s), %d line(s) added" % (len(files), sum(f["additions"] for f in files)))
        return 0
    if len(argv) >= 1 and argv[0] in ("merge", "stop"):
        try:
            return (cmd_merge if argv[0] == "merge" else cmd_stop)(env)
        except Fault as e:
            print("FAULT: %s" % (e,))
            return 2
    print(__doc__.split("\n\n")[0])
    print("usage: classk.py comment                      (reads COMMENT_BODY)")
    print("       classk.py select --repo O/R --base REF --sha SHA --merged-in-period N  (reads GH_TOKEN)")
    print("       classk.py select-json --files FILE.json --merged-in-period N")
    print("       classk.py merge    (reads REPO DEFAULT_BRANCH SHA SENDER APP_BOT APP_TOKEN GH_TOKEN")
    print("                           CLASS_K_MERGE CLASS_K_STOPS_CLEARED RUN_URL)")
    print("       classk.py stop     (reads REPO DEFAULT_BRANCH EVENT APP_BOT APP_TOKEN GH_TOKEN RUN_URL,")
    print("                           and COMMENT_BODY COMMENT_ID COMMENT_URL ISSUE_NUMBER RUN_ID ACTOR)")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
