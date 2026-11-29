# What GitHub can hold as a mechanism outside any session

Research for the ticket "What can GitHub hold as a mechanism outside any session, so work can be checked from the tracker alone?" (issue 27 of `getfatday/agent-handbook`, map issue 20). Written 2026-11-29 (UTC) by one worker session.

Status: reading only. Nothing here was tested by changing a setting, creating a ruleset, pushing to `main`, or running a workflow. Every statement about how GitHub behaves is a statement about what GitHub's documentation or API description says, not about behaviour seen. The only things seen are the read-only API answers listed in Section 2.

## 1. Sources and how each was read

All documentation was read as raw source text, fetched with `curl` from `raw.githubusercontent.com`. No page was read through a model-written extract. Raw source means Liquid templates: text inside `{% ifversion ... %}` blocks may or may not show on the published page for github.com. Where a claim sits inside such a block the claim says so. The published pages on `docs.github.com` were not reachable from this session (the proxy refused the host), so the rendered wording was never compared with the source.

Repository `github/docs`, branch `main`. `git ls-remote` gave `6dd875c27b0a1262bb71679e979059c80ff8de72` for `main` during the session; the files were fetched by branch name, not by that commit, so a file could differ from that commit if `main` moved in between.

| Id | File in `github/docs` (prefix `content/` unless shown) | Read |
|---|---|---|
| S1 | `repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets.md` | full |
| S2 | `.../managing-rulesets/available-rules-for-rulesets.md` | full |
| S3 | `.../managing-rulesets/creating-rulesets-for-a-repository.md` | full, but most of its body is includes; of those only R1 to R5 were opened |
| S4 | `.../managing-protected-branches/about-protected-branches.md` | full from the first heading to the end |
| S5 | `repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners.md` | part: front matter and roughly the first 90 non-empty lines (to the middle of the example file). The rest, including any section on protecting the CODEOWNERS file itself, was not read |
| S6 | `repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository.md` | full |
| S7 | `actions/reference/workflows-and-actions/events-that-trigger-workflows.md` | part: the heading list of the whole file, the introduction, and the sections `issue_comment`, `issues` (to its first example), `pull_request` (to "How the merge branch affects your workflow"), `pull_request_target` (to its first example). A word search of the whole file for `sub_issue`, `sub-issue`, `dependenc` |
| S8 | `actions/concepts/security/github_token.md` | full |
| S9 | `actions/tutorials/authenticate-with-github_token.md` | full |
| S10 | `actions/reference/workflows-and-actions/workflow-syntax.md` | part: the `permissions` section only |
| S11 | `repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository.md` | part: heading list, and the section "Setting the permissions of the GITHUB_TOKEN for your repository" with its two subsections |
| S12 | `authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens.md` | part: "About personal access tokens" through "Keeping your personal access tokens secure"; the permissions table searched for seven names |
| S13 | `apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps.md` | part: only the rows for `repo`, `repo:status`, `public_repo`, `admin:repo_hook`, `delete_repo`, `workflow` |
| S14 | `pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks.md` | full |
| S15 | `rest/using-the-rest-api/issue-event-types.md` | part: introduction, heading list, and the entries `assigned`, `closed`, `connected`, `cross-referenced` |
| S16 | `issues/tracking-your-work-with-issues/using-issues/adding-sub-issues.md` | part: roughly the first 30 non-empty lines |
| S17 | `issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies.md` | part: roughly the first 25 non-empty lines |
| S18 | `issues/tracking-your-work-with-issues/using-issues/creating-a-branch-for-an-issue.md` | part: to the start of the first procedure |
| S19 | `issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue.md` | part: only lines matching a search for "default branch", "write permission", "keyword", "manually" |
| S20 | `actions/reference/workflows-and-actions/deployments-and-environments.md` | part: only lines matching a search for plan, availability, reviewers, admin |
| S21 | `apps/creating-github-apps/registering-a-github-app/choosing-permissions-for-a-github-app.md` | part: only lines matching "administration", "least", "minimum" |
| R1 | `data/reusables/gated-features/repo-rules.md`, `.../protected-branches.md`, `.../code-owners.md` | full |
| R2 | `data/reusables/repositories/repo-rules-permissions.md` | full |
| R3 | `data/reusables/repositories/rulesets-bypass-step.md`, `rulesets-branch-tag-bypass-optional-step.md` | full |
| R4 | `data/reusables/repositories/rulesets-about-enforcement-statuses.md`, `rulest-workflows-intro-paragraph.md` | full |
| R5 | `data/reusables/pull_requests/required-reviews-for-prs-summary.md`, `security-changes-mergeability.md`, `data/reusables/repositories/review-policy-overlapping-commits.md` | full |
| R6 | `data/reusables/actions/actions-do-not-trigger-workflows.md`, `branch-requirement.md`, `pull-request-target-permissions-warning.md`, `workflow-triggers-pull-request-activity-types.md` | full |
| R7 | `data/reusables/actions/github-token-available-permissions.md` | part: the first 60 lines (the permission list and the three shorthand forms) |
| R8 | `data/reusables/actions/workflow-permissions-modifying.md`, `workflow-permissions-intro.md`, `workflow-pr-approval-permissions-intro.md` | full |
| R9 | `data/reusables/user-settings/token_access_capabilities.md` | full |
| R10 | `data/reusables/repositories/request-changes-tips.md` | part: one line, found by search |
| D1 | `src/github-apps/data/fpt-2022-11-28/fine-grained-pat-permissions.json` (the data behind the published page "Permissions required for fine-grained personal access tokens") | read by a script that printed the rows for a chosen set of endpoint paths; the rest not read |
| D2 | `src/github-apps/data/fpt-2022-11-28/server-to-server-permissions.json` (same, for GitHub App installation tokens) | read by script for six endpoint paths only |
| D3 | `src/graphql/data/fpt/schema.docs.graphql` | searched for `linkedBranches`, `LinkedBranch`, `closedByPullRequestsReferences`, `closingIssuesReferences`; nothing else read |

Repository `github/rest-api-description`, branch `main` (`git ls-remote`: `d560905bbf50d79e40d6a006ce2e5834cfd86a31`):

| Id | File | Read |
|---|---|---|
| A1 | `descriptions/api.github.com/api.github.com.json` (OpenAPI description, `info.version` 1.1.4) | read by script: schemas `repository-ruleset`, `repository-ruleset-bypass-actor`, `repository-rule` (member names), `repository-rule-pull-request`, `repository-rule-required-status-checks`, `repository-rule-params-status-check-configuration`, `issue`, `issue-comment` (property names and short descriptions); the list of webhook names; the summary and first 700 characters of the description of seven operations; a count of the strings `linked_branch` and `linkedBranch` in the whole file |

Downloaded but not read, so nothing below rests on them: the plans page (`get-started/learning-about-github/githubs-plans.md`), `actions/reference/security/secure-use.md`, `actions/reference/workflows-and-actions/contexts.md`, `managing-rulesets/troubleshooting-rules.md`, `managing-a-branch-protection-rule.md`, `pull-requests/reference/status-checks.md`, `manage-environments.md`, `about-authentication-to-github.md`, `about-creating-github-apps.md`, `webhooks/webhook-events-and-payloads.md`, `approve-runs-from-forks.md`.

## 2. What was seen on this repository (read-only API calls, 2026-11-29 about 00:04 UTC)

| Id | Call | Answer |
|---|---|---|
| O1 | `GET /repos/getfatday/agent-handbook` | `visibility: public`, `owner.type: User`, `default_branch: main`, `allow_auto_merge: false`; `permissions` for the calling token: `admin: true`, `push: true`; `secret_scanning` and `secret_scanning_push_protection`: `enabled` |
| O2 | `GET /user` (response headers) | `X-OAuth-Scopes: delete_repo, gist, project, read:org, repo, workflow`; login `getfatday`; `plan: null` |
| O3 | `GET .../branches/main` and `.../branches/main/protection` | `protected: false`; 404 "Branch not protected" |
| O4 | `GET .../rulesets` and `.../rules/branches/main` | `[]` and `[]` |
| O5 | `GET .../actions/permissions`, `.../actions/permissions/workflow`, `.../collaborators`, `.../environments`, `GET /users/getfatday` | 403 from the session's proxy ("not permitted through this proxy" or "sessions are bound to their configured repositories"), not from GitHub |
| O6 | `GET .../issues/27` and `.../issues/27/timeline` | issue carries `sub_issues_summary`, `issue_dependencies_summary` (`blocking: 1`), `parent_issue_url` (issue 20), `author_association: OWNER`, `performed_via_github_app: null`. Timeline events, all with actor `getfatday`: `labeled`, `parent_issue_added`, `blocking_added`, `cross-referenced`, `assigned` |
| O7 | `GET .../issues/comments?per_page=5` | every comment: user `getfatday`, `author_association: OWNER`, `performed_via_github_app: null` |
| O8 | `GET .../pulls?state=all`; the checked-out branches | PR 1 merged, PR 2 (`add-library-check`) open, both by `getfatday`. `.github/workflows/library-check.yml` exists on branch `add-library-check` only; `origin/main` at `58f0a03` has no `.github` directory |
| O9 | `GET .../codeowners/errors` | 404 |

What O1 to O9 do and do not show. They show that the token this session holds is a token of the owner's own account with admin permission on the repository and the classic scopes `repo` and `workflow`. They show that the session's requests pass through a proxy that refuses some paths. They do not show which write paths that proxy refuses, because no write to a setting was attempted (the ticket forbids it). They do not show the account's plan (`plan: null`; the user endpoint was refused).

One consequence for the map's Notes, seen and not inferred (O8): the line "A check job runs on pull requests" is true only of pull requests whose branch contains the workflow file. On `main` there is no workflow at all yet.

## 3. The finding that governs all the others

GitHub can hold a rule outside any session only against a session whose token cannot administer the repository.

- Creating, changing and deleting a repository ruleset each need the repository permission "Administration: write" (D1: `POST /repos/{owner}/{repo}/rulesets`, `PUT` and `DELETE /repos/{owner}/{repo}/rulesets/{ruleset_id}`). The same holds for branch protection (`PUT` and `DELETE .../branches/{branch}/protection`), for the default workflow token permissions (`PUT .../actions/permissions/workflow`), for collaborators, for environments, and for `PATCH` and `DELETE` on the repository itself (D1). D2 gives "Administration: write" for `POST .../rulesets` for GitHub App tokens as well.
- People "with admin access to a repository" can create, edit and delete its rulesets (R2).
- A token "has the same capabilities ... that the owner of the token has, and is further limited by any scopes or permissions granted to the token" (R9).
- The classic scope `repo` "Grants full access to public and private repositories" (S13, row read alone). S13 as read does not list ruleset or protection changes by name under `repo`; that `repo` on an admin's token reaches them is an inference from "full access" plus R9, not a sentence read.
- This session's token belongs to the repository's single owner, has `repo`, `workflow` and `delete_repo`, and reports `admin: true` (O1, O2).

So, on the documentation's account, the token in this worker session is able to delete any ruleset or protection the owner sets, unless the proxy in front of it refuses the call. Whether the proxy refuses it was not tested. The map rules "Agents ... setting repository protection" out of scope as a matter of who may; this finding is about who can. As things stand the only thing between a worker session and the repository's settings is either the session's own restraint or a proxy whose rules are not written down on the tracker. Neither is a GitHub mechanism.

Three ways GitHub offers to give a session a token that cannot administer, each read in part only:

1. A fine-grained personal access token of the owner, limited to this repository, with chosen permissions (for example Contents, Issues, Pull requests write) and without Administration and without Workflows (S12: each fine-grained token "is granted specific, fine-grained permissions" and "can be further limited to only access specific repositories"). Such a token still acts as the owner: its comments, commits and pull requests carry the owner's login. Whether GitHub records which token made a change, in a field a workflow can read, was looked for in the `issue` and `issue-comment` schemas (A1) and not found: the only origin field is `performed_via_github_app`.
2. A second account added as collaborator. On a repository owned by a personal account a collaborator can push, open, merge and close pull requests, submit reviews "that affect the mergeability", and edit issues, labels and comments, and none of the owner-only actions (S6). S6 does not list rulesets or branch protection in either table; that a collaborator cannot change them rests on R2 (admin access needed) plus the single-owner statement in S6. A limit read in S12: fine-grained tokens do not support "contribute to repositories where the user is an outside or repository collaborator", so such an account would need a classic token, which is not limited to one repository.
3. A GitHub App installed on the repository. Apps "don't have any permissions by default"; the permissions chosen at registration decide what it can do (S21, one line read). Its writes are marked: `performed_via_github_app` is a field on issues and comments (A1), and it was `null` on everything seen here (O6, O7).

Not established: which of the three the worker hosts in use can accept. That belongs to the host ticket.

## 4. Feature by feature

Each entry: what it can enforce; who can change it; whether a session's token can bypass it; whether it is available here. "Here" means a public repository owned by a personal account whose plan could not be read (O1, O2).

### 4.1 Rulesets (branch and tag)

Enforces. Rules read in S2: restrict creations, updates and deletions to actors with bypass permission; require linear history; require merge queue; require deployments to succeed; require signed commits; require a pull request before merging, with these options: a number of approving reviews, dismiss stale approvals on new commits, require review from code owners, restrict who can dismiss reviews, require approval of the most recent push by someone other than the pusher, require conversation resolution, restrict merge method; require status checks to pass, with an optional expected source app per check; block force pushes; require code scanning results. S2 states that "Require a pull request before merging" by itself means the change "must be associated with a pull request", which "doesn't necessarily have to be approved". Several rulesets layer and "the most restrictive version of the rule applies"; they also layer with branch protection rules (S1).

Not available on this repository:
- "Require workflows to pass before merging": "Ruleset workflows can be configured at the organization or enterprise level" (R4). This is the one rule that would run a workflow file a pull request cannot edit.
- "Required reviewers" (review by named teams for file patterns): "not available on user-owned repositories as they do not contain teams" (S2, inside an `ifversion` block).
- Metadata restrictions (commit message, author email, branch name patterns): "Organizations on a GitHub Enterprise plan" (S2, inside an `ifversion` block).
- Push rulesets (restrict file paths, file size, extensions): "for private or internal repositories" (S3), on the Team plan (R1).
- The "Evaluate" enforcement status sits inside an enterprise `ifversion` block (R4); as read, a repository here has Active and Disabled only.

Who can change it. Admin access to the repository (R2). On a personal-account repository that is the single owner (S6). Through the API, "Administration: write" (D1).

Bypass. A ruleset has a bypass list. Eligible: repository admins, the write or maintain role, teams, GitHub Apps, Dependabot (R3); the API's actor types are `Integration`, `OrganizationAdmin`, `RepositoryRole`, `Team`, `DeployKey`, `User`, with modes `always`, `pull_request`, `exempt` (A1). With "For pull requests only" the actor "is now required to open a pull request" and "can then choose to bypass any branch protections and merge that pull request" (R3). Looked for and not found in what was read: a sentence saying whether a repository admin who is not on a ruleset's bypass list is bound by it. The rule texts say "only users with bypass permissions can ..." (S2), which reads as yes, but no sentence says so of admins by name. A mechanical answer exists instead: the ruleset object returns `current_user_can_bypass` (`always`, `pull_requests_only`, `never`, `exempt`) for the calling token (A1).

A session's token: one without Administration cannot edit or delete the ruleset (D1) and is bound by it unless its identity is on the bypass list. One with admin can remove it (Section 3).

Available here: yes. "Rulesets are available in public repositories with GitHub Free" (R1). "Anyone with read access to a repository can view the repository's rulesets" (R2), and `GET .../rulesets` needs only "Metadata: read" (D1), so any session or workflow can check that the rule is still there. `GET .../rules/branches/{branch}` returns "all active rules that apply to the specified branch" and leaves out disabled rulesets (A1).

### 4.2 Branch protection rules (the older feature)

Enforces. The settings listed in S4: required pull request reviews (same options as above), required status checks, conversation resolution, signed commits, linear history, merge queue, deployments, lock branch, "Do not allow bypassing the above settings", restrict who can push, force pushes, deletions.

Who can change it. Repository admins (R5 names "Repository administrators"; D1 gives "Administration: write" for the API).

Bypass. "By default, the restrictions of a branch protection rule don't apply to people with admin permissions to the repository"; the setting "Do not allow bypassing the above settings" applies them to admins too (S4). S6 lists as an owner action: "Merge a pull request on a protected branch, even if there are no approving reviews". "Actors may only be added to bypass lists when the repository belongs to an organization" (S4). "Restrict who can push to matching branches" is for organization-owned repositories (S4, inside an `ifversion fpt or ghec` block), and "People and apps with admin permissions to a repository are always able to push to a protected branch" under that setting (S4).

A session's token: as 4.1.

Available here: yes, "in public repositories with GitHub Free" (R1). Only one branch protection rule applies to a branch at a time (S1, S4).

Between 4.1 and 4.2 the documentation read gives no reason to prefer the older feature; rulesets are readable by anyone with read access and report `current_user_can_bypass`. GitHub publishes prebuilt rulesets at `github/ruleset-recipes` (named in S3; not opened). That is the existing solution to look at before writing one (ARA-004).

### 4.3 Required status checks

Enforces. Named checks must pass on the latest commit before merge; "Successful check statuses are `success`, `skipped`, and `neutral`" (S14, S4).

Limits read, each of which is a way for a required check to pass without checking anything, or to block for no reason:

- "Any person or integration with write permissions to a repository can set the state of any status check in the repository" (S2, S4). The API says "Users with push access in a repository can create commit statuses for a given SHA" (A1), and it needs "Commit statuses: write" on a fine-grained token (D1). The answer GitHub gives: select an app as "the expected source"; then "If the status is set by any other person or integration, merging won't be allowed" (S2). In the API that is `integration_id` on each required check (A1). Check runs, as opposed to commit statuses, can be created only by a GitHub App (A1: "OAuth apps and authenticated users are not able to create a check suite"), and S12 lists "call the Checks API" among things a fine-grained token cannot do.
- A `pull_request` workflow runs on the pull request's merge commit: `GITHUB_SHA` is "the SHA of the merge commit on the merge branch" and `actions/checkout` "checks out the merge branch" (S7). So the scripts the check runs (`tools/chk.py` in the workflow seen in O8) are the pull request's own copy. Read: the code checked out is the pull request's. Inferred, not read as a sentence: the workflow file used is also the pull request's copy. S7 supports the inference by contrast, saying `pull_request_target` "runs in the context of the default branch of the base repository, rather than in the context of the merge commit, as the `pull_request` event does". Either way, the author of a pull request can change what the required check does in the same pull request.
- "A job is skipped by a conditional | The job reports 'Success'" (S14).
- A workflow skipped by path or branch filtering leaves its checks "Pending" and blocks merging (S14).
- "A required status check must have completed successfully in the chosen repository during the past seven days" before it can be selected (S14).
- "Pull requests that are up-to-date and pass required status checks can be merged locally and pushed to the protected branch ... without running status checks on the merge commit itself" (S14).
- Only checks from workflow runs triggered by `push`, `pull_request`, `pull_request_review`, `pull_request_target`, `deployment`, `deployment_status` count toward a required check in a branch ruleset (S14). A check from an `issues` or `issue_comment` workflow therefore cannot be a required check on a pull request.

Who can change which checks are required: whoever can change the ruleset or protection rule (4.1, 4.2).

A session's token. With write access it can post a commit status of any name (unless an expected source is set), and it can edit the checked scripts in its own pull request. Editing the workflow file needs more: the classic scope `workflow` (S13) or the fine-grained permission "Workflows: write" (D1), with one stated exception: "Workflow files can be committed without this scope if the same file (with both the same path and contents) exists on another branch in the same repository" (S13). This session's token has `workflow` (O2).

What closes the gap on a personal-account repository, from what was read: (a) a check whose workflow and scripts come from the default branch (`pull_request_target`, which S7 and R6 warn must not run code from the pull request), treating the pull request's files as data; (b) required code-owner review on the paths `.github/` and `tools/` (4.4); (c) a session token without Workflows permission. None was tested. Organization-level required workflows would be the direct answer and are not available here (4.1).

Available here: yes, as part of 4.1 or 4.2.

### 4.4 Code-owner review, and review in general

Enforces. With "require review from code owners", a pull request that changes a path with a code owner "must be approved by that code owner before the pull request can be merged" (S2). The `CODEOWNERS` file is read from the base branch of the pull request (S5), so a pull request cannot loosen the rule that applies to itself by editing the file. Approval by any one listed owner is enough (S2).

Who can change it. "People with write permissions for the repository can create or edit the CODEOWNERS file"; admins turn the requirement on (S5 front matter). So the file is itself only as protected as the branch it sits on.

Limits that decide whether it means anything here:
- "Pull request authors cannot approve their own pull requests" (R10, one line read).
- Every pull request and comment on this repository so far is by `getfatday` (O7, O8), the same account the sessions' token belongs to. If sessions open pull requests as the owner, the owner cannot give the approving review, and a rule requiring one approval can be met only by a second identity or passed by a bypass. Under branch protection the owner can merge "even if there are no approving reviews" (S6). So with one identity, a review rule records nothing about who looked.
- With a second identity for sessions, the roles reverse usefully: the session's account authors, the owner approves. But any collaborator can also "Submit a review on a pull request that affects the mergeability" (S6), so two session identities could approve each other. "Require approval of the most recent reviewable push" by "someone other than the person who pushed it" (S2, S4) narrows that and does not close it.
- The workflow token: "By default, when you create a new repository in your personal account, workflows are not allowed to create or approve pull requests" (S11). The current value of that setting on this repository could not be read (O5).

A session's token: cannot approve its own identity's pull request (R10); can dismiss a blocking review if it has write access ("anyone with write permissions for the repository can dismiss the blocking review", S2) unless dismissal is restricted.

Available here: code owners "in public repositories with GitHub Free" (R1). No `CODEOWNERS` file was found by the API (O9: 404, which may mean no file or may mean something else; not followed up).

### 4.5 Token permissions

For a session's own token: Section 3.

For the token a workflow gets (`GITHUB_TOKEN`):
- It is an installation token of the GitHub Actions app, made per job, limited "to the repository that contains your workflow" (S8).
- Its possible permissions are a fixed list: actions, attestations, checks, contents, deployments, id-token, issues, discussions, packages, pages, pull-requests, security-events, statuses, and a few newer ones (R7). There is no administration permission in that list, so, on the documentation read, a workflow's own token cannot change rulesets, protection or settings. This is an absence in a list of which the first 60 lines were read, not a sentence.
- "By default, when you create a new repository in your personal account, `GITHUB_TOKEN` only has read access for the `contents` and `packages` scopes" (S11). A workflow raises it with its `permissions` key; "Anyone with write access to a repository can modify the permissions granted to the `GITHUB_TOKEN` ... by editing the `permissions` key in the workflow file" (R8).
- Events caused by `GITHUB_TOKEN` "will not create a new workflow run", except `workflow_dispatch` and `repository_dispatch`, and except pull request `opened`, `synchronize`, `reopened`, which create runs "in an approval-required state" (R6; the pull-request exception sits inside an `ifversion` block).

Who can change the repository default: Administration (D1). Whether a session can change what a given workflow's token may do: yes, by editing the workflow file, if it can get that edit onto the branch the workflow runs from (4.6).

### 4.6 Workflows triggered by issue and pull-request events

What can trigger. `issues` with activity types opened, edited, deleted, transferred, pinned, unpinned, closed, reopened, assigned, unassigned, labeled, unlabeled, locked, unlocked, milestoned, demilestoned, typed, untyped (more inside `ifversion` blocks). `issue_comment` with created, edited, deleted. `pull_request` and `pull_request_target` with the list in R6 (S7).

Which copy of the workflow runs. For `issues` and `issue_comment`: "This event will only trigger a workflow run if the workflow file exists on the default branch" (R6), and `GITHUB_SHA` is "Last commit on default branch" (S7). So a workflow that judges tickets is the copy on `main`, and a session can alter it only by changing `main`. With `main` under a ruleset that requires a pull request and the owner's merge, that workflow is outside any session that lacks admin. Without protection on `main` (the present state, O3 and O4) any session with push access can rewrite it.

What does not trigger. "Not all webhook events trigger workflows" (S7). The webhooks `sub_issues` (parent or sub-issue added or removed) and `issue_dependencies` (blocked-by or blocking added or removed) exist (A1 webhook list), and neither name appears anywhere in S7 (whole-file search). So, as read, adding or removing a sub-issue or a blocking link does not start a workflow. A workflow started by something else can still read both relationships (4.7, 4.8).

Other ways to turn a workflow off, besides editing it: `PUT .../actions/workflows/{workflow_id}/disable` needs "Actions: write" (D1, D2). Whether the classic `repo` scope covers it was not read as a sentence (inference as in Section 3). So a session token should lack Actions write as well.

A consequence of the `GITHUB_TOKEN` rule in 4.5: a ticket closed or commented on by a workflow using `GITHUB_TOKEN` does not start the ticket-checking workflow. A ticket closed by a session using a personal token does.

What such a workflow could do with `issues: write`: comment, label, reopen (`PATCH .../issues/{issue_number}` needs "Issues: write", D1). Not found in anything read: a GitHub setting that stops a holder of write access from closing an issue, removing a label, or editing or deleting a comment. S6 gives collaborators "Create, edit, and delete comments on ... issues" and "Create, assign, close, and re-open issues". Issue locking exists (D1: `PUT .../issues/{issue_number}/lock`, "Issues: write") and was not looked into. So on the tracker GitHub offers detection and reversal after the fact (a workflow that reopens), and for prevention only the choice of what the session's token may do.

Available here: GitHub Actions on a public repository. Minutes, limits and plan terms were not read.

### 4.7 Sub-issues and dependencies

What they are. Sub-issues: a parent and child relationship, with a stated limit on sub-issues per parent and eight levels of nesting (S16). Dependencies: "blocked by" and "blocking" between issues (S17).

What they enforce. Nothing was found, in the parts read, saying that either relationship prevents any action: no sentence that a blocked issue cannot be closed, assigned or worked on. S17 says blocked issues "are marked with a 'Blocked' icon". They are records, not gates, as far as was read.

Who can change them. Adding or removing needs "Issues: write" (D1: `POST .../sub_issues`, `DELETE .../sub_issue`, `POST .../dependencies/blocked_by`). Reading needs "Issues: read".

A session's token: with Issues write it can add and remove both. Changes leave timeline events with the actor's login (seen: `parent_issue_added`, `blocking_added` in O6). Those two event names are not in the list of event types in S15 (heading list read), so their shape is known here only from the one timeline seen.

Available here: yes, both are in use on this repository (O6). Plan terms not read.

### 4.8 Which fields of an issue a workflow can check

Two ways in: the event payload (`github.event.issue...`, used in the examples in S7), and REST calls made with the workflow's token.

| Field | Where | Source | What it can and cannot tell |
|---|---|---|---|
| State and reason | `state` (`open`, `closed`), `state_reason` (`completed`, `reopened`, `not_planned`, `duplicate`), `closed_at`, `closed_by` | A1 `issue` | Who closed it by login. With one shared account, not which session, and not owner versus session (O7) |
| Closing event | timeline or events API, event `closed`; "When the `commit_id` is present, it identifies the commit that closed the issue" | S15 | Whether it was closed by hand or by a commit or merge. Closing by keyword works only for pull requests into the default branch (S19) |
| Labels | `labels` on the issue; `labeled` and `unlabeled` events with actor | A1, S15 heading list | Present labels and who set them, by login |
| Assignee | `assignee`, `assignees`; `assigned` and `unassigned` events | A1, S15 | The claim, and when it was made relative to other events (seen in O6) |
| Comments | `GET .../issues/{issue_number}/comments`: `body`, `user`, `created_at`, `updated_at`, `author_association`, `performed_via_github_app` | A1 `issue-comment`, D1 | Text can be tested for a link, a section heading, a commit SHA. `updated_at` later than `created_at` shows an edit; the earlier text is not in this schema. A deleted comment is absent; the `issue_comment` `deleted` activity (S7) is the only trace, at the time it happens |
| Parent and sub-issues | `parent_issue_url`, `sub_issues_summary` (`total`, `completed`, `percent_completed`) on the issue; `GET .../sub_issues` | A1, D1, O6 | Whether the ticket is a child of the map |
| Dependencies | `issue_dependencies_summary` (`blocked_by`, `blocking`, totals); `GET .../dependencies/blocked_by` | A1, D1, O6 | Whether it was unblocked when work began, by comparing event times |
| Linked pull request | timeline events `connected`, `cross-referenced` (with `source.issue.pull_request` when the source is a pull request) | S15 | That a pull request refers to the ticket |
| Linked branch | Not in REST: the strings `linked_branch` and `linkedBranch` occur 0 times in A1. GraphQL has `Issue.linkedBranches` returning `LinkedBranch { ref }` (D3) | A1, D3 | Reachable from a workflow only through GraphQL. The feature is "in public preview" (S18). A branch a session merely pushes and names in a comment is not a linked branch; when a pull request is opened from a linked branch "the connection with that branch is removed" (S18). For this map, where research branches get no pull request, a link in the comment text checked against the branch's existence by REST is the simpler test. That is a suggestion, not something read |
| Who or what wrote | `user.login`, `author_association`, `performed_via_github_app` | A1 | Distinguishes a GitHub App from a person. Does not distinguish two tokens of the same account |

What a workflow cannot check from the tracker: whether the claim in a comment is true. It can check that the evidence named in "Resolved when" is present in a checkable form (a link that resolves to a file at a commit on a branch that exists, a table at the end of that file, the assignment event earlier than the first comment, the closing actor). Whether a `Resolved when` section can be written so that every line of it is of that kind is a question for the ticket on what a resolution must show.

### 4.9 Features met along the way, not asked about

- Environments with required reviewers: a workflow job that names an environment waits for one of up to six named reviewers; on Free, Pro and Team plans "required reviewers are only available for public repositories", which this is (S20, lines found by search only). "By default, administrators can bypass the protection rules" (S20). This could hold "who may publish the public copy". Changing an environment needs Administration (D1).
- Secret scanning push protection is on (O1). Nothing was read about it.
- Rulesets can also "prevent people from renaming repositories" (S3) and have a `repository` target (A1). Not followed.

## 5. Looked for and not found

- A sentence stating whether a repository admin who is not on a ruleset's bypass list is bound by the ruleset (4.1).
- Any way, on a repository owned by a personal account, to make a rule that the owner's own token cannot remove. Everything read ties rule changes to admin access, and the owner always has it. An organization would separate "owner of the rules" from "account that works", and S6 itself opens by advising a transfer to an organization for "more granular access"; what an organization on the Free plan adds was not read.
- A workflow trigger for sub-issue or dependency changes (4.6).
- A setting that stops a write-access holder from closing an issue, removing a label, or editing or deleting comments (4.6).
- A field recording which token, among several of one account, made a change (Section 3).
- The linked branch of an issue in the REST API (4.8).
- The plan of the account `getfatday` (O2, O5).
- A statement that `pull_request` uses the workflow file from the pull request's merge commit, in those words (4.3).

## 6. Not read

- Everything listed at the end of Section 1 as downloaded but not read.
- The published, rendered pages. Version-gated text was read as source and may not match what github.com shows.
- The GitHub Terms or plan pages for limits on Actions or on machine accounts.
- Audit log, repository webhooks to an outside service, deploy keys, merge queue, tag rules, signed commits in any depth, issue locking, Projects, issue types and issue fields.
- GraphQL beyond four name searches.
- The proxy's rules. The documentation link in its error messages was not opened.
- `github/ruleset-recipes`.

## 7. Table: rule wanted, feature that can hold it, who can change it, can a session's token bypass it

"Session token A" means a token with write access but without Administration, Workflows and Actions write (a fine-grained token, a collaborator account, or an App, Section 3). "Session token B" means a token like the one this session holds: the owner's, with `repo` and `workflow` and admin on the repository (O1, O2). Every "no" below is the documentation's account and was not tested. For token B every row has the same answer, because it can remove the feature itself, subject to a proxy whose rules were not tested.

| Rule wanted | Feature that can hold it | Who can change it | Can a session's token bypass it |
|---|---|---|---|
| No direct push to `main`; every change arrives by pull request | Ruleset on `main`: "Require a pull request before merging" (S2). Available here (R1) | Repository admin: here the owner (R2, S6); API "Administration: write" (D1) | A: no, unless its identity is on the bypass list. B: yes, it can delete or disable the ruleset |
| `main` cannot be force-pushed or deleted | Ruleset: "Block force pushes", "Restrict deletions" (S2) | Same | A: no. B: yes |
| The library check must pass before merge | Ruleset: "Require status checks to pass", with the expected source set to the GitHub Actions app (S2, A1 `integration_id`) | Same for the rule. The check's content: anyone who can change the files it runs | A: cannot post a counterfeit status if a source is set (S2), but can change `tools/chk.py` in its own pull request, and the workflow file too if it has Workflows permission (4.3). So: yes, in part, until the checked code comes from `main`. B: yes |
| The check's own code cannot be changed by the pull request it judges | Not available as one feature here: required workflows are organization-level (R4). Nearest: `pull_request_target` running `main`'s copy (S7), plus code-owner review on `.github/` and `tools/` (S2, S5), plus a session token without Workflows permission (S13, D1) | The workflow and `CODEOWNERS` on `main`: whoever can merge to `main` | A: no, if all three are in place (untested combination). B: yes |
| Only the owner merges | No rule says "only this person merges" on a personal repository: push restrictions are for organizations (S4). Nearest: required approving review plus code-owner review naming the owner, with sessions on a different identity (S2, S5, R10) | Ruleset: admin. `CODEOWNERS`: anyone with write, through whatever protects `main` (S5) | A: cannot approve its own pull request (R10), so no, provided no second session identity can approve and the workflow token may not approve (S11 default). With sessions on the owner's own identity the rule cannot work at all (4.4). B: yes |
| A reviewer other than the writer has approved | Ruleset: required approvals, "Require approval of the most recent reviewable push", "Dismiss stale pull request approvals" (S2) | Admin | A: not alone. Two session identities can approve each other (S6). GitHub checks that the accounts differ, not that the reviewers are independent. B: yes |
| No session can change the rules themselves | Token permissions: a session token without Administration (D1, R9). GitHub holds this only if the owner issues such a token; nothing on the repository can demand it | The owner, when issuing the token or installing the App | A: no, by construction. B: this row is not met today (O1, O2) |
| No session can edit or disable a workflow | Token without Workflows and without Actions write (S13, D1); ruleset on `main` so the default-branch copy changes only by pull request | Owner (token); admin (ruleset) | A: no for workflows that run from `main` (`issues`, `issue_comment`, `pull_request_target`; R6, S7). For `pull_request` workflows see the check rows above. B: yes |
| A workflow's token cannot change settings or approve pull requests | `GITHUB_TOKEN` has no administration permission (R7, absence in a list); "Allow GitHub Actions to create and approve pull requests" is off by default on personal repositories (S11) | Setting: Administration (D1). Per-workflow permissions: anyone who can edit the workflow file (R8) | A: can raise a workflow's `contents`, `issues` and similar permissions if it can edit the workflow, never to administration. B: yes for the setting |
| A ticket is closed only with its evidence on it | No preventing feature found (Section 5). Detecting: a workflow on `issues: closed` and `issue_comment`, run from `main`, that reads the fields in 4.8 and reopens or labels (S7, A1, D1) | The workflow file on `main` | A: can close the ticket (S6), cannot stop the workflow from running or reopening it; can also edit or delete comments afterwards (S6), which the workflow sees only as `edited` or `deleted` events at the time. Closure by a workflow's own `GITHUB_TOKEN` does not trigger it (R6). B: yes |
| A ticket is claimed (assigned) before work, and was unblocked | Recorded, not enforced: `assigned` event time, `issue_dependencies_summary`, blocked-by list (A1, O6, S15). No gate found (4.7) | Anyone with "Issues: write" can add or remove assignees and dependencies (D1) | A: yes, it can rewrite both; the timeline keeps the events with times and login (O6). B: yes |
| A ticket stays a child of the map | Recorded, not enforced: `parent_issue_url`, sub-issue list (A1, D1). No workflow trigger for the change (4.6) | Anyone with "Issues: write" (D1) | A: yes; a scheduled or event-driven workflow can notice afterwards. B: yes |
| It is known whether a session or the owner wrote a comment or closed a ticket | Only by identity: a separate account's `user.login`, or an App's `performed_via_github_app` (A1). Not available while sessions use the owner's token (O7) | The owner, by choosing how sessions authenticate | Not a bypass question. Today: indistinguishable (O6, O7) |
| The public copy is published only on a person's approval | Environment with required reviewers on the publishing job; available for public repositories on Free (S20, found by search only) | Administration (D1). "By default, administrators can bypass" (S20) | A: no, as read. B: yes |
| Anyone can verify the rules are still in force | `GET .../rulesets` and `GET .../rules/branches/main` need only "Metadata: read" (D1, A1); `current_user_can_bypass` per ruleset (A1) | Not applicable | Not applicable. A workflow or the coordinator can run this check; today both calls return `[]` (O4) |
