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
"""
import io
import json
import os
import sys
import tempfile
import unittest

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


if __name__ == "__main__":
    unittest.main()
