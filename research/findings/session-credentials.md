# What the Claude GitHub App, or a token set in the environment, may do on a repository, and how each is connected to a session

Research for issue 70 of `getfatday/agent-handbook` (map issue 20). Written 2026-11-30 (UTC) by one worker session in the writer role. Revised the same day after the review on the ticket: each passage that named no primary source was given one or taken out, the marks of a reading and of an inference were put wherever something rests on them, and the earlier Section 8 (inferences for issue 53) was taken out, since an inference with no primary source of its own is no part of the findings.

Status: reading and read-only calls only. Every call to GitHub or to a web page was a GET or a `git ls-remote`; the session also used the built-in tool `get_me` and the host's documentation tool, which only read. No connection, token, setting, ruleset or protection was changed, on GitHub or on the host, and no write was attempted to see whether it is refused. Every statement about what a credential can do is a statement about what the host's or GitHub's documentation says. None was tested. The only things seen are the observations in Section 3, each one session's on one date.

This file does not repeat the research on the proxy (issue 54, `research/findings/proxy-refusals.md` on branch `research/proxy-refusals`) or on GitHub's mechanisms (issue 27, `research/findings/github-mechanisms.md` on branch `research/github-mechanisms`). It cites them as "54" and "27" with their own source ids. Where a statement here rests on one of them, the primary source that file names was opened again by this session and is cited beside it (G14 to G17).

## 1. Answer in brief

1. **There are four credentials to tell apart, not two.** The host's pages name two ways to connect GitHub, and the Claude GitHub App appears in two different forms (H1, H5, H6, H9):
   - **A. The owner's GitHub CLI token.** This is what sessions here use today: `GET https://api.github.com/rate_limit`, sent from the session with no `Authorization` header, came back 200 from GitHub with `X-Oauth-Client-Id: 178c6fc778ccc68e1d6a` (O2), and the GitHub CLI's source gives that id as its own (G14). That the token reached the host by `/web-setup` is an inference: it is the route H4 describes for a `gh` token, and no source says this token came that way.
   - **B. The owner's authorization of the Claude GitHub App** in the browser. A session then acts **as the owner**, with what both the owner and the App may do, on repositories where the App is installed (G2, G4). This rests on a reading, marked in Section 4.1: that the browser connection gives what GitHub calls a user access token. Everything said of B in this file rests on it. The host calls this "each member's GitHub access", not the App's (H9).
   - **C. The App acting as itself**, login `claude[bot]`. The host's pages give this identity to organization features (Code Review, PR Steward, Claude Approvals, Claude Tag: Team and Enterprise plans) and to the Claude Code GitHub Action, which runs in GitHub Actions and not in a cloud session (H5, H6, H8, H9, H14, H15, H20, H21). No page read gives it to a session a person starts.
   - **D. A token set as `GH_TOKEN` or `GITHUB_TOKEN` in a cloud environment.** It is a plain environment variable that `gh` and scripts in the session read (H2).
2. **The App cannot administer a repository, on the documentation's account.** The host lists the App's permissions; "Administration" is "Read" (H5). GitHub's permission data requires "Administration: write" to create, change or delete a ruleset or a branch protection rule, to change collaborators, and to change or delete the repository (G11). So C cannot change protection, and neither can B on the reading of Section 4.1. This rests on the host's list; GitHub's own page for the App was refused by the proxy and not read (O5).
3. **An App is eligible for a ruleset's bypass list; no source read puts the Claude GitHub App on one.** GitHub Apps are among those "eligible for bypass access", and people with admin access to the repository edit the ruleset (G9). The host tells administrators to keep the Claude GitHub App off the list (H6, H7). For B, whether a bypass the owner holds as administrator carries over when he acts through the App was not found (Section 4.3).
4. **A token set in the environment is not attached by the proxy and is not documented to replace the connected credential for the session as a whole.** It "passes through to the container unchanged, so your scripts and GitHub's `gh` CLI use it directly"; "anyone who uses the environment can read it" (H2). For `gh` and scripts, then, the page does describe the set token used in place of the credential the proxy substitutes: it describes that substitution for the case "If you set neither" (H2). The proxy's secret store is closed to GitHub: a network secret is never attached to GitHub requests (H2). Nothing read says a set token is used for `git push` or by the built-in GitHub tools; the page says the built-in tools authenticate "using whichever method you configured under GitHub authentication options" and that the git client's credential is swapped "for your actual GitHub token" (H2). Whether a session in such an environment can still reach the connected credential, by a request that carries no token for one, is not stated anywhere read (Section 5.2).
5. **No documented way was found to connect worker and coordinator sessions of one account with different GitHub credentials through the connection itself.** The pages describe one stored credential: the `/web-setup` token is stored "with your claude.ai account" and used by "your cloud sessions", and `/web-setup` "replaces that connection" made in the browser (H4). No sentence was found that lets two connections exist at once or lets a session choose. What the pages do let differ between two sessions of one account is the cloud environment, and with it the variable of point 4 (H2). A second claude.ai account is not described in any page read (Section 8). A worker started as a subagent, as this one was, runs in the calling session's container: "Subagents you start share this container" (H18; seen in O10).
6. **Under whose name.** A and D act as the owner, and so does B on the reading of Section 4.1: comments, pull requests, closes and merges carry the owner's login (G1, G2, G7, G8, H1, H8, H11). Seen for A: the calls of O7 returned `getfatday` as the user or actor of every comment, pull request and event read. For B, GitHub adds the App's badge to the owner's avatar and marks the audit-log entry (G2, G4). Only C carries another name, `claude[bot]` (G7, H15, H20, H21). Commits are a separate matter. GitHub "uses the email address set in your local Git configuration to associate commits pushed from the command line with your account" (G12). On this repository the commits made in sessions show the login `claude`: `GET /repos/getfatday/agent-handbook/commits?per_page=100` returned `author.login: claude` for 13 of 24 commits (O6), and `git config --get user.email` in the session gives `noreply@anthropic.com` (O8). That was seen under credential A only.

## 2. Sources and how each was read

### 2.1 The host's documentation

Fetched on 2026-11-30 with `curl` from `https://code.claude.com/docs/en/<page>.md`, which serves each page as Markdown. Read from the saved files. No page was read through a model-written extract. The pages carry no version or date; they are as served that day. The earlier research (54) could not reach this host with `curl` and used a fetch tool; this session could (O11).

| Id | Page | Read |
| :- | :- | :- |
| H1 | `claude-code-on-the-web.md`, "Use Claude Code in the cloud" (498 lines) | in full |
| H2 | `cloud-environments.md`, "Configure cloud environments" (824 lines) | lines 5 to 380 (through "Link output back to the session"); the rest (services, limits, setup scripts, the domain list) not read |
| H3 | `security.md`, "Security" (148 lines) | in full |
| H4 | `web-quickstart.md`, "Get started with Claude Code in the cloud" (279 lines) | in full |
| H5 | `github-actions.md`, "Claude Code GitHub Actions" (433 lines) | lines 76 to 175 (manual setup, uninstall, "GitHub App permissions"); the rest by word search only |
| H6 | `pr-steward-security.md`, "What PR Steward can access" (69 lines) | in full |
| H7 | `pr-steward-setup.md` | lines 9 to 48 |
| H8 | `pr-steward.md` | one line, found by search (line 53) |
| H9 | `admin-setup.md` | lines 132 to 161 ("Connected GitHub accounts") |
| H10 | `claude-projects.md`, "Let Claude coordinate ongoing work with Projects" (527 lines) | lines 76 to 150 and 476 to 487; lines 13, 54 and 512 by search |
| H11 | `routines.md`, "Automate work with scheduled tasks" (543 lines) | lines 63, 108, 281, 296 by search; lines 366 to 381 |
| H12 | `self-hosted-environments-deploy.md` (1094 lines) | lines 122 to 251 ("Configure git"); line 22 by search |
| H13 | `self-hosted-environments.md` | lines 11 and 43, by search |
| H14 | `feature-availability.md` | lines 49 to 55 and 344 to 353, by search |
| H15 | `approvals.md`, `approvals-setup.md` | three lines, by search (`claude[bot]`; the App's id) |
| H16 | `errors.md` | lines 4151 to 4247 (the GitHub connection errors) |
| H17 | `llms.txt`, the documentation index | by word search, to choose the pages above |
| H18 | The host's documentation tool inside the session (`read_documentation`): its index and the topics `github.access` and `environment.secrets` | in full; short texts the host supplies to the session |
| H19 | Descriptions of tools this session is offered: `create_session`, `create_environment`, `request_credential`, `add_repo` | read directly; host-supplied text |
| H20 | `https://claude.com/docs/claude-tag/admins/configure-github.md` | lines 9 to 19 and 131 to 161; the rest by word search. The page says Claude Tag "is in public beta" |
| H21 | `anthropics/claude-code-action`, branch `main`: `docs/faq.md` | lines 184 to 190, found by search. `docs/setup.md` and `docs/security.md` fetched and searched by word only; nothing rests on them |

### 2.2 GitHub's documentation

Read as raw source, fetched with `curl` from `raw.githubusercontent.com`, the way 27 read it. Repository `github/docs`, branch `main`; `git ls-remote` gave `6dd875c27b0a1262bb71679e979059c80ff8de72` during the session, the same commit 27 recorded. Files were fetched by branch name. Raw source holds Liquid templates: product names appear as variables, and text inside `{% ifversion %}` blocks may not show on github.com. In the quotations here each such variable is replaced by the name it stands for ("GitHub App", "GitHub", "personal access token"), and link markup is dropped; the quotations of host pages likewise drop link and emphasis markup. The rendered pages on `docs.github.com` were not opened.

| Id | File (prefix `content/` unless shown) | Read |
| :- | :- | :- |
| G1 | `apps/creating-github-apps/authenticating-with-a-github-app/about-authentication-with-a-github-app.md` | in full |
| G2 | `.../authenticating-with-a-github-app/authenticating-with-a-github-app-on-behalf-of-a-user.md` | in full |
| G3 | `.../authenticating-with-a-github-app/authenticating-as-a-github-app-installation.md` | lines 14 to 73 |
| G4 | `apps/using-github-apps/authorizing-github-apps.md` | in full |
| G5 | `apps/using-github-apps/installing-a-github-app-from-a-third-party.md` | in full |
| G6 | `data/reusables/apps/install-vs-authorize.md`, `about-installation.md`, `repo-admin-install-restriction.md` | in full |
| G7 | `apps/oauth-apps/building-oauth-apps/differences-between-github-apps-and-oauth-apps.md` | lines 20 to 94 |
| G8 | `authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens.md` | lines 25 to 120; the rest by heading search |
| G9 | `data/reusables/repositories/rulesets-bypass-step.md`, `rulesets-branch-tag-bypass-optional-step.md`, `repo-rules-permissions.md` | in full |
| G10 | `data/reusables/user-settings/token_access_capabilities.md` | in full (one sentence; 27 R9) |
| G11 | `src/github-apps/data/fpt-2022-11-28/server-to-server-permissions.json` and `fine-grained-pat-permissions.json` (the data behind "Permissions required for GitHub Apps" and "... for fine-grained personal access tokens") | by a script that printed the rows for chosen endpoint paths, and every endpoint listed under repository "Administration" in the first file |
| G12 | `account-and-profile/concepts/email-addresses.md`, `account-and-profile/how-tos/email-preferences/setting-your-commit-email-address.md` | lines found by search for "associate" and "attribut" |
| G13 | `authentication/managing-commit-signature-verification/about-commit-signature-verification.md` | lines found by search (20, 110 to 123, 148 to 150) |
| G14 | Repository `cli/cli`, branch `trunk` (`git ls-remote`: `aec38089147ae38264668843fa6126022c56a0e4`), `internal/authflow/flow.go`. The source 54 names as S7 | one line, found by search: `oauthClientID` |
| G15 | `repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches.md`. The source 27 names as S4 | lines 33, 37, 162 and 176, found by search for "admin permissions" and "bypass lists" |
| G16 | Repository `github/rest-api-description`, branch `main` (`git ls-remote`: `d560905bbf50d79e40d6a006ce2e5834cfd86a31`, the commit 27 recorded), `descriptions/api.github.com/api.github.com.json`, `info.version` 1.1.4. The source 27 names as A1 | by a script that printed: the property `current_user_can_bypass` of the schema `repository-ruleset`; the schema `repository-ruleset-bypass-actor`; the property names of the schemas `issue`, `issue-comment`, `commit` and `pull-request-review` |
| G17 | `apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps.md`. The source 27 names as S13 | the rows for `repo`, `delete_repo` and `workflow` (lines 45, 69, 77) |

Fetched and not read, so nothing rests on them: `choosing-permissions-for-a-github-app.md`, `about-creating-github-apps.md`, `deciding-when-to-build-a-github-app.md`, `generating-a-user-access-token-for-a-github-app.md`, `refreshing-user-access-tokens.md`, `reviewing-and-modifying-installed-github-apps.md`, `approving-updated-permissions-for-a-github-app.md`, `token-expiration-and-revocation.md`, `about-authentication-to-github.md`, `permission-levels-for-a-personal-account-repository.md`, `about-using-github-apps.md`, `reviewing-and-revoking-authorization-of-github-apps.md`, `creating-rulesets-for-a-repository.md`, `about-rulesets.md` (one line seen by search; 27 S1 read it in full), `personal-account-reference.md`, `username-changes.md`, `displaying-verification-statuses-for-all-of-your-commits.md`, `building-ci-checks-with-a-github-app.md`, `github-flow.md`, `rest/apps/installations.md`, `rest/authentication/permissions-required-for-github-apps.md`, `rest/authentication/endpoints-available-for-github-app-user-access-tokens.md`, the reusable `apps/generate-installation-access-token.md`, and the data files `user-to-server-rest.json`, `server-to-server-rest.json`, `fine-grained-pat.json`. Host pages fetched and not read: `claude-ship.md`, `agents.md`, `code-review.md`, `code-review-setup.md`, `approvals-github-rules.md`, `github-enterprise-server.md`, `self-hosted-environments-configuration.md`, `cross-session-messaging.md`, `share-sessions.md`, `ship-command.md`, `data-usage.md`, `mcp.md`, `desktop.md`; `env-vars.md` and `settings-reference.md` were searched for the two token variable names only.

## 3. What was seen (read-only, this session, 2026-11-30 UTC)

| Id | What was done | What came back |
| :- | :- | :- |
| O1 | Compared `GH_TOKEN` and `GITHUB_TOKEN` with the placeholder in the shell, without printing them | Both equal `proxy-injected`. No `~/.config/gh`. The session's entry point reads `remote_mobile` |
| O2 | `curl -D - https://api.github.com/rate_limit` with no `Authorization` header, and again with `Authorization: Bearer` and a made-up value | Both 200 from GitHub, with `X-Oauth-Client-Id: 178c6fc778ccc68e1d6a` and `X-Oauth-Scopes: delete_repo, gist, project, read:org, repo, workflow`. The same as 54 O4 two days earlier. The GitHub CLI's source has `oauthClientID = "178c6fc778ccc68e1d6a"` (G14; 54 S7). So the credential attached today is a token of the GitHub CLI's OAuth app, credential A. That it came by `/web-setup` is an inference from H4 |
| O3 | `GET /user`; `GET /repos/getfatday/agent-handbook` | Login `getfatday`, type `User`. Repository public, owner type `User`, `permissions.admin: true`. The first repository call answered 502; the second 200 |
| O4 | `GET .../rulesets`, `.../rules/branches/main`, `.../branches/main/protection` | `[]`, `[]`, GitHub's 404 "Branch not protected" |
| O5 | `GET .../installation`; `GET /apps/claude`; `GET /user/installations`; the web page `github.com/apps/claude` | GitHub 401 "A JSON web token could not be decoded" (the call is for an App's own token); the other three refused by the proxy with 403. **So this session cannot tell whether the Claude GitHub App is installed on this repository, and did not read the App's permissions from GitHub** |
| O6 | `GET /repos/getfatday/agent-handbook/commits?per_page=100` (24 commits on `main`); read `commit.author`, `commit.committer`, `author.login`, `committer.login`, `commit.verification.verified` | 11 have the account holder as author and `web-flow` (name "GitHub") as committer: the merges made on GitHub. 13 have author and committer e-mail `noreply@anthropic.com`, name `Claude` or `claude`, and `author.login` and `committer.login` are `claude`. All 24 have `verified: true` |
| O7 | `GET /repos/getfatday/agent-handbook/issues/comments?per_page=100&sort=created&direction=desc`; `GET .../pulls?state=all&per_page=100`; `GET .../issues/events?per_page=100` | Every one of the 100 comments: `user.login: getfatday`, `user.type: User`, `author_association: OWNER`, `performed_via_github_app: null`. Every one of the 11 pull requests: `user.login: getfatday`. Every one of the 100 events (closed, merged, labeled, assigned, sub-issue and dependency changes): `actor.login: getfatday`, `performed_via_github_app: null` |
| O8 | `git config --get` in the session's checkout | `user.name = Claude`, `user.email = noreply@anthropic.com`, `commit.gpgsign = true`, `gpg.format = ssh`, a signing key and a host signing program set, no `credential.helper` in the config. This matches what H12 says Anthropic-hosted sessions use |
| O9 | The built-in GitHub tool `get_me` | Login `getfatday`. The built-in tools act as the same account |
| O10 | The session's own situation | This worker was started by the directing session as a subagent. It runs in a git worktree inside the directing session's container, with the same environment variables, the same proxy and so the same credential. Its tool list includes `create_session`, whose description says a new session "inherits the calling session's environment" unless an `environment_id` is given (H19) |
| O11 | `curl` to `code.claude.com` and `claude.com` | Both reached. In 54 (O1) `code.claude.com` was refused; `claude.com` is not in its list. The allowed hosts differ between the two sessions; why was not looked into |
| O12 | `GET https://docs.anthropic.com/en/docs/claude-code/github-actions`, the address the proxy's refusals cite | Redirects to `https://code.claude.com/docs/en/github-actions`, the page read as H5. 54 could not open it. It holds the App's permission list. It does not list the paths the proxy refuses |

## 4. The Claude GitHub App

### 4.1 Two ways the App acts

GitHub's own account of any GitHub App (G1): it can authenticate "as an app installation", when "you want to attribute app activity to the app", or "on behalf of a user", when "you want to attribute app activity to a user".

- **On behalf of a user** (credential B). "The app can only access resources that the user has access to", "that it has permission to access", and "in an account where it is installed" (G2). "The GitHub App can only do things that both you and the app have permission to do" (G4). Authorizing and installing are separate acts: "You can install a GitHub App without authorizing the app. Similarly, you can authorize the app without installing the app" (G6).
- **As an installation** (credential C). "API requests made by an app installation are attributed to the app"; the token expires after one hour and can be used for git over HTTPS (G3). "An installation token identifies the app as a GitHub App bot account, such as @jenkins[bot]" (G7).

Which of the two a cloud session uses, by the host's pages:

- A person's own sessions use the person's access. "Their own cloud sessions use each member's GitHub access" (H9). Auto-fix and `/steward` "run in your own sessions, and they act as you" (H8). For a scheduled task, "Commits and pull requests carry your GitHub user" (H11). For a self-hosted runner that uses Anthropic's git proxy, two lines of a list: for user sessions, "Anthropic uses the GitHub OAuth token stored for the session's creator"; for bot and agent sessions, "Anthropic uses your organization's GitHub App installation token" (H12).
- The App's own identity is for organization features. "When an account is linked, Claude can act on its repositories as the Claude GitHub App, for features such as Code Review and Claude Tag" (H9). PR Steward "acts on GitHub as the Claude GitHub App" (H6). Claude Tag "gives Claude its own GitHub identity, the Claude GitHub App, so pull requests it opens from a channel or a DM are authored by Claude rather than by a person" (H20). Code Review, PR Steward and Claude Approvals are for "Team and Enterprise plans" (H14). The Claude Code GitHub Action "authenticates as the Claude GitHub App" when no `github_token` is passed (H5), and its comments then "appear as claude[bot]" (H21); it runs as a workflow in GitHub Actions.

The host does not use GitHub's term "user access token". That the browser connection of H1 ("Authorize the Claude GitHub App during web onboarding") yields one is this file's reading of H1 and H4 together with G2 and G4. Two host sentences fit it: with this connection "a session can clone any public repository, but can work in a private repository only when the Claude GitHub App is installed on it" (H4), and GitHub says an app "will always have at least read-only access to all public repositories" (G5). An error text of the host says the same from the other side: "web-connected accounts need it for private repos" (H16). If the reading is wrong, the rights of credential B are not known from what was read.

### 4.2 The App's permissions

From the host (H5), under "GitHub App permissions": the App "is shared by every Claude feature that integrates with GitHub", and "When you install the app, you grant the following permissions":

| Permission | Access |
| :- | :- |
| Actions | Read and write |
| Administration | Read |
| Checks | Read and write |
| Contents | Read and write |
| Dependabot alerts | Read |
| Discussions | Read and write |
| Issues | Read and write |
| Members | Read |
| Merge queues | Read |
| Metadata | Read |
| Pull requests | Read and write |
| Repository creation | Read and write |
| Repository hooks | Read and write |
| Statuses | Read |
| Workflows | Read and write |

"When you install the app, you accept its full permission set. GitHub doesn't let you accept a subset." The set "can also change ahead of the features that use it"; a new permission waits until the account owner approves it (H5). So this list is the host's statement on one day, and the list in force on a given installation is what its owner last approved.

What that set allows and does not, by GitHub's permission data for App tokens (G11). Each row printed for the endpoints below is marked as accepting user access tokens, and each but one as accepting installation tokens too; the one is repository transfer, which the data marks for user access tokens only:

- **Not allowed, because each needs "Administration: write":** `POST /repos/{owner}/{repo}/rulesets`, `PUT` and `DELETE .../rulesets/{ruleset_id}`; `PUT` and `DELETE .../branches/{branch}/protection` and every part of it; `PUT` and `DELETE .../collaborators/{username}`; `PATCH` and `DELETE /repos/{owner}/{repo}`; `PUT .../actions/permissions` and `.../actions/permissions/workflow`; environments; deploy keys; repository transfer.
- **Allowed with "Administration: read":** reading branch protection, Actions permissions, deploy keys, invitations, rule suites. Reading rulesets and the rules of a branch needs only "Metadata: read".
- **Allowed with the write permissions it has:** pushing and creating refs, and merging a pull request (`PUT .../pulls/{pull_number}/merge`), with "Contents: write"; opening a pull request and submitting a review, with "Pull requests: write"; commenting on and closing issues, with "Issues: write"; changing workflow files, with "Workflows: write"; disabling a workflow and re-running a run, with "Actions: write"; creating check runs, with "Checks: write"; creating repository webhooks, with "Webhooks: write" (the host's "Repository hooks").
- **Not allowed:** posting a commit status (`POST .../statuses/{sha}` needs "Commit statuses: write"; the App has "Statuses: Read").

These are what GitHub would allow. What Anthropic's service passes on is a second filter. For a person's own session the documented refusals are four: a push that deletes a branch, a push of anything other than a branch, GraphQL, and requests for a repository not attached (H2, "GitHub proxy"; H3; 54 Section 3.1 lists the same). For a PR Steward session acting as the App, a different list is documented. "Anthropic's service refuses these requests from a PR Steward session that acts as its GitHub App", and the list under that sentence has four items: approving a pull request; "Changing branch protection, rulesets, or statuses, or writing check runs"; deleting a branch; pushing tags. Merging, auto-merge, force-pushing, pushing to other branches and dismissing a review are under the heading "Requests left to GitHub's branch rules" (H6). No such list was found for a person's own session.

### 4.3 Can it bypass a ruleset or branch protection

- A ruleset has a bypass list, and "GitHub Apps" are among those eligible for it (G9). Whoever can edit the ruleset adds them: "People with admin access to a repository" (G9). Nothing read puts an App there by default.
- The App can also be named as the only accepted source of a required check. The host gives its id for that: "put the Claude app's ID, `1236702`, in `integration_id` in a ruleset or `app_id` in a branch protection rule" (H15, written for the Claude Approvals check). With "Checks: write" the App can create check runs (Section 4.2).
- The host's instruction: "keep the Claude GitHub App off each ruleset's bypass list. In a classic branch protection rule, keep it off the Allow specified actors to bypass required pull requests list" (H6); the same in H7.
- For a session, GitHub applies "your repository's branch protection rules and rulesets to the GitHub access you connected. A rule that access can bypass doesn't block a session's push" (H3; the same sentence for scheduled tasks in H11).
- A classic branch protection rule takes bypass actors only in an organization: "Actors may only be added to bypass lists when the repository belongs to an organization" (G15). This repository belongs to a personal account: `GET /repos/getfatday/agent-handbook` returned `owner.type: User` (O3).
- For credential B, on the reading of Section 4.1, the access is the owner's, narrowed by the App (G2, G4). Not found: whether a bypass that belongs to the owner as repository administrator still applies when he acts through an App that has only "Administration: Read". The sources show two such bypasses. "Repository admins" are among those eligible for a ruleset's bypass list (G9). And "By default, the restrictions of a branch protection rule do not apply to people with admin permissions to the repository" (G15; 27 S4 is the same page). GitHub's API description has a field that would show the answer for a ruleset without a write: `current_user_can_bypass`, "The bypass type of the user making the API request for this ruleset", with the values `always`, `pull_requests_only`, `never` and `exempt` (G16; 27 Section 4.1 names the field).

### 4.4 How it is connected, and by whom

- **Authorizing (for B).** The account holder, at claude.ai/code: "claude.ai/code sends you to GitHub's authorization page. Approve the authorization request" (H4). On Team and Enterprise plans an Owner of the Claude organization must first turn on the GitHub connector (H4).
- **Installing.** The owner of the GitHub account: "Anyone can install GitHub Apps on their personal account" (G5). At installation the person chooses "All repositories" or "Only select repositories" (G5). The host's link is `github.com/apps/claude/installations/new` (H4).
- **What depends on installation.** Private repositories under connection B; Auto-fix; GitHub triggers of scheduled tasks; and projects: "threads in a project need the Claude GitHub App installed on each repository they clone, whichever method you connected with" (H1), and the connected account "needs push access" to the repository (H10).
- **Removing.** "disconnect GitHub at claude.ai/customize/connectors. Disconnecting deletes the GitHub credentials your cloud sessions use, whether they came from the browser or from `/web-setup`" (H4). Uninstalling the App is done on GitHub (H5).
- **Not a session's act.** The host's text to the session says the person connects or reconnects at `claude.ai/connect-github` and installs the App "from that same page" (H18).

## 5. A token set in the environment

### 5.1 How it is set, and by whom

In the environment's settings, as a variable in `.env` form (H2, "Set environment variables"). A personal environment is edited by its account holder; a shared one by an Owner (H2). "Anyone who uses the environment can read the values" (H2). An existing session keeps the values it last read until its VM is next restored or rebuilt (H2).

A session cannot do this quietly. The tools this session is offered for environments each show the person an approval prompt, and their descriptions forbid secrets in variables: "NEVER put secrets (API keys, tokens, passwords) in environment variables or the setup script: both are stored in plain text on the environment and shown in the approval prompt" (H19). The tool that asks the person for a credential says it cannot help with GitHub (H19). None was called.

### 5.2 Whether the proxy attaches it in place of the owner's credential

As read, the proxy does not attach it, in two senses. What the page says of `gh` and scripts is in the first; what it leaves unsaid follows.

- **The proxy does not attach it.** "If you set a token, it passes through to the container unchanged, so your scripts and GitHub's `gh` CLI use it directly." Otherwise both variables hold the placeholder "and the proxy substitutes your real credentials on outbound GitHub requests". "A token you set is an ordinary environment variable, so anyone who uses the environment can read it; the proxy path keeps the credential out of the environment configuration and the session VM" (H2). So with D the token is inside the session, which is what the proxy otherwise prevents. For `gh` and for scripts the page does describe a set token used in place of the credential the proxy substitutes: the substitution is described for the case "If you set neither" (H2).
- **The proxy's own store cannot hold a GitHub token.** Network secrets are the host's way to keep a key outside the session. "The agent proxy never attaches a secret you add to these requests", and the first item of that list is GitHub: "the GitHub proxy authenticates requests to GitHub instead, so you don't need a network secret for it" (H2).

Not stated anywhere read, and decisive for whether D narrows what a session can do:

- Whether, in an environment where `GH_TOKEN` is set, a request that carries **no** token, or a made-up one, still gets the connected credential. In a session where neither variable is set, it does: `curl -D - https://api.github.com/rate_limit` with no `Authorization` header, and again with `Authorization: Bearer` and a made-up value, each came back 200 from GitHub with the client id and scopes of the connected credential (O2; 54 O4 saw the same on 2026-11-28). The page's words for that case: "the proxy substitutes your real credentials on outbound GitHub requests" (H2).
- Whether `git push` uses the set token. The page says only that the git client "uses a scoped credential, which the proxy verifies and swaps for your actual GitHub token" (H2).
- Whether the built-in GitHub tools use it. The page says they authenticate "through the GitHub proxy using whichever method you configured under GitHub authentication options" (H2), which reads as: not the variable.

Requests made with a set token still pass the GitHub proxy: the GraphQL refusal "applies to every request through the proxy regardless of the credentials you supply, so a `GH_TOKEN` you set gets the same 403" (H2).

### 5.3 What a fine-grained token is, on GitHub's account

- It is the owner's. "Personal access tokens are intended to access GitHub resources on behalf of yourself"; both kinds "are tied to the user who generated them" (G8). "A token has the same capabilities ... that the owner of the token has, and is further limited by any scopes or permissions granted to the token" (G10).
- It can be narrow: "limited to access resources owned by a single user or organization", "further limited to only access specific repositories", "granted specific, fine-grained permissions" (G8). The permission each endpoint needs is the same list as for an App (G11): for example "Contents: write" to push, "Pull requests: write" to open a pull request, "Issues: write" to comment or close, "Administration: write" for rulesets and protection, "Workflows: write" for workflow files.
- It is made by the account holder in GitHub's settings, with an expiry the holder chooses; "Tokens always include read-only access to all public repositories" (G8).
- Limits GitHub lists: it cannot "call the Checks API", and cannot be used "to contribute to repositories where the user is an outside or repository collaborator" (G8).

## 6. Can worker and coordinator sessions be connected with different credentials

| Level | What the pages say | Source |
| :- | :- | :- |
| The claude.ai account | The pages describe one stored credential for an account's cloud sessions. The `/web-setup` token is stored "with your claude.ai account, and your cloud sessions use it"; if GitHub was connected in the browser, `/web-setup` "replaces that connection for your cloud sessions". No sentence was found that lets two connections exist at once or lets a session choose | H4 |
| The cloud environment | Each session runs in one environment, chosen when it starts. Variables, network secrets and network access are per environment. This is the one place found in the pages where a GitHub token can differ between two sessions of one account, and it is the variable of Section 5 | H2 |
| A session started by another session | The tool's description: a new session "inherits the calling session's environment" unless an `environment_id` is given | H19 |
| A subagent | Runs in the calling session's container. The host's text: "Subagents you start share this container". Seen here: same variables, same proxy | H18, O10 |
| A thread of a project | Uses the environment set in the project's settings; needs the App installed and the connected account's push access. Nothing read gives a thread an identity other than the account holder's. Projects are for Pro, Max and Ultra, by rollout | H2, H10 |
| A self-hosted environment | The deployment supplies git credentials and can "mint a short-lived, least-scoped token per session", or "commit under your own bot identity". Self-hosted environments are "in public beta on Team and Enterprise plans" | H12, H13 |
| Claude Tag | "Claude's GitHub requests always act as the Claude GitHub App"; adding `api.github.com` "as a custom connector with your own token doesn't change it". Claude Tag "is in public beta" (H20) and is "the Slack integration for Team and Enterprise plans" (H2) | H20, H2 |

So, on the pages read, no way was found for the coordinator and the workers of one account to hold different GitHub connections: the stored credential is the account's (H4). A separate environment for workers can hold a token that `gh` and scripts use (H2). The page does not say that this takes the account's connection away from those sessions (Section 5.2).

## 7. Under whose name each credential's acts appear

**Comments, pull requests, closes, merges, labels.** GitHub attributes a request according to how it authenticated: an App's installation token "when you want to attribute app activity to the app", a token on behalf of a user "when you want to attribute app activity to a user" (G1). An OAuth app's token "identifies the app as the user who signed into the app" (G7). A personal access token acts "on behalf of yourself" (G8).

- A: the owner. Credential A is a token of the GitHub CLI's OAuth app (O2, G14), and such a token identifies as the user who signed in (G7). Seen: `GET /repos/getfatday/agent-handbook/issues/comments?per_page=100&sort=created&direction=desc`, `GET .../pulls?state=all&per_page=100` and `GET .../issues/events?per_page=100` returned `getfatday` as `user.login` or `actor.login` on every item, and `performed_via_github_app: null` on every comment and event (O7).
- B, on the reading of Section 4.1: the owner, with the App shown beside him. "API requests made by an app on behalf of a user will be attributed to that user. For example, if your app posts a comment on behalf of a user, the GitHub UI will show the user's avatar photo along with the app's identicon badge"; the audit and security logs "will list the user as the actor", with the access type given as "GitHub App user-to-server token" (G2, G4). The host says the same of Auto-fix replies: they "are posted using your GitHub account, so they appear under your username, but each reply is labeled as coming from Claude Code" (H1). Not found: whether the REST field `performed_via_github_app` is filled for such a comment.
- C: `claude[bot]` (H15, H20, H21; G7 for the form of the name). GitHub's API description has the property `performed_via_github_app` on issues and on issue comments (G16).
- D: the owner. Both kinds of personal access token "are tied to the user who generated them" (G8). In GitHub's API description the schema `issue-comment` has `user`, `author_association` and `performed_via_github_app`, and no property that names a token (G16, property names printed by script; 27 Section 3 looked in the same place and found none).

**Commits.** GitHub "uses the email address set in your local Git configuration to associate commits pushed from the command line with your account" (G12). In GitHub's API description the schema `commit` has `author` and `committer` and no property for who pushed (G16). In an Anthropic-hosted session the settings are `user.name = Claude`, `user.email = noreply@anthropic.com`, with each commit signed "via Anthropic's signing service", "verifiable on GitHub against Anthropic's published SSH signing key" (H12, describing what `--configure-git` copies from Anthropic-hosted sessions; seen in O8). On this repository the 13 commits that sessions made show the login `claude` and are verified, and the 11 merges made on GitHub show the account holder and `web-flow` (O6). GitHub marks a commit as verified when it "has a GPG, SSH, or S/MIME signature that is cryptographically verifiable" (G13). This was seen under credential A only. Whether B or D changes it was not seen, and no sentence read says that the pushing credential plays no part.

One host sentence does not match what was seen: for scheduled tasks, "Commits and pull requests carry your GitHub user" (H11). Pull requests here do (O7). Commit authorship here does not (O6). The sentence may mean the pusher, or scheduled tasks may differ from other cloud sessions; neither was looked into.

## 8. Looked for and not found

- A sentence saying that a `GH_TOKEN` set in an environment is used for `git push` or by the built-in GitHub tools, or that setting it stops the proxy from attaching the connected credential.
- Any way to give one session, or one environment, its own GitHub credential that stays outside the session. Network secrets exclude GitHub (H2).
- Any documented way for a session that a person starts to act as `claude[bot]` or as another bot identity, on any plan, in an Anthropic-hosted environment.
- The words "user access token", or any statement of the token type, in the host's account of the browser connection.
- The App's permissions as GitHub shows them (`github.com/apps/claude` and `GET /apps/claude` were refused by the proxy, O5), and whether the App is installed on this repository.
- For a person's own session, a list of the GitHub requests Anthropic's service refuses beyond the four of 54, such as H6 gives for PR Steward. In particular nothing on ruleset or protection writes. Issue 69, item 1, is still open on what was read.
- Whether an administrator's bypass carries over to a user access token of an App without "Administration: write" (Section 4.3).
- Whether `performed_via_github_app` is set for an act made with a user access token.
- A sentence saying whether the credential that pushes a commit plays any part in the name GitHub shows on it.
- A sentence saying that the token sessions use today reached the host by `/web-setup`.
- A procedure for changing from the `/web-setup` connection to the browser connection, and what happens to running sessions when the connection changes.
- Whether one person may hold two claude.ai accounts connected to two GitHub accounts. The host's and GitHub's terms were not read.
- Where an account holder reads which credential a given request used. H3's "All operations in cloud sessions are logged" names no place (54 looked for it too).

## 9. Not read, not verified

- Anything by test. No write was made with any credential; credentials B, C and D were not in use in this session, so everything about them is documentation only.
- GitHub's rendered pages, and the App's public page.
- The parts of each page outside the line ranges in Section 2. In particular H2 after line 380, most of H5, H10, H11 and H12, and the whole of the pages on Code Review, Claude Approvals, GitHub Enterprise Server, data usage, Remote Control, settings and the errors reference beyond the lines named.
- The Claude Tag documentation beyond the one page H20.
- `anthropics/claude-code-action` beyond three files searched by word; its custom GitHub App route was not read.
- GitHub's pages listed at the end of Section 2.2, the REST API description beyond the schemas named under G16, organization and enterprise features, GitHub's terms on machine accounts, and the audit log.
- Whether the host's pages, written for sessions started at claude.ai/code, apply unchanged to this session's surface (54 raised this; O11 shows the allowed hosts differ between two sessions of this effort).
- The pages as they stood on 2026-11-28. 54 reports H2 as naming the Default environment's level "Trusted"; the page served on 2026-11-30 says "Limited" and that "An environment saved as Trusted ... opens as Limited". The two copies were not compared.

## 10. Table

"Documented" means the sources say so; nothing in this table was tested. The repository is public and owned by a personal account: `GET /repos/getfatday/agent-handbook` returned `visibility: public` and `owner.type: User` (O3). Every cell of row B rests on the reading marked in Section 4.1: that the browser connection gives a user access token.

| Credential | Rights on the repository | Can it change or bypass protection | Name its acts appear under | How it is connected, and by whom |
| :- | :- | :- | :- | :- |
| **A. The owner's GitHub CLI OAuth token.** In use today: `GET https://api.github.com/rate_limit` from the session, with no `Authorization` header, returned `X-Oauth-Client-Id: 178c6fc778ccc68e1d6a`, which the GitHub CLI's source gives as its own (O2, G14) | All of the owner's. `GET /repos/getfatday/agent-handbook` returned `permissions.admin: true`, and the response headers of O2 give the scopes `repo`, `workflow`, `delete_repo` and others; `repo` "Grants full access to public" and private repositories (G17). Reaches every repository the token can, with no App installed (H1, H4). Narrowed by what the GitHub proxy refuses: four things documented (H2, H3), and a set of paths that 54 saw refused and found in no document (54 O6) | Change: by inference, yes on GitHub's side. The owner is the administrator (O3), a token "has the same capabilities ... that the owner of the token has" (G10), and `repo` grants "full access" (G17). No sentence read says in so many words that `repo` reaches ruleset and protection changes; 27 Section 3 marks the same inference. Whether the proxy passes such a write is not stated in H2 or H3 and is not known (54; issue 69). Bypass: "A rule that access can bypass doesn't block a session's push" (H3) | The owner's login for comments, pull requests, closes and merges (G7). Seen: the three calls of O7 returned `getfatday` as user or actor of every item, and `performed_via_github_app: null`. Commits made in sessions: `GET /repos/getfatday/agent-handbook/commits?per_page=100` returned `author.login: claude` and `verified: true` for them (O6); `git config --get user.email` in the session gives `noreply@anthropic.com` (O8; G12 for how GitHub ties a commit to an account) | By inference, `/web-setup`: the account holder runs it in the Claude Code CLI, it sends the token `gh auth token` prints, and the token is stored with the claude.ai account (H4). No source says this token came that way; H4 is the one route the pages describe for a `gh` token. Removed at claude.ai/customize/connectors, or revoked on GitHub (H4) |
| **B. The owner's authorization of the Claude GitHub App** (a user access token, on this file's reading of H1 and H4) | On that reading: what both the owner and the App may do, where the App is installed (G2, G4); public repositories read-only elsewhere (G5, H4). With the App's set (H5): contents, issues, pull requests, workflows, Actions, checks, webhooks read and write; Administration read; statuses read | On that reading. Change: no. Rulesets, branch protection, collaborators and repository settings need "Administration: write" (G11); the App has "Read" (H5). Bypass: as far as GitHub lets this access bypass (H3); whether the owner's administrator bypass carries over was not found (Section 4.3) | On that reading: the owner's login, with the App's badge beside the avatar in GitHub's interface and "GitHub App user-to-server token" in the audit log (G2, G4; H1, H8, H11). Commits: not seen | The account holder authorizes at claude.ai/code and installs the App on the account, choosing repositories (H4, G5). On Team and Enterprise an Owner first turns on the GitHub connector (H4). Replaced by `/web-setup` if that is run later (H4) |
| **C. The Claude GitHub App as itself** (an installation token) | The App's permission set (H5) on the repositories chosen at installation (G5). Not tied to any person's rights (G1, G3) | Change: no. Rulesets, branch protection, collaborators and repository settings need "Administration: write" (G11); the App has "Read" (H5). Bypass: an administrator can add an App to a ruleset's bypass list (G9); a classic branch protection rule takes bypass actors only in an organization (G15); no source read puts the App on a list, and the host says to keep it off (H6, H7). For PR Steward sessions Anthropic's service also refuses approving, and changing protection, rulesets or statuses (H6) | `claude[bot]` (H15, H20, H21; G7) | Not available to a session a person starts, on the pages read. Used by Code Review, PR Steward, Claude Approvals and Claude Tag once the GitHub account is linked to a Claude organization, by an Owner or through a member's connection (H9; Team and Enterprise: H14), and by the Claude Code GitHub Action in a workflow when no `github_token` is passed (H5) |
| **D. A fine-grained personal access token set as `GH_TOKEN` or `GITHUB_TOKEN` in a cloud environment** | Whatever its maker grants: one resource owner, chosen repositories, chosen permissions, never more than the owner's own rights (G8, G10). Used by `gh` and scripts in place of the placeholder (H2). Not documented as used by `git push` or by the built-in tools (H2). Whether the session can still reach the connected credential is not stated (Section 5.2) | Change: only if made with "Administration: write" (G11). Bypass: not found. A token has its owner's capabilities, narrowed by its own permissions (G10); whether an administrator's bypass carries over to a token without "Administration: write" was not found. "A rule that access can bypass doesn't block a session's push" (H3) | The owner's login: such tokens "are tied to the user who generated them" (G8). No property of an issue comment names a token (G16). Commits: not seen | The account holder makes the token in GitHub's settings (G8) and puts it in the environment's variables at claude.ai; an Owner does so for a shared environment. It is readable by everyone who uses the environment and by the session itself. The proxy does not attach it, and a network secret cannot be used for GitHub (H2) |
| **E. A credential a self-hosted runner supplies** (named for completeness) | Whatever the deployment gives it; it can be minted per session, and can be a bot identity of the deployment's own (H12) | As GitHub applies rules to that credential (H11) | The identity the deployment sets (H12) | The organization's own infrastructure. Public beta, Team and Enterprise plans, off by default (H13). Not read beyond "Configure git" |
