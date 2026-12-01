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
       caller (--merged-in-period). Counting them is not done here: that belongs to the
       workflow that merges, which is not written (pull request 2).
   The file list is of the commit judged, S, not of the pull request's head at the call
   (reading 1 of the research, note (a)): `select` reads GitHub's comparison of the base
   with S, named by its full sha, which does not move when the head branch moves. The
   pull request's own file list (GET /pulls/{n}/files) is never read here.

Exit codes of the command line: 0 yes (a form, or class K); 1 no, with the reasons printed;
2 a fault of the call or of GitHub's answer (nothing is decided). Any failure to read or
parse GitHub's answer is such a fault, among them an answer cut off in its body and no
answer within TIMEOUT seconds: it ends with exit 2 and a message, not a traceback.

Tests: tools/test_classk.py (T0), run by .github/workflows/class-k-t0.yml.
"""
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
    print(__doc__.split("\n\n")[0])
    print("usage: classk.py comment                      (reads COMMENT_BODY)")
    print("       classk.py select --repo O/R --base REF --sha SHA --merged-in-period N  (reads GH_TOKEN)")
    print("       classk.py select-json --files FILE.json --merged-in-period N")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
