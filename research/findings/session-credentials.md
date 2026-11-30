# What the Claude GitHub App, or a token set in the environment, may do on a repository, and how each is connected to a session

Research for issue 70 of `getfatday/agent-handbook` (map issue 20). Written 2026-11-30 (UTC) by one worker session in the writer role.

Status: reading and read-only calls only. Every call made was a GET or a `git ls-remote`. No connection, token, setting, ruleset or protection was changed, on GitHub or on the host, and no write was attempted to see whether it is refused. Every statement about what a credential can do is a statement about what the host's or GitHub's documentation says. None was tested. The only things seen are the observations in Section 3, each one session's on one date.

This file does not repeat the research on the proxy (issue 54, `research/findings/proxy-refusals.md` on branch `research/proxy-refusals`) or on GitHub's mechanisms (issue 27, `research/findings/github-mechanisms.md` on branch `research/github-mechanisms`). It cites them as "54" and "27" with their own source ids.

## 1. Answer in brief

1. **There are four credentials to tell apart, not two.** The host's pages name two ways to connect GitHub, and the Claude GitHub App appears in two different forms (H1, H5, H6, H9):
   - **A. The owner's GitHub CLI token**, sent with `/web-setup`. This is what sessions here use today (O2, and 54 O4).
   - **B. The owner's authorization of the Claude GitHub App** in the browser. A session then acts **as the owner**, with what both the owner and the App may do, on repositories where the App is installed (G2, G4). The host calls this "each member's GitHub access", not the App's (H9).
   - **C. The App acting as itself**, login `claude[bot]`. The host's pages give this identity to organization features (Code Review, PR Steward, Claude Approvals, Claude Tag: Team and Enterprise plans) and to the Claude Code GitHub Action, which runs in GitHub Actions and not in a cloud session (H5, H6, H8, H9, H14, H15, H20, H21). No page read gives it to a session a person starts.
   - **D. A token set as `GH_TOKEN` or `GITHUB_TOKEN` in a cloud environment.** It is a plain environment variable that `gh` and scripts in the session read (H2).
2. **The App cannot administer a repository, on the documentation's account.** The host lists the App's permissions; "Administration" is "Read" (H5). GitHub's permission data requires "Administration: write" to create, change or delete a ruleset or a branch protection rule, to change collaborators, and to change or delete the repository (G11). So neither C nor B can change protection. This rests on the host's list; GitHub's own page for the App was refused by the proxy and not read (O5).
3. **The App can bypass a ruleset only if an administrator puts it on that ruleset's bypass list.** GitHub Apps are eligible for the list (G9). The host tells administrators to keep the Claude GitHub App off it (H6, H7).
4. **A token set in the environment is not attached by the proxy and is not documented to replace the connected credential.** It "passes through to the container unchanged, so your scripts and GitHub's `gh` CLI use it directly"; "anyone who uses the environment can read it" (H2). The proxy's secret store is closed to GitHub: a network secret is never attached to GitHub requests (H2). Nothing read says a set token is used for `git push` or by the built-in GitHub tools; the page says the built-in tools authenticate "using whichever method you configured under GitHub authentication options" and that the git client's credential is swapped "for your actual GitHub token" (H2). So, as read, D adds a second credential to a session. It does not take the first away.
5. **Worker and coordinator sessions cannot be connected with different GitHub credentials through the connection itself.** The connection belongs to the claude.ai account: one credential, stored "with your claude.ai account", used by "your cloud sessions"; `/web-setup` "replaces that connection" (H4). What can differ between two sessions of one account is the cloud environment, and with it the variable of point 4 (H2, O10). A worker started as a subagent, as this one was, runs in the coordinator's own container and has the same environment and the same proxy (O10).
6. **Under whose name.** A, B and D act as the owner: comments, pull requests, closes and merges carry the owner's login (G1, G2, G8, H1, H8, H11; seen for A in O7). For B, GitHub adds the App's badge to the owner's avatar and marks the audit-log entry (G2, G4). Only C carries another name, `claude[bot]` (G7, H15, H20, H21). Commits are a separate matter: the name on a commit comes from the git settings inside the session, not from the credential that pushes it, and on this repository session commits already show the login `claude` (O6, O8, G12).

What follows for the identity ticket (issue 53) is in Section 8, marked as inference.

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

Fetched and not read, so nothing rests on them: `choosing-permissions-for-a-github-app.md`, `about-creating-github-apps.md`, `deciding-when-to-build-a-github-app.md`, `generating-a-user-access-token-for-a-github-app.md`, `refreshing-user-access-tokens.md`, `reviewing-and-modifying-installed-github-apps.md`, `approving-updated-permissions-for-a-github-app.md`, `scopes-for-oauth-apps.md`, `token-expiration-and-revocation.md`, `about-authentication-to-github.md`, `about-protected-branches.md`, `permission-levels-for-a-personal-account-repository.md`, `about-using-github-apps.md`, `reviewing-and-revoking-authorization-of-github-apps.md`, `creating-rulesets-for-a-repository.md`, `about-rulesets.md` (one line seen by search; 27 S1 read it in full), `personal-account-reference.md`, `username-changes.md`, `displaying-verification-statuses-for-all-of-your-commits.md`, `building-ci-checks-with-a-github-app.md`, `github-flow.md`, `rest/apps/installations.md`, `rest/authentication/permissions-required-for-github-apps.md`, `rest/authentication/endpoints-available-for-github-app-user-access-tokens.md`, the reusable `apps/generate-installation-access-token.md`, and the data files `user-to-server-rest.json`, `server-to-server-rest.json`, `fine-grained-pat.json`. Host pages fetched and not read: `claude-ship.md`, `agents.md`, `code-review.md`, `code-review-setup.md`, `approvals-github-rules.md`, `github-enterprise-server.md`, `self-hosted-environments-configuration.md`, `cross-session-messaging.md`, `share-sessions.md`, `ship-command.md`, `data-usage.md`, `mcp.md`, `desktop.md`; `env-vars.md` and `settings-reference.md` were searched for the two token variable names only.

## 3. What was seen (read-only, this session, 2026-11-30 UTC)

| Id | What was done | What came back |
| :- | :- | :- |
| O1 | Compared `GH_TOKEN` and `GITHUB_TOKEN` with the placeholder in the shell, without printing them | Both equal `proxy-injected`. No `~/.config/gh`. The session's entry point reads `remote_mobile` |
| O2 | `GET /rate_limit` with no `Authorization` header, and again with a made-up one | Both 200 from GitHub, with `X-Oauth-Client-Id: 178c6fc778ccc68e1d6a` and `X-Oauth-Scopes: delete_repo, gist, project, read:org, repo, workflow`. The same as 54 O4 two days earlier. 54 S7 gives that client id as the GitHub CLI's. So the credential attached today is still credential A; that it came by `/web-setup` is an inference from H4 |
| O3 | `GET /user`; `GET /repos/getfatday/agent-handbook` | Login `getfatday`, type `User`. Repository public, owner type `User`, `permissions.admin: true`. The first repository call answered 502; the second 200 |
| O4 | `GET .../rulesets`, `.../rules/branches/main`, `.../branches/main/protection` | `[]`, `[]`, GitHub's 404 "Branch not protected" |
| O5 | `GET .../installation`; `GET /apps/claude`; `GET /user/installations`; the web page `github.com/apps/claude` | GitHub 401 "A JSON web token could not be decoded" (the call is for an App's own token); the other three refused by the proxy with 403. **So this session cannot tell whether the Claude GitHub App is installed on this repository, and did not read the App's permissions from GitHub** |
| O6 | `GET .../commits?per_page=100` (24 commits on `main`) | 11 have the account holder as author and `web-flow` (name "GitHub") as committer: the merges made on GitHub. 13 have author and committer e-mail `noreply@anthropic.com`, name `Claude` or `claude`, and GitHub shows the login `claude` for both. All 24 are marked verified |
| O7 | The 100 newest issue comments; all 11 pull requests; the 100 newest issue events | Every comment: user `getfatday`, type `User`, `OWNER`, `performed_via_github_app: null`. Every pull request by `getfatday`. Every event (closed, merged, labeled, assigned, sub-issue and dependency changes) has actor `getfatday` and `performed_via_github_app: null` |
| O8 | `git config --get` in the session's checkout | `user.name = Claude`, `user.email = noreply@anthropic.com`, `commit.gpgsign = true`, `gpg.format = ssh`, a signing key and a host signing program set, no `credential.helper` in the config. This matches what H12 says Anthropic-hosted sessions use |
| O9 | The built-in GitHub tool `get_me` | Login `getfatday`. The built-in tools act as the same account |
| O10 | The session's own situation | This worker was started by the directing session as a subagent. It runs in a git worktree inside the directing session's container, with the same environment variables, the same proxy and so the same credential. Its tool list includes `create_session`, whose description says a new session "inherits the calling session's environment" unless an `environment_id` is given (H19) |
| O11 | `curl` to `code.claude.com` and `claude.com` | Reached. In 54 (O1) both were refused. The allowed hosts differ between the two sessions; why was not looked into |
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

What that set allows and does not, by GitHub's permission data for App tokens (G11; each row printed is marked as accepting both installation tokens and user access tokens):

- **Not allowed, because each needs "Administration: write":** `POST /repos/{owner}/{repo}/rulesets`, `PUT` and `DELETE .../rulesets/{ruleset_id}`; `PUT` and `DELETE .../branches/{branch}/protection` and every part of it; `PUT` and `DELETE .../collaborators/{username}`; `PATCH` and `DELETE /repos/{owner}/{repo}`; `PUT .../actions/permissions` and `.../actions/permissions/workflow`; environments; deploy keys; repository transfer.
- **Allowed with "Administration: read":** reading branch protection, Actions permissions, deploy keys, invitations, rule suites. Reading rulesets and the rules of a branch needs only "Metadata: read".
- **Allowed with the write permissions it has:** pushing and creating refs, and merging a pull request (`PUT .../pulls/{pull_number}/merge`), with "Contents: write"; opening a pull request and submitting a review, with "Pull requests: write"; commenting on and closing issues, with "Issues: write"; changing workflow files, with "Workflows: write"; disabling a workflow and re-running a run, with "Actions: write"; creating check runs, with "Checks: write"; creating repository webhooks, with "Webhooks: write" (the host's "Repository hooks").
- **Not allowed:** posting a commit status (`POST .../statuses/{sha}` needs "Commit statuses: write"; the App has "Statuses: Read").

These are what GitHub would allow. What Anthropic's service passes on is a second filter. For a person's own session the documented refusals are the four of 54. For a PR Steward session acting as the App, a different list is documented. "Anthropic's service refuses these requests from a PR Steward session that acts as its GitHub App", and the list under that sentence has four items: approving a pull request; "Changing branch protection, rulesets, or statuses, or writing check runs"; deleting a branch; pushing tags. Merging, auto-merge, force-pushing, pushing to other branches and dismissing a review are under the heading "Requests left to GitHub's branch rules" (H6). No such list was found for a person's own session.

### 4.3 Can it bypass a ruleset or branch protection

- A ruleset has a bypass list, and "GitHub Apps" are among those eligible for it (G9). Whoever can edit the ruleset adds them: "People with admin access to a repository" (G9). Nothing read puts an App there by default.
- The App can also be named as the only accepted source of a required check. The host gives its id for that: "put the Claude app's ID, `1236702`, in `integration_id` in a ruleset or `app_id` in a branch protection rule" (H15, written for the Claude Approvals check). With "Checks: write" the App can create check runs (Section 4.2).
- The host's instruction: "keep the Claude GitHub App off each ruleset's bypass list. In a classic branch protection rule, keep it off the Allow specified actors to bypass required pull requests list" (H6); the same in H7.
- For a session, GitHub applies "your repository's branch protection rules and rulesets to the GitHub access you connected. A rule that access can bypass doesn't block a session's push" (H3; the same sentence for scheduled tasks in H11).
- For credential B the access is the owner's, narrowed by the App. Not found: whether a bypass that belongs to the owner as repository administrator (the administrator role on a ruleset's bypass list, or the default exemption of administrators from a classic branch protection rule, 27 S4) still applies when the owner acts through an App that has only "Administration: Read". 27 also found no sentence on whether an administrator who is not on a ruleset's bypass list is bound by it, and names the mechanical answer: the ruleset's `current_user_can_bypass` field, read with the credential in question.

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

As read, no, in two senses.

- **The proxy does not attach it.** "If you set a token, it passes through to the container unchanged, so your scripts and GitHub's `gh` CLI use it directly." Otherwise both variables hold the placeholder "and the proxy substitutes your real credentials on outbound GitHub requests". "A token you set is an ordinary environment variable, so anyone who uses the environment can read it; the proxy path keeps the credential out of the environment configuration and the session VM" (H2). So with D the token is inside the session, which is what the proxy otherwise prevents.
- **The proxy's own store cannot hold a GitHub token.** Network secrets are the host's way to keep a key outside the session. "The agent proxy never attaches a secret you add to these requests", and the first item of that list is GitHub: "the GitHub proxy authenticates requests to GitHub instead, so you don't need a network secret for it" (H2).

Not stated anywhere read, and decisive for whether D weakens a session:

- Whether, in an environment where `GH_TOKEN` is set, a request that carries **no** token, or a made-up one, still gets the connected credential. In a session where it is not set, it does (O2; 54 O4).
- Whether `git push` uses the set token. The page says only that the git client "uses a scoped credential, which the proxy verifies and swaps for your actual GitHub token" (H2).
- Whether the built-in GitHub tools use it. The page says they authenticate "through the GitHub proxy using whichever method you configured under GitHub authentication options" (H2), which reads as: not the variable.

Requests made with a set token still pass the GitHub proxy: the GraphQL refusal "applies to every request through the proxy regardless of the credentials you supply, so a `GH_TOKEN` you set gets the same 403" (H2).

### 5.3 What a fine-grained token is, on GitHub's account

- It is the owner's. "Personal access tokens are intended to access GitHub resources on behalf of yourself"; both kinds "are tied to the user who generated them" (G8). "A token has the same capabilities ... that the owner of the token has, and is further limited by any scopes or permissions granted to the token" (G10).
- It can be narrow: "limited to access resources owned by a single user or organization", "further limited to only access specific repositories", "granted specific, fine-grained permissions" (G8). The permission each endpoint needs is the same list as for an App (G11): for example "Contents: write" to push, "Pull requests: write" to open a pull request, "Issues: write" to comment or close, "Administration: write" for rulesets and protection, "Workflows: write" for workflow files.
- It is made by the account holder in GitHub's settings, with an expiry the holder chooses; "Tokens always include read-only access to all public repositories" (G8).
- Limits GitHub lists: it cannot "call the Checks API", and cannot be used "to contribute to repositories where the user is an outside or repository collaborator" (G8; 27 Section 3 draws the consequence for a second account).

## 6. Can worker and coordinator sessions be connected with different credentials

| Level | What the pages say | Source |
| :- | :- | :- |
| The claude.ai account | One GitHub connection per account. The `/web-setup` token is stored "with your claude.ai account, and your cloud sessions use it"; if GitHub was connected in the browser, `/web-setup` "replaces that connection for your cloud sessions". No sentence was found that lets two connections exist at once or lets a session choose | H4 |
| The cloud environment | Each session runs in one environment, chosen when it starts. Variables, network secrets and network access are per environment. This is the only documented place where a GitHub token can differ between two sessions of one account, and it is the variable of Section 5 | H2 |
| A session started by another session | The tool's description: a new session "inherits the calling session's environment" unless an `environment_id` is given | H19 |
| A subagent | Runs in the calling session's container. The host's text: "Subagents you start share this container". Seen here: same variables, same proxy | H18, O10 |
| A thread of a project | Uses the environment set in the project's settings; needs the App installed and the connected account's push access. Nothing read gives a thread an identity other than the account holder's. Projects are for Pro, Max and Ultra, by rollout | H2, H10 |
| A self-hosted environment | The deployment supplies git credentials and can "mint a short-lived, least-scoped token per session", or "commit under your own bot identity". Self-hosted environments are "in public beta on Team and Enterprise plans" | H12, H13 |
| Claude Tag | "Claude's GitHub requests always act as the Claude GitHub App"; adding `api.github.com` "as a custom connector with your own token doesn't change it". Team and Enterprise, public beta | H20 |

So, on the pages read, for an individual account: the coordinator and the workers share the account's one GitHub connection. A separate environment for workers can add a token for `gh`; it is not documented to remove the shared connection (Section 5.2).

## 7. Under whose name each credential's acts appear

**Comments, pull requests, closes, merges, labels.** These carry the identity the request authenticated as.

- A: the owner. Seen: every comment, pull request and event on this repository is `getfatday`, with no App recorded (O7).
- B: the owner, with the App shown beside him. "API requests made by an app on behalf of a user will be attributed to that user. For example, if your app posts a comment on behalf of a user, the GitHub UI will show the user's avatar photo along with the app's identicon badge"; the audit and security logs "will list the user as the actor", with the access type given as "GitHub App user-to-server token" (G2, G4). The host says the same of Auto-fix replies: they "are posted using your GitHub account, so they appear under your username, but each reply is labeled as coming from Claude Code" (H1). Not found: whether the REST field `performed_via_github_app` is filled for such a comment.
- C: `claude[bot]` (H15, H20, H21; G7 for the form of the name). 27 (A1) found `performed_via_github_app` on issues and comments.
- D: the owner. Nothing read distinguishes a fine-grained token's acts from the owner's other acts on the tracker; 27 looked for a field naming the token and found none.

**Commits.** GitHub "uses the email address set in your local Git configuration to associate commits pushed from the command line with your account" (G12). The credential that pushes a commit is not shown on it. In an Anthropic-hosted session the settings are `user.name = Claude`, `user.email = noreply@anthropic.com`, with each commit signed "via Anthropic's signing service", "verifiable on GitHub against Anthropic's published SSH signing key" (H12, describing what `--configure-git` copies from Anthropic-hosted sessions; seen in O8). On this repository the 13 commits that sessions made show the login `claude` and are verified, and the 11 merges made on GitHub show the account holder and `web-flow` (O6). GitHub marks a commit as verified when it "has a GPG, SSH, or S/MIME signature that is cryptographically verifiable" (G13). This is so under credential A and, since it does not depend on the credential, should be the same under B and D; that was not seen.

One host sentence does not match what was seen: for scheduled tasks, "Commits and pull requests carry your GitHub user" (H11). Pull requests here do (O7). Commit authorship here does not (O6). The sentence may mean the pusher, or scheduled tasks may differ from other cloud sessions; neither was looked into.

## 8. What this means for the identity ticket (inference, marked as such)

Nothing in this section was read as a sentence. It is drawn from the sections above for issue 53 and decides nothing.

- **None of the documented options gives worker sessions on an individual account a GitHub name of their own.** A, B and D are all the owner. C is not offered to a person's sessions. The tracker would go on showing one login for owner, coordinator and worker.
- **B is the documented way to take administration away from sessions without changing the name.** Disconnecting the `/web-setup` token and connecting in the browser, with the App installed on this repository only, would leave sessions able to push, open pull requests, comment, close and merge, and unable (on GitHub's permission data) to change rulesets, protection, collaborators or the repository. The owner's own browser session on GitHub would keep full rights. Whether a ruleset then binds the session depends on the open point of Section 4.3, and `current_user_can_bypass` read from a session would show it without a write.
- **Under B a session could still weaken a check** by other means the App's set allows: changing or disabling a workflow, creating check runs. 27 Section 4.3 treats what a required check needs.
- **D alone does not reduce what a session can do**, as read. It would matter only if the connected credential were removed as well, and then git pushes and the built-in tools are not documented to work from the variable.
- **Three routes to a different name exist in the pages, each outside "one individual account, cloud sessions":** the Claude Code GitHub Action acting as `claude[bot]` in GitHub Actions; the organization features on Team and Enterprise plans; a self-hosted runner with its own bot identity. A second GitHub account connected to a second claude.ai account is not described in any page read; 27 Section 3 gives GitHub's side of a second account.
- **GitHub's rule on approving one's own pull request still stands in the way of review.** With one login, the author of a session's pull request is the owner, and "Pull request authors cannot approve their own pull requests" (27 R10). B does not change that.

## 9. Looked for and not found

- A sentence saying that a `GH_TOKEN` set in an environment is used for `git push` or by the built-in GitHub tools, or that setting it stops the proxy from attaching the connected credential.
- Any way to give one session, or one environment, its own GitHub credential that stays outside the session. Network secrets exclude GitHub (H2).
- Any documented way for a session that a person starts to act as `claude[bot]` or as another bot identity, on any plan, in an Anthropic-hosted environment.
- The words "user access token", or any statement of the token type, in the host's account of the browser connection.
- The App's permissions as GitHub shows them (`github.com/apps/claude` and `GET /apps/claude` were refused by the proxy, O5), and whether the App is installed on this repository.
- For a person's own session, a list of the GitHub requests Anthropic's service refuses beyond the four of 54, such as H6 gives for PR Steward. In particular nothing on ruleset or protection writes. Issue 69, item 1, is still open on what was read.
- Whether an administrator's bypass carries over to a user access token of an App without "Administration: write" (Section 4.3).
- Whether `performed_via_github_app` is set for an act made with a user access token.
- A procedure for changing from the `/web-setup` connection to the browser connection, and what happens to running sessions when the connection changes.
- Whether one person may hold two claude.ai accounts connected to two GitHub accounts. The host's and GitHub's terms were not read.
- Where an account holder reads which credential a given request used. H3's "All operations in cloud sessions are logged" names no place (54 looked for it too).

## 10. Not read, not verified

- Anything by test. No write was made with any credential; credentials B, C and D were not in use in this session, so everything about them is documentation only.
- GitHub's rendered pages, and the App's public page.
- The parts of each page outside the line ranges in Section 2. In particular H2 after line 380, most of H5, H10, H11 and H12, and the whole of the pages on Code Review, Claude Approvals, GitHub Enterprise Server, data usage, Remote Control, settings and the errors reference beyond the lines named.
- The Claude Tag documentation beyond the one page H20.
- `anthropics/claude-code-action` beyond three files searched by word; its custom GitHub App route was not read.
- GitHub's pages listed at the end of Section 2.2, the REST API description (27 A1 was not reopened), organization and enterprise features, GitHub's terms on machine accounts, and the audit log.
- Whether the host's pages, written for sessions started at claude.ai/code, apply unchanged to this session's surface (54 raised this; O11 shows the allowed hosts differ between two sessions of this effort).
- The pages as they stood on 2026-11-28. 54 reports H2 as naming the Default environment's level "Trusted"; the page served on 2026-11-30 says "Limited" and that "An environment saved as Trusted ... opens as Limited". The two copies were not compared.

## 11. Table

"Documented" means the sources say so; nothing in this table was tested. The repository is public and owned by a personal account (O3).

| Credential | Rights on the repository | Can it change or bypass protection | Name its acts appear under | How it is connected, and by whom |
| :- | :- | :- | :- | :- |
| **A. The owner's GitHub CLI OAuth token** (the connection in use today: O2) | All of the owner's: `admin: true`, scopes `repo`, `workflow`, `delete_repo` and others (O2, O3; 27 Section 3). Reaches every repository the token can, with no App installed (H1, H4). Narrowed only by what the proxy refuses (54) | Change: yes on GitHub's side, since the owner is the administrator (27 Section 3); whether the proxy passes such a write is not known (54; issue 69). Bypass: "A rule that access can bypass doesn't block a session's push" (H3) | The owner's login for comments, pull requests, closes and merges, with no App recorded (O7). Commits: login `claude`, verified, from the session's git settings (O6, O8) | The account holder runs `/web-setup` in the Claude Code CLI; it sends the token `gh auth token` prints; stored with the claude.ai account. Removed at claude.ai/customize/connectors, or revoked on GitHub (H4) |
| **B. The owner's authorization of the Claude GitHub App** (a user access token, on this file's reading of H1 and H4) | What both the owner and the App may do, where the App is installed (G2, G4); public repositories read-only elsewhere (G5, H4). With the App's set (H5): contents, issues, pull requests, workflows, Actions, checks, webhooks read and write; Administration read; statuses read | Change: no. Rulesets, branch protection, collaborators and repository settings need "Administration: write" (G11); the App has "Read" (H5). Bypass: only as far as GitHub lets this access bypass (H3); whether the owner's administrator bypass carries over was not found (Section 4.3) | The owner's login, with the App's badge beside the avatar in GitHub's interface and "GitHub App user-to-server token" in the audit log (G2, G4; H1, H8, H11). Commits: as A, not seen | The account holder authorizes at claude.ai/code and installs the App on the account, choosing repositories (H4, G5). On Team and Enterprise an Owner first turns on the GitHub connector (H4). Replaced by `/web-setup` if that is run later (H4) |
| **C. The Claude GitHub App as itself** (an installation token) | The App's permission set (H5) on the repositories chosen at installation (G5). Not tied to any person's rights (G1, G3) | Change: no, same reason as B. Bypass: only if an administrator adds the App to a ruleset's bypass list or to a protection rule's bypass list (G9); the host says to keep it off (H6, H7). For PR Steward sessions Anthropic's service also refuses approving, and changing protection, rulesets or statuses (H6) | `claude[bot]` (H15, H20, H21; G7) | Not available to a session a person starts, on the pages read. Used by Code Review, PR Steward, Claude Approvals and Claude Tag after an Owner links the GitHub account to a Claude organization (Team and Enterprise: H9, H14), and by the Claude Code GitHub Action in a workflow when no `github_token` is passed (H5) |
| **D. A fine-grained personal access token set as `GH_TOKEN` or `GITHUB_TOKEN` in a cloud environment** | Whatever its maker grants: one resource owner, chosen repositories, chosen permissions, never more than the owner's own rights (G8, G10). Used by `gh` and scripts; not documented as used by `git push` or the built-in tools, and not documented to remove credential A or B from the session (H2; Section 5.2) | Change: only if made with "Administration: write" (G11). Bypass: as the owner would, within its permissions (G10, H3). But the session keeps the connected credential as well, as read (Section 5.2) | The owner's login; nothing on the tracker tells its acts from the owner's (G8; 27 Section 3). Commits: as A, not seen | The account holder makes the token in GitHub's settings (G8) and puts it in the environment's variables at claude.ai; an Owner does so for a shared environment. It is readable by everyone who uses the environment and by the session itself. The proxy does not attach it, and a network secret cannot be used for GitHub (H2) |
| **E. A credential a self-hosted runner supplies** (named for completeness) | Whatever the deployment gives it; it can be minted per session, and can be a bot identity of the deployment's own (H12) | As GitHub applies rules to that credential (H11) | The identity the deployment sets (H12) | The organization's own infrastructure. Public beta, Team and Enterprise plans, off by default (H13). Not read beyond "Configure git" |
