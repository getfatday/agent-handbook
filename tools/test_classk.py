#!/usr/bin/env python3
"""T0 (issue 51; research/findings/class-k-mechanism.md at 7bcc018, Section 5): tests of
tools/classk.py with no network and no secret. Run: python3 tools/test_classk.py -v

The cases of R3 Section 7 step 6 (research/findings/narrow-merge-class.md at 068a404), each
as a file list in the form of GitHub's comparison, expected not class K:
  a file added under research/ beside a change to HANDOFF.md; a rename into research/;
  a modified file under research/drafts/; research/CLAUDE.md added; research/AGENTS.md
  added; over the size bound (files, lines); over the number in a period; a push to the
  head after the reading, so that the sha named does not match.
One list inside class K is expected class K. Further cases test the edges of each bound,
the two comment forms, and that the file list is read for the commit named, not the head.

Pull request 2 adds, against a fake GitHub (class World; no network): the decisions of
`classk.py merge` (only the App's statuses count; the switch; the head; the count; the
stop's records against CLASS_K_STOPS_CLEARED; each start of the stop; the reservation and
the merge call named by sha) and of `classk.py stop` (a stop by hand; the sweep after a
push), and some facts of the class K workflow files, read as text.
"""
import datetime
import io
import json
import os
import sys
import tempfile
import unittest
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import classk  # noqa: E402

S = "a" * 40
T = "b" * 40


def added(name, lines=10):
    return {"filename": name, "status": "added", "additions": lines, "deletions": 0,
            "changes": lines, "patch": "@@ -0,0 +1,%d @@\n+x" % lines}


def is_k(files, merged=0):
    return classk.select_reasons(files, merged) == []


class StepSixCases(unittest.TestCase):
    """R3 Section 7 step 6, one test per case."""

    def test_inside_class_k(self):
        self.assertTrue(is_k([added("research/findings/new-file.md")]))

    def test_handoff_beside_new_file(self):
        handoff = {"filename": "HANDOFF.md", "status": "modified", "additions": 1,
                   "deletions": 1, "changes": 2, "patch": "@@ -1 +1 @@\n-a\n+b"}
        r = classk.select_reasons([added("research/x.md"), handoff], 0)
        self.assertTrue(any("HANDOFF.md: status 'modified'" in x for x in r), r)
        self.assertTrue(any("HANDOFF.md: not under research/" in x for x in r), r)

    def test_rename_into_research(self):
        f = {"filename": "research/moved.md", "status": "renamed",
             "previous_filename": "notes/moved.md", "additions": 0, "deletions": 0,
             "changes": 0}
        r = classk.select_reasons([f], 0)
        self.assertTrue(any("status 'renamed'" in x for x in r), r)
        self.assertTrue(any("previous filename" in x for x in r), r)

    def test_modified_under_research_drafts(self):
        f = {"filename": "research/drafts/old.md", "status": "modified", "additions": 3,
             "deletions": 0, "changes": 3, "patch": "@@ -1 +1,4 @@\n+x"}
        self.assertFalse(is_k([f]))

    def test_research_claude_md(self):
        self.assertFalse(is_k([added("research/CLAUDE.md")]))

    def test_research_agents_md(self):
        self.assertFalse(is_k([added("research/AGENTS.md")]))

    def test_over_file_bound(self):
        files = [added("research/f%d.md" % i, 1) for i in range(4)]
        r = classk.select_reasons(files, 0)
        self.assertIn("4 files, more than 3", r)

    def test_over_line_bound(self):
        r = classk.select_reasons([added("research/a.md", 300), added("research/b.md", 201)], 0)
        self.assertIn("501 lines added, more than 500", r)

    def test_over_number_in_period(self):
        r = classk.select_reasons([added("research/a.md")], 5)
        self.assertEqual(r, ["5 class K merges in the period, not fewer than 5"])

    def test_push_after_reading(self):
        # The reading named S; a push moved the head to T. Nothing is set.
        self.assertEqual(classk.parse_comment("READY " + S), (classk.READING, S))
        self.assertTrue(classk.gate_reasons(S, T))
        self.assertEqual(classk.gate_reasons(S, S), [])


class Edges(unittest.TestCase):

    def test_exactly_three_files_and_500_lines(self):
        files = [added("research/a.md", 200), added("research/b.md", 200),
                 added("research/c/d.md", 100)]
        self.assertTrue(is_k(files))

    def test_four_merges_in_period_passes_and_none_given_fails(self):
        self.assertTrue(is_k([added("research/a.md")], 4))
        self.assertFalse(is_k([added("research/a.md")], None))
        self.assertFalse(is_k([added("research/a.md")], -1))
        self.assertFalse(is_k([added("research/a.md")], True))

    def test_empty_list(self):
        self.assertIn("no file", classk.select_reasons([], 0))

    def test_instruction_names_any_part_any_case(self):
        for name in ("research/a/CLAUDE.md", "research/claude.md", "research/Agents.MD",
                     "research/CLAUDE.local.md", "research/.claude/settings.json",
                     "research/x/.Claude/commands/a.md"):
            self.assertFalse(is_k([added(name)]), name)
        self.assertTrue(is_k([added("research/claude-notes.md")]))

    def test_prefix_is_a_folder(self):
        for name in ("researcher/a.md", "research", "Research/a.md", "x/research/a.md",
                     ".github/workflows/a.yml", "tools/a.py", "library/a.html"):
            self.assertFalse(is_k([added(name)]), name)

    def test_odd_parts(self):
        for name in ("research//a.md", "research/./a.md", "research/../tools/a.py"):
            self.assertFalse(is_k([added(name)]), name)

    def test_removed_copied_changed_and_deletions(self):
        for status in ("removed", "copied", "changed", "unchanged", None):
            f = added("research/a.md")
            f["status"] = status
            self.assertFalse(is_k([f]), status)
        f = added("research/a.md")
        f["deletions"] = 1
        self.assertFalse(is_k([f]))

    def test_no_patch_binary_or_too_large(self):
        f = added("research/a.png", 0)
        del f["patch"]
        self.assertFalse(is_k([f]))

    def test_malformed_entries(self):
        self.assertFalse(is_k("research/a.md"))
        self.assertFalse(is_k([None]))
        self.assertFalse(is_k([{"status": "added", "additions": 1, "deletions": 0, "patch": ""}]))
        f = added("research/a.md")
        f["additions"] = "10"
        self.assertFalse(is_k([f]))


class CommentForms(unittest.TestCase):

    def test_the_two_forms(self):
        self.assertEqual(classk.parse_comment("READY " + S), (classk.READING, S))
        self.assertEqual(classk.parse_comment("VERDICT ready " + S), (classk.VERDICT, S))
        self.assertEqual(classk.parse_comment("READY " + S + "\r\n_header_\nmore"),
                         (classk.READING, S))
        self.assertEqual(classk.parse_comment("VERDICT ready " + S + "\n\nwhy"),
                         (classk.VERDICT, S))

    def test_not_forms(self):
        for body in ("READY " + S + " ", " READY " + S, "READY  " + S, "ready " + S,
                     "READY " + S.upper(), "READY " + S[:39], "READY " + S + "a",
                     "READY " + S[:7], "VERDICT READY " + S, "VERDICT ready  " + S,
                     "Verdict ready " + S, "NOT READY " + S, "READY\t" + S,
                     "_header_\nREADY " + S, "READY " + S + "\r\r", "READY " + S + ".",
                     "", None, 42, "READY main"):
            self.assertIsNone(classk.parse_comment(body), repr(body))

    def test_head_not_a_sha(self):
        self.assertTrue(classk.gate_reasons(S, None))
        self.assertTrue(classk.gate_reasons(S, "main"))


class FileListOfTheCommitJudged(unittest.TestCase):
    """Reading 1's note (a): the list is of S, not of the head at the call."""

    def fake(self, answer, seen):
        def opener(req):
            seen.append(req.full_url)
            return io.BytesIO(json.dumps(answer).encode())
        return opener

    def test_url_names_the_commit(self):
        seen = []
        files = classk.files_of_commit("o/r", "main", S, "t",
                                       opener=self.fake({"status": "ahead", "files": [added("research/a.md")]}, seen))
        self.assertEqual(seen, ["https://api.github.com/repos/o/r/compare/main..." + S])
        self.assertTrue(is_k(files))

    def test_a_name_is_refused_for_the_commit(self):
        for sha in ("claude/class-k-gate", "HEAD", S[:12], S.upper(), None):
            with self.assertRaises(classk.Fault):
                classk.compare_url("o/r", "main", sha)

    def test_bad_repo_or_base(self):
        for repo, base in (("o", "main"), ("o/r/x", "main"), ("o/r", "a..b"), ("o/r", "")):
            with self.assertRaises(classk.Fault):
                classk.compare_url(repo, base, S)

    def test_answers_that_decide_nothing(self):
        for answer in ({"status": "identical", "files": []}, {"status": "behind", "files": []},
                       {"status": "ahead"}, []):
            with self.assertRaises(classk.Fault):
                classk.files_of_commit("o/r", "main", S, "", opener=self.fake(answer, []))


class CommandLine(unittest.TestCase):

    def run_main(self, argv, env):
        out = io.StringIO()
        old, sys.stdout = sys.stdout, out
        try:
            code = classk.main(argv, env)
        finally:
            sys.stdout = old
        return code, out.getvalue()

    def test_comment(self):
        self.assertEqual(self.run_main(["comment"], {"COMMENT_BODY": "VERDICT ready " + S}),
                         (0, "gate/verdict %s\n" % S))
        self.assertEqual(self.run_main(["comment"], {"COMMENT_BODY": "LGTM"})[0], 1)
        self.assertEqual(self.run_main(["comment"], {})[0], 1)

    def test_select_json(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "files.json")
            with open(p, "w") as fh:
                json.dump([added("research/a.md", 12)], fh)
            code, out = self.run_main(["select-json", "--files", p, "--merged-in-period", "0"], {})
            self.assertEqual((code, out), (0, "CLASS K: 1 file(s), 12 line(s) added\n"))
            code, out = self.run_main(["select-json", "--files", p], {})
            self.assertEqual(code, 1)
            code, out = self.run_main(["select-json", "--files", p, "--merged-in-period", "x"], {})
            self.assertEqual(code, 2)

    def test_select_answer_cut_off(self):
        # A local stub on 127.0.0.1 (no network) says Content-Length 5000 and sends 20 bytes.
        # select must end with exit 2 and a message (reading 3's fault 1), not a traceback.
        import http.server
        import threading
        import unittest.mock
        import urllib.request

        class CutOff(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", "5000")
                self.end_headers()
                self.wfile.write(b'{"status": "ahead", ')
                self.wfile.flush()
                self.close_connection = True

            def log_message(self, *a):
                pass

        server = http.server.HTTPServer(("127.0.0.1", 0), CutOff)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        local = "http://127.0.0.1:%d/" % server.server_address[1]
        direct = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        timeouts = []

        def to_stub(req, timeout=None):
            timeouts.append(timeout)
            return direct.open(local, timeout=timeout)

        try:
            with unittest.mock.patch.object(classk.urllib.request, "urlopen", to_stub):
                code, out = self.run_main(["select", "--repo", "o/r", "--base", "main",
                                           "--sha", S, "--merged-in-period", "0"], {})
        finally:
            server.shutdown()
            server.server_close()
        self.assertEqual(code, 2, out)
        self.assertIn("FAULT: ", out)
        self.assertIn("IncompleteRead", out)
        self.assertEqual(timeouts, [classk.TIMEOUT])

    def test_select_needs_a_sha(self):
        code, out = self.run_main(["select", "--repo", "o/r", "--base", "main", "--sha",
                                   "claude/class-k-gate", "--merged-in-period", "0"], {})
        self.assertEqual(code, 2)
        self.assertIn("full sha", out)



# ---------------------------------------------------------------------------------------
# Pull request 2: the merge and the stop.

REPO = "o/r"
BOT = "agent-handbook-gate[bot]"
OWNER = "getfatday"
M = "c" * 40  # a merge commit
P = "d" * 40  # main before a merge
NOW = datetime.datetime(2026, 12, 10, 12, 0, 0, tzinfo=datetime.timezone.utc)
API = classk.API


def ts(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


class Resp(io.BytesIO):
    def __init__(self, code, body, headers):
        super().__init__(json.dumps(body).encode() if body is not None else b"")
        self.status = code
        self.headers = headers


class World:
    """A fake GitHub for one repository: what classk.py reads, and the writes it makes."""

    def __init__(self):
        self.ids = 1000
        self.anchor = []  # newest last here; served newest first
        self.at = {S: [self.status("gate/reading", "success"),
                       self.status("gate/verdict", "success", desc="#7: VERDICT ready, comment 99")]}
        self.prs = {7: self.pr(7, S)}
        self.closed = []
        self.commits = {M: {"parents": [{"sha": P}, {"sha": S}]}}
        self.compare = {("main", S): [added("research/new.md")], (P, M): [added("research/new.md")]}
        self.checks = [{"id": 1, "status": "completed", "conclusion": "success"}]
        self.workflow = (200, {"state": "active", "updated_at": "2026-12-01T00:00:00Z"})
        self.merge_answer = (200, {"sha": M, "merged": True, "message": "Pull Request successfully merged"})
        self.fail = set()
        self.after_first_pr_read = None
        self.issue_comments = []
        self.writes = []
        self.reads = []

    def status(self, context, state, creator=BOT, desc="", at=NOW):
        self.ids += 1
        return {"id": self.ids, "context": context, "state": state, "description": desc,
                "creator": {"login": creator, "type": "Bot" if creator.endswith("[bot]") else "User"},
                "created_at": ts(at)}

    def pr(self, n, head, state="open", merged=False, merged_by=None, merged_at=None, updated=NOW):
        return {"number": n, "state": state, "draft": False, "base": {"ref": "main"},
                "head": {"sha": head, "repo": {"full_name": REPO}}, "merged": merged,
                "merged_by": {"login": merged_by} if merged_by else None,
                "merged_at": ts(merged_at) if merged_at else None,
                "updated_at": ts(updated), "merge_commit_sha": M if merged else None}

    def add_app_merge(self, n, merged_at, files=None, second_parent=S, reserve=True, mc=None):
        mc = mc or ("%x" % n) * 40
        mc = mc[:40]
        self.prs[n] = self.pr(n, second_parent, state="closed", merged=True, merged_by=BOT,
                              merged_at=merged_at, updated=merged_at)
        self.prs[n]["merge_commit_sha"] = mc
        self.closed.append(self.prs[n])
        self.commits[mc] = {"parents": [{"sha": P}, {"sha": second_parent}]}
        self.compare[(P, mc)] = files if files is not None else [added("research/x%d.md" % n)]
        if reserve:
            self.anchor.append(self.status("class-k/merge", "pending",
                                           desc="#%d %s" % (n, second_parent), at=merged_at))

    def stop_records(self, creator=BOT):
        return [s for s in self.anchor if s["context"] == "class-k/stop" and s["creator"]["login"] == creator]

    def __call__(self, req):
        url, method = req.full_url, req.get_method()
        self.assert_api(url)
        path = url[len(API):]
        body = json.loads(req.data) if req.data else None
        (self.writes if method != "GET" else self.reads).append((method, path, body))
        code, out, headers = self.route(method, path, body)
        if code >= 400:
            raise urllib.error.HTTPError(url, code, "fake", headers, io.BytesIO(json.dumps(out).encode()))
        return Resp(code, out, headers)

    def assert_api(self, url):
        if not url.startswith(API + "/"):
            raise AssertionError(url)

    def route(self, method, path, body):
        if path in self.fail:
            return 500, {"message": "fake failure"}, {}
        r = "/repos/" + REPO
        if method == "GET" and path == r + "/commits/%s/statuses?per_page=100" % classk.ANCHOR:
            return 200, list(reversed(self.anchor)), {}
        if method == "GET" and path.startswith(r + "/commits/") and path.endswith("/statuses?per_page=100"):
            sha = path[len(r + "/commits/"):-len("/statuses?per_page=100")]
            return 200, list(reversed(self.at.get(sha, []))), {}
        if method == "GET" and path.startswith(r + "/commits/") and "/check-runs?" in path:
            return 200, {"check_runs": self.checks}, {}
        if method == "GET" and path.startswith(r + "/commits/"):
            sha = path[len(r + "/commits/"):]
            return (200, self.commits[sha], {}) if sha in self.commits else (404, {"message": "Not Found"}, {})
        if method == "GET" and path.startswith(r + "/compare/"):
            base, head = path[len(r + "/compare/"):].split("...")
            files = self.compare.get((base, head))
            return (200, {"status": "ahead", "files": files}, {}) if files is not None else (404, {}, {})
        if method == "GET" and path.startswith(r + "/pulls?state=closed&base=main"):
            return 200, sorted(self.closed, key=lambda p: p["updated_at"], reverse=True), {}
        if method == "GET" and path.startswith(r + "/pulls/"):
            n = int(path[len(r + "/pulls/"):])
            pr = self.prs.get(n)
            if pr is None:
                return 404, {"message": "Not Found"}, {}
            out = json.loads(json.dumps(pr))
            if self.after_first_pr_read:
                self.after_first_pr_read(self)
                self.after_first_pr_read = None
            return 200, out, {}
        if method == "GET" and path.startswith(r + "/issues/comments?since="):
            return 200, self.issue_comments, {}
        if method == "GET" and path == r + "/actions/workflows/class-k-stop.yml":
            return self.workflow[0], self.workflow[1], {}
        if method == "POST" and path == r + "/statuses/" + classk.ANCHOR:
            self.anchor.append(self.status(body["context"], body["state"], desc=body["description"]))
            return 201, {}, {}
        if method == "POST" and path.startswith(r + "/issues/") and path.endswith("/comments"):
            return 201, {}, {}
        if method == "PUT" and path.startswith(r + "/pulls/") and path.endswith("/merge"):
            return self.merge_answer[0], self.merge_answer[1], {}
        return 404, {"message": "no route %s %s" % (method, path)}, {}

    # what was written
    def comments(self, n=None):
        return [(int(p.split("/issues/")[1].split("/")[0]), b["body"]) for m, p, b in self.writes
                if m == "POST" and "/issues/" in p and (n is None or p.endswith("/issues/%d/comments" % n))]

    def merges(self):
        return [(p, b) for m, p, b in self.writes if m == "PUT"]

    def reservations(self):
        return [b for m, p, b in self.writes if m == "POST" and b.get("context") == "class-k/merge"]

    def new_stops(self):
        return [b["description"] for m, p, b in self.writes if m == "POST" and b.get("context") == "class-k/stop"]


def merge_env(**kw):
    env = {"REPO": REPO, "DEFAULT_BRANCH": "main", "SHA": S, "SENDER": BOT, "APP_BOT": BOT,
           "APP_TOKEN": "app", "GH_TOKEN": "gh", "CLASS_K_MERGE": "on",
           "CLASS_K_STOPS_CLEARED": "none", "RUN_URL": "https://github.com/o/r/actions/runs/1"}
    env.update(kw)
    return env


def run_quiet(fn, *a, **kw):
    out = io.StringIO()
    old, sys.stdout = sys.stdout, out
    try:
        return fn(*a, **kw), out.getvalue()
    finally:
        sys.stdout = old


def merge(world, **kw):
    return run_quiet(classk.cmd_merge, merge_env(**kw), opener=world, now=NOW)


class OnlyTheAppCounts(unittest.TestCase):
    """Note 6 of reading 3: a status counts only if the App set it, and only its latest."""

    def test_by_app_and_latest(self):
        w = World()
        a = w.status("gate/verdict", "failure")
        b = w.status("gate/verdict", "success", creator=OWNER)
        c = w.status("gate/verdict", "success", creator="github-actions[bot]")
        self.assertEqual(classk.latest_by_app([b, a, c], "gate/verdict", BOT), a)
        d = w.status("gate/verdict", "success")
        self.assertEqual(classk.latest_by_app([d, a, b], "gate/verdict", BOT), d)
        self.assertIsNone(classk.latest_by_app([b, c, None, {"context": "gate/verdict"}], "gate/verdict", BOT))

    def test_owner_verdict_alone_does_nothing(self):
        w = World()
        w.at[S] = [w.status("gate/reading", "success", creator=OWNER),
                   w.status("gate/verdict", "success", creator=OWNER, desc="#7: VERDICT ready, comment 9")]
        code, out = merge(w)
        self.assertEqual(code, 0)
        self.assertEqual(w.writes, [])
        self.assertIn("no gate/verdict by", out)

    def test_event_not_from_the_app_does_nothing(self):
        w = World()
        code, out = merge(w, SENDER=OWNER)
        self.assertEqual((code, w.writes, w.reads), (0, [], []))

    def test_owner_reading_does_not_stand_for_the_apps(self):
        w = World()
        w.at[S] = [w.status("gate/reading", "success", creator=OWNER),
                   w.status("gate/verdict", "success", desc="#7: VERDICT ready, comment 9")]
        merge(w)
        self.assertEqual(w.merges(), [])
        self.assertIn("gate/reading is absent", w.comments(7)[-1][1])

    def test_foreign_stop_records_count_for_nothing(self):
        w = World()
        w.anchor.append(w.status("class-k/stop", "failure", creator=OWNER, desc="x"))
        w.anchor.append(w.status("class-k/stop", "success", creator="github-actions[bot]", desc="y"))
        merge(w)
        self.assertEqual(len(w.merges()), 1)

    def test_verdict_number(self):
        self.assertEqual(classk.verdict_number("#150: VERDICT ready, comment 7318354936"), 150)
        for d in ("#150: READY, comment 1", "#x: VERDICT ready, comment 1", " #1: VERDICT ready, comment 1",
                  "#1: VERDICT ready, comment 1 ", None, 5):
            self.assertIsNone(classk.verdict_number(d), d)


class MergeDecisions(unittest.TestCase):

    def test_merges_class_k_named_by_sha(self):
        w = World()
        code, out = merge(w)
        self.assertEqual(code, 0, out)
        self.assertEqual(w.merges(), [("/repos/o/r/pulls/7/merge",
                                       {"sha": S, "merge_method": "merge",
                                        "commit_title": "Class K: merge #7 at %s" % S})])
        self.assertEqual(w.reservations(), [{"state": "pending", "context": "class-k/merge",
                                             "description": "#7 " + S,
                                             "target_url": "https://github.com/o/r/actions/runs/1"}])
        # the reservation is set before the merge call
        kinds = [(m, b.get("context") if isinstance(b, dict) else None) for m, p, b in w.writes]
        self.assertLess(kinds.index(("POST", "class-k/merge")), kinds.index(("PUT", None)))
        self.assertTrue(any(n == 51 and "Class K merged #7" in t for n, t in w.comments()))
        self.assertTrue(any(n == 7 and "merged" in t for n, t in w.comments()))
        self.assertEqual(w.new_stops(), [])

    def test_switch_must_be_exactly_on(self):
        for value in ("off", "", "On", "ON", "on ", "true", "1", None):
            w = World()
            env = {} if value is None else {"CLASS_K_MERGE": value}
            if value is None:
                code, _ = run_quiet(classk.cmd_merge, {k: v for k, v in merge_env().items()
                                                       if k != "CLASS_K_MERGE"}, opener=w, now=NOW)
            else:
                code, _ = merge(w, **env)
            self.assertEqual(code, 0)
            self.assertEqual(w.merges(), [], value)
            self.assertEqual(w.reservations(), [], value)
            self.assertEqual(len(w.comments(7)), 1, value)
            self.assertIn("would merge.", w.comments(7)[0][1], value)
        self.assertTrue(classk.switch_is_on("on"))

    def test_would_not_merge_with_reasons_while_off(self):
        w = World()
        w.compare[("main", S)] = [added("research/a.md"),
                                  {"filename": "HANDOFF.md", "status": "modified", "additions": 1,
                                   "deletions": 1, "patch": "x"}]
        merge(w, CLASS_K_MERGE="off")
        self.assertEqual(w.merges(), [])
        text = w.comments(7)[0][1]
        self.assertIn("would not merge.", text)
        self.assertIn("HANDOFF.md: status 'modified'", text)

    def test_not_class_k_is_not_merged(self):
        for files in ([added("research/CLAUDE.md")], [added("tools/x.py")],
                      [added("research/a%d.md" % i) for i in range(4)]):
            w = World()
            w.compare[("main", S)] = files
            merge(w)
            self.assertEqual(w.merges(), [], files)
            self.assertIn("not merged.", w.comments(7)[0][1])

    def test_pr_state(self):
        cases = [("state", "closed"), ("draft", True), ("draft", None)]
        for key, value in cases:
            w = World()
            w.prs[7][key] = value
            merge(w)
            self.assertEqual(w.merges(), [], (key, value))
        w = World()
        w.prs[7]["base"] = {"ref": "scratch/gate-base"}
        merge(w)
        self.assertEqual(w.merges(), [])
        w = World()
        w.prs[7]["head"]["repo"] = {"full_name": "fork/r"}
        merge(w)
        self.assertEqual(w.merges(), [])
        w = World()
        w.prs[7]["head"]["sha"] = T
        merge(w)
        self.assertEqual(w.merges(), [])

    def test_check_must_pass(self):
        for checks in ([], [{"id": 1, "status": "in_progress", "conclusion": None}],
                       [{"id": 2, "status": "completed", "conclusion": "failure"},
                        {"id": 1, "status": "completed", "conclusion": "success"}]):
            w = World()
            w.checks = checks
            merge(w)
            self.assertEqual(w.merges(), [], checks)
        self.assertEqual(classk.check_reasons([{"id": 1, "status": "completed", "conclusion": "failure"},
                                               {"id": 2, "status": "completed", "conclusion": "success"}]), [])

    def test_head_moves_before_the_last_read(self):
        w = World()

        def push(world):
            world.prs[7]["head"]["sha"] = T
        w.after_first_pr_read = push
        merge(w)
        self.assertEqual(w.merges(), [])
        self.assertEqual(w.reservations(), [])
        self.assertIn("the head moved to " + T, w.comments(7)[-1][1])

    def test_merge_refused_by_github(self):
        w = World()
        w.merge_answer = (409, {"message": "Head branch was modified"})
        code, out = merge(w)
        self.assertEqual(code, 0)
        self.assertEqual(len(w.merges()), 1)
        self.assertIn("answered the merge call with 409", w.comments(7)[-1][1])
        self.assertFalse(any(n == 51 for n, _ in w.comments()))

    def test_a_fault_merges_nothing(self):
        for path in ("/repos/o/r/actions/workflows/class-k-stop.yml",
                     "/repos/o/r/commits/%s/statuses?per_page=100" % classk.ANCHOR,
                     "/repos/o/r/pulls/7"):
            w = World()
            w.fail.add(path)
            with self.assertRaises(classk.Fault):
                classk.cmd_merge(merge_env(), opener=w, now=NOW)
            self.assertEqual(w.merges(), [], path)
            self.assertEqual(w.reservations(), [], path)

    def test_main_turns_a_fault_into_exit_2(self):
        code, out = run_quiet(classk.main, ["merge"], merge_env(SHA="main"))
        self.assertEqual(code, 2)
        self.assertIn("FAULT: ", out)
        code, out = run_quiet(classk.main, ["stop"], {"REPO": REPO, "APP_BOT": "someone",
                                                      "DEFAULT_BRANCH": "main", "EVENT": "push"})
        self.assertEqual(code, 2)


class TheCount(unittest.TestCase):
    """Fewer than 5 merges of class K in the last 7 days, counted from GitHub."""

    def test_four_in_the_period_merges_and_starts_the_stop_at_five(self):
        w = World()
        for i in range(4):
            w.add_app_merge(20 + i, NOW - datetime.timedelta(days=i + 1))
        merge(w)
        self.assertEqual(len(w.merges()), 1)
        self.assertIn("number #7", w.new_stops())  # the fifth merge reaches the number

    def test_five_in_the_period_refuses(self):
        w = World()
        for i in range(5):
            w.add_app_merge(20 + i, NOW - datetime.timedelta(days=i + 1))
        merge(w)
        self.assertEqual(w.merges(), [])
        self.assertIn("5 class K merges in the period", w.comments(7)[-1][1])
        self.assertEqual(w.new_stops(), ["number #20"])

    def test_a_merge_older_than_7_days_is_not_counted(self):
        w = World()
        for i in range(4):
            w.add_app_merge(20 + i, NOW - datetime.timedelta(days=1))
        w.add_app_merge(30, NOW - datetime.timedelta(days=7, seconds=1))
        merge(w)
        self.assertEqual(len(w.merges()), 1)

    def test_a_reservation_whose_merge_failed_counts(self):
        w = World()
        for i in range(5):
            w.prs[40 + i] = w.pr(40 + i, S, state="closed")  # the merge call failed: not merged
            w.anchor.append(w.status("class-k/merge", "pending", desc="#%d %s" % (40 + i, S),
                                     at=NOW - datetime.timedelta(hours=i)))
        merge(w)
        self.assertEqual(w.merges(), [])

    def test_period_count_is_the_larger(self):
        resv = [{"number": 1, "sha": S, "at": NOW, "id": 1}]
        merges = [{"merged_at": NOW}, {"merged_at": NOW - datetime.timedelta(days=2)}]
        self.assertEqual(classk.period_count(resv, merges, NOW), 2)
        self.assertEqual(classk.period_count(resv * 3, merges, NOW), 3)

    def test_a_merge_by_another_party_is_not_counted(self):
        w = World()
        for i in range(5):
            w.add_app_merge(20 + i, NOW - datetime.timedelta(days=1), reserve=False)
            w.prs[20 + i]["merged_by"] = {"login": OWNER}
        merge(w)
        self.assertEqual(len(w.merges()), 1)


class TheStopState(unittest.TestCase):
    """Stopped unless CLASS_K_STOPS_CLEARED is none with no record, or the newest record's id."""

    def test_records_against_cleared(self):
        w = World()
        old = w.status("class-k/stop", "failure", desc="hand comment 1")
        new = w.status("class-k/stop", "failure", desc="hand comment 2")
        one, two = [old], [old, new]
        self.assertEqual(classk.stop_reasons([], BOT, "none"), [])
        self.assertEqual(classk.stop_reasons(one, BOT, str(old["id"])), [])
        self.assertEqual(classk.stop_reasons(two, BOT, str(new["id"])), [])
        self.assertTrue(classk.stop_reasons(one, BOT, "none"))
        self.assertTrue(classk.stop_reasons(two, BOT, str(old["id"])))  # not the newest
        self.assertTrue(classk.stop_reasons(one, BOT, str(old["id"] + 1)))  # names no record
        self.assertTrue(classk.stop_reasons([], BOT, str(old["id"])))  # no record: must be none
        # Absent or empty stops, records or not: the environment must hold the variable.
        for rec in ([], one):
            for absent in (None, ""):
                self.assertIn("absent or empty", classk.stop_reasons(rec, BOT, absent)[0])
        for bad in ("None", "NONE", "one", "-1", "0", "01", "1.0", " %d" % old["id"], "%d " % old["id"],
                    "1" * 21):
            self.assertTrue(classk.stop_reasons(one, BOT, bad), bad)
        # A record by anyone else is no record: it neither stops nor is the newest.
        other = w.status("class-k/stop", "failure", creator=OWNER, desc="hand comment 3")
        self.assertEqual(classk.stop_reasons(one + [other], BOT, str(old["id"])), [])

    def test_stopped_is_not_merged_and_cleared_is(self):
        w = World()
        w.anchor.append(w.status("class-k/stop", "failure", desc="hand comment 1"))
        merge(w)
        self.assertEqual(w.merges(), [])
        self.assertIn("class K is stopped: 1 stop record(s)", w.comments(7)[-1][1])
        w = World()
        w.anchor.append(w.status("class-k/stop", "failure", desc="hand comment 1"))
        merge(w, CLASS_K_STOPS_CLEARED=str(w.anchor[-1]["id"]))
        self.assertEqual(len(w.merges()), 1)

    def test_absent_or_empty_merges_nothing(self):
        for value in (None, ""):
            w = World()
            env = merge_env()
            if value is None:
                del env["CLASS_K_STOPS_CLEARED"]
            else:
                env["CLASS_K_STOPS_CLEARED"] = value
            run_quiet(classk.cmd_merge, env, opener=w, now=NOW)
            self.assertEqual(w.merges(), [])
            self.assertIn("absent or empty", w.comments(7)[-1][1])

    def test_a_stop_just_before_the_merge_call(self):
        w = World()

        def stop(world):
            world.anchor.append(world.status("class-k/stop", "failure", desc="hand comment 2"))
        w.after_first_pr_read = stop
        merge(w)
        self.assertEqual(w.merges(), [])

    def test_a_full_anchor_refuses(self):
        w = World()
        for i in range(classk.ANCHOR_ROOM):
            w.anchor.append(w.status("class-k/stop", "success", creator="github-actions[bot]"))
        merge(w)
        self.assertEqual(w.merges(), [])
        self.assertIn("a record may not be settable", w.comments(7)[-1][1])


class TheStarts(unittest.TestCase):
    """Note 3 of reading 3: the starts of the stop; note 1: when the stop's workflow cannot run."""

    def test_t5_an_app_merge_outside_class_k(self):
        w = World()
        w.add_app_merge(20, NOW - datetime.timedelta(days=1),
                        files=[added("research/a.md"), {"filename": "tools/classk.py",
                               "status": "modified", "additions": 1, "deletions": 1, "patch": "x"}])
        merge(w)
        self.assertEqual(w.merges(), [])
        self.assertEqual(w.new_stops(), ["T5 #20"])
        self.assertTrue(any(n == 51 and "Class K stopped" in t for n, t in w.comments()))

    def test_t5_after_this_merge(self):
        w = World()
        w.compare[(P, M)] = [added("research/new.md"), added("research/CLAUDE.md")]
        merge(w)
        self.assertEqual(len(w.merges()), 1)
        self.assertEqual(w.new_stops(), ["T5 #7"])

    def test_t2_and_unreserved(self):
        w = World()
        w.add_app_merge(20, NOW - datetime.timedelta(days=1), reserve=False)
        w.add_app_merge(21, NOW - datetime.timedelta(days=1))
        w.commits[w.prs[21]["merge_commit_sha"]]["parents"][1] = {"sha": T}
        merge(w)
        self.assertEqual(w.merges(), [])
        self.assertEqual(sorted(w.new_stops()), ["T2 #21", "unreserved #20"])

    def test_the_stop_workflow_not_active(self):
        for answer, key in (((200, {"state": "disabled_manually", "updated_at": "2026-12-09T00:00:00Z"}),
                             "stop workflow disabled_manually 2026-12-09T00:00:00Z"),
                            ((404, {"message": "Not Found"}), "stop workflow absent")):
            w = World()
            w.workflow = answer
            merge(w, CLASS_K_MERGE="off")
            self.assertEqual(w.new_stops(), [key])
            self.assertIn("would not merge.", w.comments(7)[-1][1])

    def test_a_hand_stop_whose_run_never_ran(self):
        # The comment's own run of class-k-stop.yml was cancelled, or the workflow was
        # disabled when it was posted: the sweep of the merge reads it and records it.
        w = World()
        w.issue_comments = [{"id": 555, "body": "STOP class K\nwhy", "html_url": "u", "user": {"login": "x"}},
                            {"id": 556, "body": "not a stop\nSTOP class K", "html_url": "u", "user": {"login": "x"}}]
        merge(w)
        self.assertEqual(w.merges(), [])
        self.assertEqual(w.new_stops(), ["hand comment 555"])
        self.assertTrue(any(p.startswith("/repos/o/r/issues/comments?since=2026-11-10T12:00:00Z&")
                            for m, p, b in w.reads))

    def test_a_start_is_recorded_once(self):
        w = World()
        w.add_app_merge(20, NOW - datetime.timedelta(days=1), files=[added("tools/x.py")])
        merge(w)
        merge(w)
        self.assertEqual([s["description"] for s in w.stop_records()], ["T5 #20"])

    def test_reservations_older_than_7_days_still_checked_for_t5(self):
        w = World()
        w.add_app_merge(20, NOW - datetime.timedelta(days=20), files=[added("library/x.html")])
        merge(w)
        self.assertEqual(w.new_stops(), ["T5 #20"])

    def test_a_malformed_reservation_is_a_fault(self):
        w = World()
        w.anchor.append(w.status("class-k/merge", "pending", desc="#7"))
        with self.assertRaises(classk.Fault):
            classk.cmd_merge(merge_env(), opener=w, now=NOW)
        self.assertEqual(w.merges(), [])

    def test_start_conditions_keys(self):
        wf = {"state": "active", "updated_at": ""}
        self.assertEqual(classk.start_conditions([], [], NOW, wf), [])
        long_state = {"state": "x" * 200, "updated_at": ""}
        (key, _), = classk.start_conditions([], [], NOW, long_state)
        self.assertLessEqual(len(key), 140)


class TheClear(unittest.TestCase):
    """The owner's clear turns class K on again after every start once recorded (reading 1
    of pull request 152, fault 1), and a new start always stops class K whatever the
    variable holds (fault 4)."""

    def stop_run(self, w, **kw):
        env = StopCommand.env(None, **kw)
        return run_quiet(classk.cmd_stop, env, opener=w, now=NOW)

    def newest(self, w):
        return str(w.stop_records()[-1]["id"])

    def test_after_a_stop_by_comment(self):
        w = World()
        w.issue_comments = [{"id": 123, "body": "STOP class K", "html_url": "u", "user": {"login": "a"}}]
        self.stop_run(w, EVENT="issue_comment", COMMENT_BODY="STOP class K", COMMENT_ID="123")
        self.assertEqual([r["description"] for r in w.stop_records()], ["hand comment 123"])
        merge(w, CLASS_K_MERGE="off")
        self.assertIn("would not merge.", w.comments(7)[-1][1])
        self.assertIn("is none; the newest is %s (hand comment 123)" % self.newest(w), w.comments(7)[-1][1])
        merge(w, CLASS_K_MERGE="off", CLASS_K_STOPS_CLEARED=self.newest(w))
        self.assertIn("would merge.", w.comments(7)[-1][1])
        merge(w, CLASS_K_STOPS_CLEARED=self.newest(w))
        self.assertEqual(len(w.merges()), 1)
        w2 = World()
        w2.issue_comments = w.issue_comments
        w2.anchor = [r for r in w.anchor if r["context"] == "class-k/stop"]
        run_quiet(classk.cmd_merge, merge_env(CLASS_K_STOPS_CLEARED=self.newest(w2)), opener=w2,
                  now=NOW + datetime.timedelta(days=29))
        self.assertEqual(len(w2.merges()), 1)
        self.assertEqual(w2.new_stops(), [])

    def test_after_t5(self):
        w = World()
        w.add_app_merge(20, NOW - datetime.timedelta(days=1), files=[added("tools/x.py")])
        merge(w)
        self.assertEqual((w.merges(), w.new_stops()), ([], ["T5 #20"]))
        merge(w, CLASS_K_STOPS_CLEARED=self.newest(w))
        self.assertEqual(len(w.merges()), 1)
        self.assertEqual(w.new_stops(), ["T5 #20"])  # not recorded again
        w2 = World()
        w2.add_app_merge(20, NOW - datetime.timedelta(days=1), files=[added("tools/x.py")])
        w2.anchor.append(w2.status("class-k/stop", "failure", desc="T5 #20"))
        run_quiet(classk.cmd_merge, merge_env(CLASS_K_STOPS_CLEARED=self.newest(w2)), opener=w2,
                  now=NOW + datetime.timedelta(days=20))
        self.assertEqual(len(w2.merges()), 1)

    def test_after_t2_and_unreserved(self):
        w = World()
        w.add_app_merge(20, NOW - datetime.timedelta(days=1), reserve=False)
        w.add_app_merge(21, NOW - datetime.timedelta(days=1))
        w.commits[w.prs[21]["merge_commit_sha"]]["parents"][1] = {"sha": T}
        merge(w)
        self.assertEqual(w.merges(), [])
        merge(w, CLASS_K_STOPS_CLEARED=self.newest(w))
        self.assertEqual(len(w.merges()), 1)

    def test_a_start_not_yet_recorded_refuses_even_when_cleared(self):
        w = World()
        w.anchor.append(w.status("class-k/stop", "failure", desc="hand comment 1"))
        cleared = self.newest(w)
        w.add_app_merge(20, NOW - datetime.timedelta(days=1), files=[added("tools/x.py")])
        merge(w, CLASS_K_STOPS_CLEARED=cleared)
        self.assertEqual(w.merges(), [])
        self.assertIn("not yet recorded", w.comments(7)[-1][1])
        self.assertEqual(w.new_stops(), ["T5 #20"])
        merge(w, CLASS_K_STOPS_CLEARED=cleared)  # the old clear no longer holds
        self.assertEqual(w.merges(), [])

    def test_the_stop_workflow_not_active_holds_whatever_the_clear(self):
        w = World()
        w.workflow = (200, {"state": "disabled_manually", "updated_at": "2026-12-09T00:00:00Z"})
        merge(w)
        self.assertEqual(w.new_stops(), ["stop workflow disabled_manually 2026-12-09T00:00:00Z"])
        merge(w, CLASS_K_STOPS_CLEARED=self.newest(w))
        self.assertEqual(w.merges(), [])
        self.assertIn("is disabled_manually, not active", w.comments(7)[-1][1])
        w.workflow = (200, {"state": "active", "updated_at": "2026-12-10T00:00:00Z"})
        merge(w, CLASS_K_STOPS_CLEARED=self.newest(w))
        self.assertEqual(len(w.merges()), 1)

    def test_the_number_holds_whatever_the_clear(self):
        w = World()
        for i in range(5):
            w.add_app_merge(20 + i, NOW - datetime.timedelta(days=1, hours=i))
        merge(w)
        self.assertEqual(w.new_stops(), ["number #20"])
        merge(w, CLASS_K_STOPS_CLEARED=self.newest(w))
        self.assertEqual(w.merges(), [])
        self.assertIn("5 class K merges in the period", w.comments(7)[-1][1])

    def test_a_new_start_always_stops(self):
        # Fault 4: the variable above the records (here, an id that names no record) and
        # then a manual run of the stop: still stopped. And after a clear, any new record.
        w = World()
        w.anchor.append(w.status("class-k/stop", "failure", desc="hand comment 1"))
        above = str(int(self.newest(w)) + 1000)
        for value in ("none", self.newest(w), above):
            w2 = World()
            w2.anchor = list(w.anchor)
            w2.ids = w.ids
            self.stop_run(w2, EVENT="workflow_dispatch", RUN_ID="77")
            self.assertEqual(w2.new_stops(), ["hand run 77"])
            merge(w2, CLASS_K_STOPS_CLEARED=value)
            self.assertEqual(w2.merges(), [], value)
            self.assertIn("class K is stopped", w2.comments(7)[-1][1], value)


class StopCommand(unittest.TestCase):

    def env(self, **kw):
        env = {"REPO": REPO, "DEFAULT_BRANCH": "main", "APP_BOT": BOT, "APP_TOKEN": "app",
               "GH_TOKEN": "gh", "EVENT": "push", "RUN_ID": "5",
               "RUN_URL": "https://github.com/o/r/actions/runs/5"}
        env.update(kw)
        return env

    def stop(self, world, **kw):
        return run_quiet(classk.cmd_stop, self.env(**kw), opener=world, now=NOW)

    def test_the_hand_stop_is_not_recorded_twice(self):
        w = World()
        w.issue_comments = [{"id": 123, "body": "STOP class K", "html_url": "u", "user": {"login": "a"}}]
        self.stop(w, EVENT="issue_comment", COMMENT_BODY="STOP class K", COMMENT_ID="123")
        self.assertEqual(w.new_stops(), ["hand comment 123"])

    def test_stop_by_hand_by_anyone(self):
        w = World()
        code, out = self.stop(w, EVENT="issue_comment", COMMENT_BODY="STOP class K\r\nwhy: a wrong file",
                              COMMENT_ID="123", COMMENT_URL="https://github.com/o/r/issues/9#c", ISSUE_NUMBER="9",
                              ACTOR="a-reader")
        self.assertEqual(code, 0)
        self.assertEqual(w.new_stops(), ["hand comment 123"])
        newest = w.stop_records()[-1]["id"]
        self.assertTrue(any(n == 51 and "CLASS_K_STOPS_CLEARED" in t and "**%d**" % newest in t
                            for n, t in w.comments()))
        self.assertTrue(any(n == 9 for n, _ in w.comments()))
        # and a merge after it is refused until the owner clears
        merge(w)
        self.assertEqual(w.merges(), [])

    def test_not_a_stop_comment(self):
        for body in ("stop class K", "STOP class K.", " STOP class K", "STOP CLASS K", "x\nSTOP class K",
                     "STOP class K\r\r", "", None):
            self.assertFalse(classk.parse_stop_comment(body), body)
            w = World()
            code, _ = self.stop(w, EVENT="issue_comment", COMMENT_BODY=body or "", COMMENT_ID="1")
            self.assertEqual((code, w.writes), (0, []))
        self.assertTrue(classk.parse_stop_comment("STOP class K"))
        self.assertTrue(classk.parse_stop_comment("STOP class K\nmore"))

    def test_manual_run_is_a_stop(self):
        w = World()
        self.stop(w, EVENT="workflow_dispatch", RUN_ID="77", ACTOR="someone")
        self.assertEqual(w.new_stops(), ["hand run 77"])

    def test_push_with_nothing_wrong_records_nothing(self):
        w = World()
        w.add_app_merge(20, NOW - datetime.timedelta(hours=1))
        code, out = self.stop(w)
        self.assertEqual((code, w.writes), (0, []))

    def test_push_after_an_app_merge_outside_class_k(self):
        w = World()
        w.add_app_merge(20, NOW - datetime.timedelta(hours=1), files=[added(".github/workflows/x.yml")])
        self.stop(w)
        self.assertEqual(w.new_stops(), ["T5 #20"])
        self.stop(w, EVENT="schedule")
        self.assertEqual(w.new_stops(), ["T5 #20"])  # once

    def test_a_hand_stop_is_set_even_when_the_sweep_fails(self):
        w = World()
        w.fail.add("/repos/o/r/actions/workflows/class-k-stop.yml")
        w.fail.add("/repos/o/r/commits/%s/statuses?per_page=100" % classk.ANCHOR)
        with self.assertRaises(classk.Fault):
            classk.cmd_stop(self.env(EVENT="issue_comment", COMMENT_BODY="STOP class K", COMMENT_ID="5"),
                            opener=w, now=NOW)
        self.assertEqual(w.new_stops(), ["hand comment 5"])

    def test_unknown_event(self):
        with self.assertRaises(classk.Fault):
            classk.cmd_stop(self.env(EVENT="pull_request"), opener=World(), now=NOW)


class Client(unittest.TestCase):

    def test_pages_follow_next_and_stay_in_the_api(self):
        pages = {API + "/x?page=1": ([1, 2], {"Link": '<%s/x?page=2>; rel="next"' % API}),
                 API + "/x?page=2": ([3], {})}

        def opener(req):
            body, headers = pages[req.full_url]
            return Resp(200, body, headers)
        gh = classk.GitHub("t", opener)
        self.assertEqual(gh.all("/x?page=1"), [1, 2, 3])
        evil = {API + "/x": ([1], {"Link": '<https://example.com/x>; rel="next"'})}
        gh = classk.GitHub("t", lambda req: Resp(200, *evil[req.full_url]))
        with self.assertRaises(classk.Fault):
            gh.all("/x")

    def test_an_error_answer_is_a_fault_for_get(self):
        w = World()
        w.fail.add("/repos/o/r/pulls/7")
        with self.assertRaises(classk.Fault):
            classk.GitHub("t", w).get("/repos/o/r/pulls/7")

    def test_fence_keeps_text_inert(self):
        text = classk.fence(["research/```@someone.md", "x" * 1000])
        self.assertTrue(text.startswith("```text\n") and text.endswith("\n```"))
        self.assertEqual(text.count("```"), 2)
        self.assertLess(len(text), 900)


class WorkflowFiles(unittest.TestCase):
    """Facts of the workflow files, read as text (no YAML parser in the standard library)."""

    ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".github", "workflows")
    TOKEN_ACTION = "actions/create-github-app-token@64ab729a6294000f5aa4a4bc0b73d1f32bc45510 # v3.3.0"

    def read(self, name):
        with open(os.path.join(self.ROOT, name), encoding="utf-8") as fh:
            return fh.read()

    def test_client_id_not_app_id(self):
        for name in ("class-k-gate.yml", "class-k-merge.yml", "class-k-stop.yml"):
            text = self.read(name)
            self.assertFalse([l for l in text.splitlines() if l.strip().startswith("app-id:")], name)
            # Reading 2 of pull request 152, the fault: job "stop" reads GATE_APP_ID first,
            # which the environment holds, so no other level's copy is read there.
            self.assertIn("client-id: ${{ vars.GATE_APP_ID || vars.GATE_APP_CLIENT_ID }}"
                          if name == "class-k-stop.yml" else
                          "client-id: ${{ vars.GATE_APP_CLIENT_ID || vars.GATE_APP_ID }}", text, name)
            uses = [l.strip() for l in text.splitlines() if "create-github-app-token" in l and "uses:" in l]
            self.assertTrue(uses, name)
            for u in uses:
                self.assertEqual(u, "uses: " + self.TOKEN_ACTION, name)

    def test_merge_and_stop_files(self):
        for name in ("class-k-merge.yml", "class-k-stop.yml"):
            text = self.read(name)
            self.assertIn("\npermissions: {}\n", text, name)
            self.assertNotIn("pull_request_target", text)
            self.assertEqual(text.count("environment: class-k-gate"), 1, name)
            self.assertIn("ref: ${{ github.sha }}", text)
            self.assertIn("sparse-checkout: tools/classk.py", text)
            self.assertNotIn("write", "\n".join(l for l in text.splitlines()
                                                if l.strip().startswith(("contents:", "actions:", "checks:",
                                                                         "statuses:", "issues:",
                                                                         "pull-requests:"))), name)
        merge_text = self.read("class-k-merge.yml")
        self.assertIn("group: class-k-merge\n      cancel-in-progress: false\n      queue: max", merge_text)
        self.assertIn("on:\n  status:\n", merge_text)
        stop_text = self.read("class-k-stop.yml")
        self.assertNotIn("concurrency", stop_text)
        self.assertIn("cron: \"23 * * * *\"", stop_text)
        self.assertIn("startsWith(github.event.comment.body, 'STOP class K')", stop_text)

    def test_no_other_level_copy_of_the_variables(self):
        # Reading 1 of pull request 152, fault 2: where the environment holds no copy, vars
        # in a job that names it reads the repository's or organization's copy. Job "pre"
        # names no environment, so it sees only those, and refuses while one exists. Job
        # "stop" needs no such read (reading 2, the fault): it reads GATE_APP_ID first.
        merge_text = self.read("class-k-merge.yml")
        pre = merge_text.split("\n  merge:\n")[0].split("\n  pre:\n")[1]
        self.assertNotIn("environment:", pre)
        for name in ("CLASS_K_MERGE", "CLASS_K_STOPS_CLEARED", "GATE_APP_CLIENT_ID"):
            self.assertIn("${{ vars.%s }}" % name, pre, name)
        self.assertIn('if [ -n "$OTHER_LEVEL_SWITCH$OTHER_LEVEL_CLEARED$OTHER_LEVEL_CLIENT_ID" ]; then', pre)
        self.assertLess(pre.index("OTHER_LEVEL_CLIENT_ID\" ]; then"), pre.index('echo "go=true"'))
        stop_text = self.read("class-k-stop.yml")
        pre = stop_text.split("\n  stop:\n")[0].split("\n  pre:\n")[1]
        self.assertNotIn("environment:", pre)
        self.assertNotIn("vars.", pre)
        self.assertNotIn("client-id-elsewhere", stop_text)

    def test_the_stop_workflow_name_matches(self):
        self.assertTrue(os.path.exists(os.path.join(self.ROOT, classk.STOP_WORKFLOW)))


if __name__ == "__main__":
    unittest.main()
