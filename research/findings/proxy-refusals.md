# What the worker host's proxy refuses, and where that is written

Research for issue 54. Date of all reading and all calls: 2026-11-28.

Status: reading and read-only calls only. Every call made was a GET, a `git ls-remote`, or a GraphQL query that asks for the viewer's login (sent as POST, changes nothing, and was refused). No call that would change a repository setting, protection, ruleset, secret, collaborator or visibility, or delete anything, was attempted. What the proxy does with such a write is therefore **not known from this work**, except where the host's documentation says so.

The worker host here is an Anthropic-hosted Claude Code cloud session (`CLAUDE_CODE_REMOTE=true`, `CLAUDE_CODE_ENTRYPOINT=remote_cowork`, `CLAUDE_CODE_SESSION_ORIGIN=claude_ai_chat`). The documentation read is written for cloud sessions started at claude.ai/code. Whether every sentence of it applies to a session started from a claude.ai chat, as this one was, is not stated in what was read; Section 5 lists where the two were seen to differ.

## 1. Answer in brief

1. **There are two proxies, not one.** A network proxy with an allow-list of hosts, and a separate GitHub proxy that holds the GitHub credential and filters GitHub requests. Documented (S2, S3) and seen (O1, O2).
2. **The session does not hold the owner's token.** `GH_TOKEN` and `GITHUB_TOKEN` in the session are the 14-character placeholder `proxy-injected`; the GitHub proxy puts the real credential on each request outside the session, whatever `Authorization` header the session sends. Documented (S2, S3, S4) and seen (O3, O4). The credential attached is the owner's GitHub CLI OAuth token with scopes `delete_repo, gist, project, read:org, repo, workflow`, and GitHub reports `admin: true` on the repository for it (O4, O5). So "every session holds the owner's own admin token" (map Notes) is wrong in the letter and right in effect for every request the proxy passes on.
3. **Documented refusals of the GitHub proxy are four:** branch deletions by push; pushes of anything that is not a branch (a tag, for one); every GraphQL request; API and archive requests for a repository not attached to the session (S2).
4. **Documented as not refused:** which branch a push updates. The documentation says the proxy "doesn't limit which branches a push can update" and sends the reader to branch protection and rulesets on GitHub, and adds that a rule the connected access can bypass "doesn't block a session's push" (S2, S3).
5. **Seen but not documented in anything read:** the GitHub proxy also refuses a set of REST paths outright, with its own 403. Refused reads include repository collaborators, webhooks, deploy keys, environments, Pages, invitations, autolinks, Actions secrets, variables, runners, caches and permissions, most paths outside `repos/{owner}/{repo}`, and the `github.com/.../settings` web pages (O6). **Reads of rulesets and of branch protection were not refused**; GitHub itself answered them (O7). Nothing read says whether a write to those two is refused. On the evidence here, nothing is known to stand between a session and a ruleset or protection write except GitHub's own rules, and those do not bind an admin token.
6. **Who configures it.** The host list: the account holder (or, on Team and Enterprise, an Owner for shared environments), on claude.ai, outside the session (S2, O1). The GitHub credential: the account holder, by connecting GitHub (S4, S5). The GitHub proxy's path rules: no setting for them was found in anything read; they appear to be fixed by Anthropic.
7. **Can a session change it?** No documented way for a session to change the host list or the path rules was found, and none was tried. One thing a session can ask for is more repositories: this session is offered a tool, `add_repo`, that attaches a further repository, with or without push credentials (O8). It was not called.
8. **Is the rule set written where an outside party can read it?** Partly. The four documented refusals, the credential handling and the default host list are on public documentation pages (S2 to S5). The path refusals of point 5 were found in no document; the only written form met was the refusal messages themselves, seen one path at a time from inside a session. The file the host places in the session (`~/.ccr/README.md`, S1) describes how the network proxy fails, not which GitHub paths are refused. The setting actually in force for one account (its host list, which GitHub access is connected) is on the account holder's claude.ai settings, not public.

## 2. Sources and how each was read

| Id | Source | How read |
| :- | :- | :- |
| S1 | `/root/.ccr/README.md`, the file the host places in the session (117 lines, dated 2026-11-28 18:40 on disk) | Opened directly, in full |
| S2 | `https://code.claude.com/docs/en/cloud-environments.md`, "Configure cloud environments" | Fetched with the session's web-fetch tool, which returned the page's Markdown (817 lines, saved to disk). Read directly in part: lines 17 to 60, 95 to 272, 346 to 362, 547 to 576, and whole-file word searches. Not read: setup scripts, installed tools, resource and time limits, most of the default domain list |
| S3 | `https://code.claude.com/docs/en/security`, "Security" | Fetched with the same tool; the page's Markdown came back whole. Read in full |
| S4 | `https://code.claude.com/docs/en/claude-code-on-the-web.md`, "Use Claude Code in the cloud" | Same tool, Markdown came back whole. Read in full |
| S5 | `https://code.claude.com/docs/en/web-quickstart.md`, "Get started with Claude Code in the cloud" | Same tool, Markdown came back whole. Read in full |
| S6 | `https://anthropic.com/engineering/claude-code-sandboxing` (Anthropic engineering post) | **Model-written extract only**: the fetch tool returned a list of quotations chosen by a model, not the page. Used for nothing that S2 to S5 do not also say |
| S7 | `cli/cli`, `internal/authflow/flow.go` on branch `trunk`, fetched from `raw.githubusercontent.com` | One line read by search (`oauthClientID`) |
| S8 | `anthropics/claude-code` at commit `0853251`, `CHANGELOG.md` | Word search for "proxy" and "cloud session" only; about 60 matching lines read. It describes fixes, not the rule set; nothing in this file rests on it |
| O1 to O9 | Read-only calls from this session | Made directly; Section 4 |

A caution on S2 to S5: the fetch tool normally passes a page through a model. For these four pages what came back had the form of the page's own Markdown source, complete with headings, tables and links, and S2 was large enough to be saved to disk unshortened. They are treated here as opened directly, but the tool gives no proof that no line was altered. S2 to S5 carry no version or date; they are as served on 2026-11-28.

## 3. What is documented

### 3.1 Refused (documented)

| # | Behaviour | Source | Also seen? |
| :- | :- | :- | :- |
| D1 | Outbound connections to hosts outside the environment's network access level. Levels: None, Trusted (a default list), Full, Custom | S2 "Access levels"; S1 "403 / 407 from the proxy": "Most often the destination host is not allowed for this session" | Yes, O1 |
| D2 | Push that deletes a branch | S2 "GitHub proxy": "the proxy rejects branch deletions and pushes of anything other than a branch, such as a tag"; same sentence in S3 | No. Not tried |
| D3 | Push of anything other than a branch, such as a tag | Same sentence | No. Not tried |
| D4 | Every request to GitHub's GraphQL endpoint, "regardless of the credentials you supply"; with it `gh pr`, `gh issue` and anything that exists only in GraphQL, such as Projects v2 | S2 "GitHub proxy", "GraphQL restrictions" | Yes, O2 |
| D5 | GitHub API requests for a repository not attached to the session: 403, message "GitHub access to ... is not enabled for this session". The same for source archives at `github.com/{owner}/{repo}/archive/` and `codeload.github.com`, "even a public one" | S2 "GitHub proxy", "Repository scope" | Yes, O6 rows 9 and 10 |
| D6 | Plain-HTTP (non-CONNECT) requests: 405 | S1 | No. Not tried |
| D7 | gRPC and HTTP/2-only APIs, WebSocket upgrades, client mTLS, certificate-pinned clients, HTTPS on ports other than 443, raw-TCP databases: "Not supported through the proxy" | S1 | No. Not tried |
| D8 | Too many connections or requests: 429 or 503; a connection that sends no complete request in 30 seconds: 408 | S1 | No |
| D9 | A network secret is never attached to requests to GitHub, the Anthropic API or the public package registries | S2 "Requests that never get the secret" | No |

### 3.2 Allowed (documented)

| # | Behaviour | Source | Also seen? |
| :- | :- | :- | :- |
| A1 | GitHub is reachable whatever the network access level, "through its separate proxy" | S2 "Access levels" | Consistent with O1 |
| A2 | git operations: the client in the VM "uses a scoped credential, which the proxy verifies and swaps for your actual GitHub token" | S2 "GitHub proxy" | Fetch and push of a branch worked in this session |
| A3 | REST API requests "from the built-in GitHub tools, and from `gh` under the `proxy-injected` placeholder, go out with your real credentials substituted" | S2 "GitHub proxy" and "Work with GitHub issues and pull requests" | Yes, O3, O4 |
| A4 | A push to any branch, as far as the proxy goes: "It doesn't limit which branches a push can update. To do that, use branch protection rules or rulesets on GitHub." | S2 "GitHub proxy" | Not tried on `main` |
| A5 | "GitHub decides which branches a session can update by applying your repository's branch protection rules and rulesets to the GitHub access you connected. A rule that access can bypass doesn't block a session's push" | S3 "Cloud execution security" | No |
| A6 | Files of public repositories through `raw.githubusercontent.com`, handled by the network proxy and its host list, not by the GitHub proxy | S2 "GitHub proxy", last paragraph | Yes, O9 |
| A7 | MCP connector traffic and the Anthropic API, which do not pass through the host list at all, the second even at level None | S2 "Access levels" | Not examined |

### 3.3 Who configures it, and whether a session can (documented)

- **Network access level and allowed domains.** Set per environment by the account holder, in the environment dialog at claude.ai/code; a shared environment only by an Owner from admin settings. "Each environment has its own allowed-domains list; there's no organization-level allowlist that admins can push to every member's environments." A change reaches running sessions "within about a minute" (S2 "Network access", "Allow specific domains", "Organization-shared environments").
- **GitHub credential.** Either the Claude GitHub App (public repositories, and private ones the App is installed on) or `/web-setup`, which sends the local `gh` token to Anthropic: "A cloud session you start yourself can then access any repository that token can access." Stored encrypted with the claude.ai account; removed by disconnecting GitHub at claude.ai, or revoked on GitHub (S4 "GitHub authentication options"; S5 "Connect from your terminal").
- **Where the credential is.** "GitHub credentials are stored encrypted on Anthropic's servers and never enter the session VM. The VM holds a short-lived credential scoped to that session" (S3).
- **A token set as an environment variable passes through unchanged**, and then anyone using the environment can read it (S2 "Work with GitHub issues and pull requests"). This is the documented way an account holder could give sessions a different, weaker token for `gh`; the same section does not say whether such a token also replaces the credential used for git pushes, and D4 says GraphQL stays refused either way.
- **Session changing the rules.** No sentence was found that gives a session a way to change the access level, the host list or the GitHub proxy's rules. S1 tells the session: "do not retry policy denials (403/407) — report them instead" and "never unset HTTPS_PROXY". That is an instruction to the session, not a mechanism.
- **Logging.** "All operations in cloud sessions are logged for compliance and audit purposes" (S3). Where an account holder reads that log was not found.

## 4. What was seen (read-only calls, this session, 2026-11-28)

A response is counted as "from GitHub" when it carried `Server: github.com` and an `X-Github-Request-Id` header, and "from the proxy" when it carried neither and its body's `documentation_url` was `https://docs.anthropic.com/en/docs/claude-code/github-actions`.

**O1. Host list (network proxy).** `curl` to `example.com`, `code.claude.com`, `docs.github.com`, `docs.anthropic.com`, `docs.claude.com`, `support.claude.com`, `www.anthropic.com`, `gist.github.com`: connection refused, and the host's own lines appended to the command output read `connect_rejected, HTTP 403 (the egress proxy refused the connection ...)` and "Allowed domains are set on claude.ai in a web browser: on a paid individual plan by the person, under Settings > Capabilities; on a Team or Enterprise plan by their admin, under Organization settings > Capabilities. On the Free plan, only package managers can be allowed." Reached: `api.github.com`, `github.com`, `raw.githubusercontent.com`, `codeload.github.com`, `uploads.github.com`.

**O2. GraphQL.** `POST /graphql` with `query{viewer{login}}`: 403 from the proxy, "GitHub GraphQL is not available from Claude Code sessions; use the REST API ...". The message goes on to name routes that exist only on the proxy: `GET /repos/{owner}/{repo}/pulls/{n}/ccr/review_threads`, `POST .../ccr/comments/{comment_id}/resolve` (or `/unresolve`), `PUT or DELETE .../ccr/auto_merge`, `POST .../ccr/ready_for_review`, `POST .../ccr/convert_to_draft`. None was called. They are in none of S1 to S5.

**O3. Placeholder.** `GH_TOKEN` equals `GITHUB_TOKEN` equals the string `proxy-injected` (compared in the shell, not printed). `AWS_ACCESS_KEY_ID` is the same placeholder. There is no `~/.config/gh`.

**O4. Credential attached outside the session.** `curl https://api.github.com/repos/getfatday/agent-handbook` with no `Authorization` header, and `curl https://api.github.com/rate_limit` with a made-up one, both came back 200 from GitHub with `X-Oauth-Scopes: delete_repo, gist, project, read:org, repo, workflow`, `X-Oauth-Client-Id: 178c6fc778ccc68e1d6a` and a rate limit of 5000. S7 gives that client id as the GitHub CLI's (`oauthClientID = "178c6fc778ccc68e1d6a"`), which fits a token sent with `/web-setup` (S5); that it came by that route is an inference.

**O5. What GitHub says of the credential.** `GET /user`: 200, login `getfatday`. `GET /repos/getfatday/agent-handbook`: `permissions.admin: true`, public, owner type `User`.

**O6. REST reads refused by the proxy (403, never reached GitHub).**

| # | Path (all GET) | Proxy's message |
| :- | :- | :- |
| 1 | `repos/getfatday/agent-handbook/actions/permissions`, `.../actions/permissions/workflow`, `.../actions/permissions/access`, `.../actions/secrets`, `.../actions/variables`, `.../actions/runners`, `.../actions/caches`, `.../actions/oidc/customization/sub` | "Access to this GitHub Actions path is not permitted through this proxy." |
| 2 | `.../collaborators`, `.../collaborators/getfatday/permission`, `.../invitations` | "Access to this GitHub API path is not permitted through this proxy." |
| 3 | `.../hooks`, `.../keys`, `.../environments`, `.../pages`, `.../autolinks` | same as 2 |
| 4 | `.../vulnerability-alerts`, `.../automated-security-fixes`, `.../secret-scanning/alerts` | same as 2 |
| 5 | `app` | same as 2 |
| 6 | `user/repos`, `user/emails`, `user/keys`, `user/installations`, `user/orgs`, `users/getfatday`, `users/getfatday/repos`, `orgs/github`, `gists`, `notifications`, `meta`, `octocat`, `emojis`, `licenses/mit`, `zen`, `installation/repositories` | "This GitHub API path is not available: sessions are bound to their configured repositories. Use repository-scoped endpoints (repos/{owner}/{repo}/...)." |
| 7 | `repositories/1` | "Numeric-ID repository paths (repositories/{id}/...) are not supported through this proxy. Use repos/{owner}/{repo}/... endpoints instead." |
| 8 | Web pages `github.com/getfatday/agent-handbook/settings`, `/settings/branches`, `/settings/rules`, `/settings/access`, `/actions`, `/pulls.atom` | same as 6 (first one read; the rest by status 403 only) |
| 9 | `repos/cli/cli`, `repos/getfatday/skills`, web page `github.com/cli/cli` | "GitHub access to this repository is not enabled for this session. Use add_repo to request access. ..." (documented, D5) |
| 10 | `codeload.github.com/cli/cli/tar.gz/refs/heads/trunk` | 403 (documented, D5; body not read) |
| 11 | `uploads.github.com/` | 400, "Request path could not be canonicalized." |

**O7. REST reads passed on to GitHub** (GitHub answered; 200 unless noted). On `repos/getfatday/agent-handbook`: the repository itself, `rulesets` (answer `[]`), `rules/branches/main`, `rulesets/rule-suites`, `branches`, `branches/main`, `branches/main/protection` (GitHub's own 404 "Branch not protected"), `tags/protection` (GitHub 404), `actions/runs`, `actions/workflows`, `actions/artifacts`, `dependabot/secrets`, `codespaces/secrets`, `interaction-limits`, `teams`, `traffic/views`, `deployments`, `releases`, `topics`, `git/refs/heads/main`, `private-vulnerability-reporting`, `immutable-releases`, `security-advisories`, `pulls`, `commits`, `contents/README.md`, `issues/54/sub_issues`, `issues/54/dependencies/blocked_by`, `forks`, `stargazers`, `labels`, `events`, `assignees`, `community/profile`, `notifications`, `commits/main/check-runs`, `commits/main/status`, and GitHub 404s for `properties/values`, `subscription`, `license`, `code-scanning/alerts`. Outside the repository: `user`, `rate_limit`, `search/repositories`, `search/issues`. Also passed: `git ls-remote https://github.com/cli/cli` (a public repository not attached), the web pages `github.com/getfatday/agent-handbook` and `.../issues/54`, and `codeload.github.com/getfatday/agent-handbook/...`.

**O8. A tool that widens repository scope.** This session is offered a tool named `add_repo` whose description (host-supplied text) says it adds a GitHub repository to the session, with `access: "read"` or `"push"`, the second "attached with credentials after the full repository-access checks", and "On some surfaces you may be asked to confirm the add before it applies." The proxy's own refusal in O6 row 9 points to it. Not called; what checks it applies was not seen.

**O9.** `raw.githubusercontent.com/cli/cli/trunk/README.md`: 200, for a repository not attached (documented, A6).

**Writes seen to pass, in the ordinary course of this ticket** (none touches a setting): assigning an issue, pushing a new branch, posting an issue comment, closing an issue, editing an issue body.

## 5. Documented, observed, and where they differ

- **Documented and observed alike:** D1, D4, D5, A1, A3, A6, and the placeholder (S2, O3).
- **Documented only, not observed:** D2, D3 (push restrictions), D6 to D9, A4, A5, A7. The push restrictions matter most here and rest on the documentation alone.
- **Observed only, found in no document read:** every row of O6 except 9 and 10; the `ccr` routes of O2; the `add_repo` tool of O8; the 400 of row 11. The refusal messages cite `docs.anthropic.com/en/docs/claude-code/github-actions` as their documentation; that host is refused by this session's network proxy and the fetch tool's request for it was not answered, so that page was **not read**. Its address is that of the GitHub Actions integration page, so it is unlikely to hold the path rules, but that is a guess.
- **Observed to differ from the documentation read:**
  - S2 says the Default environment is at level Trusted and lists `code.claude.com`, `docs.claude.com`, `support.claude.com`, `anthropic.com`, `www.anthropic.com` and `gist.github.com` in the Trusted list. All were refused here (O1). So this session is not at Trusted with the list as documented; and the host's own message (O1) places the setting under "Settings > Capabilities", which S2 does not mention (word search, no match). Likely cause: this session was started from a claude.ai chat, and S2 describes sessions started at claude.ai/code. Not confirmed.
  - The earlier research (issue 27) reported `GET /user` refused. Today it passed (O5), while `user/emails` and the rest of O6 row 6 were refused. Either the rule changed between the two sessions or the earlier report was of a different path. The rule set seen here is one session's on one day.
- **The path rules are a list of observations, not the rule.** 100 or so paths were tried. A path not in O6 is not thereby allowed, and nothing here says how the proxy treats a method other than GET on any path.

## 6. What this means for the map (inference, marked as such)

- For rulesets and branch protection, the read paths go through to GitHub, and no document read says the write paths are refused. Until someone shows otherwise, the safe reading is that the proxy does not protect them and that an admin credential behind the proxy can change them. This could be learned without a session attempting a write: the owner could ask Anthropic, or the owner could attempt the write himself from a session and report the answer.
- The proxy does appear to keep a session from reading, and perhaps from changing, collaborators, webhooks, deploy keys, environments and Actions settings and secrets. "Perhaps", because only reads were seen.
- The documented lever for making GitHub rules hold against a session is not the proxy but the credential: connect GitHub access that cannot bypass the rules (S3, A5). The GitHub App route and a token set in the environment are the two documented ways to give sessions something other than the owner's `gh` token (S4, S2); what permissions the Claude GitHub App holds on a repository was not read.

## 7. Looked for and not found

- Any document that lists the REST paths the GitHub proxy refuses, or states the rule behind "not permitted through this proxy". Searched: S1 in full; S2 by word search for the three refusal messages, "collaborator", "webhook", "add_repo", "ccr/", "canonicalized" (no match for any); S3, S4, S5 in full.
- Any statement that the proxy refuses, or allows, writes to rulesets, branch protection, repository settings, visibility or repository deletion. (The credential carries the `delete_repo` scope, O4.)
- Any way for a session to change the host list or the GitHub proxy's rules.
- A place where an outside party can read the settings in force for one account, or the audit log S3 mentions.
- A statement of who writes the GitHub proxy's path rules. No setting for them appears in S2's environment dialog (name, network access, variables, setup script, network secrets).
- Documentation of the `ccr` routes and of the `add_repo` tool.
- Whether S2 to S5 apply unchanged to sessions started from a claude.ai chat.

## 8. Not read, not verified

- `https://docs.anthropic.com/en/docs/claude-code/github-actions` (blocked, see Section 5). The first request for `https://code.claude.com/docs/en/claude-code-on-the-web.md` also went unanswered; a later one succeeded and is S4.
- The documentation index `code.claude.com/docs/llms.txt`, so other pages that might state the rules were not looked for. Not read: the pages on self-hosted environments, routines, Claude projects, data usage, admin setup, server-managed settings, the errors reference, and the Claude GitHub App's permissions.
- S6 only as a model-written extract. S8 only by word search.
- Any write behaviour, for the reason given at the top. The push restrictions D2 and D3 were not tested.
- Whether the proxy's answers depend on the method, on the session, on the plan, or on the date.
- The built-in GitHub tools S2 mentions: this session has none loaded, so what they can do was not seen.
- Nothing here has been run on a system other than this one session.
