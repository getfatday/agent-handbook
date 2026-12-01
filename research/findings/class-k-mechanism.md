# Class K: a mechanism that merges it with no person before it, under the owner's GitHub App

Work for issue 51 of `getfatday/agent-handbook`, by the brief at https://github.com/getfatday/agent-handbook/issues/51#issuecomment-7311986516. Written 2026-12-01 (UTC) by one worker session, on the branch `research/class-k-mechanism` made from `main` at `dc7cc70`. The session reports its model as Claude Opus 5.5 (`claude-opus-5-5`). A research branch: no pull request, not to be merged.

**Marks.** [read]: a sentence or field read in this session, from the source named. [inferred]: this session's reasoning, not tested. [tested]: run and seen. Nothing in this file is [tested]. Nothing here has been run on a real system. No App, setting, ruleset, environment, secret or workflow was made or changed.

**Sources** (each read in this session, 2026-12-01):

- R1: ruleset 28410161, by `GET /repos/getfatday/agent-handbook/rulesets/28410161`.
- R2: `.github/workflows/library-check.yml` and `.github/CODEOWNERS` at `dc7cc70`.
- R3: `research/findings/narrow-merge-class.md` at `068a404`, Sections 1, 4 and 7 only.
- R4: the relay on issue 53 (comment 7311974510), its question (comment 7311504541), and the judgment of lane C (issue 56, comment 7304107379).
- G1: GitHub Docs, "About protected branches". G2: "Available rules for rulesets". G3: "Events that trigger workflows". G4: "Secure use reference". G5: "Deployments and environments". G6: "GITHUB_TOKEN". G7: "Automatically merging a pull request". G8: "Generating an installation access token for a GitHub App". G9: "Registering a GitHub App". G10: "Installing your own GitHub App". G11: "Managing private keys for GitHub Apps". Each read as the article body served by `docs.github.com/api/article/body`.
- P1: the README of `actions/create-github-app-token` (branch `main`). P2: the README of `chdsbd/kodiak` (`master`). P3: the README of `palantir/bulldozer` (`develop`).
- H1: the host's documentation, topics "environment.secrets", "environment.network" and "github.access", and the descriptions of the host's tools `request_credential`, `get_environment` and `create_environment`.

**Not read:** Mergify's documentation (R3 Section 4, row 7 is used in its place); Kodiak's documentation beyond its README; the REST reference for "Merge a pull request" and for commit statuses (R3 cites the first as G12); GitHub's page "Securely using pull_request_target"; usage counts of any project (`gh api` on other repositories is refused here, so stars and installs were not read).

## 1. What exists and is tested (ARA-004)

"Under (a)" below means: the App exists, and sessions may still act as `getfatday`, as the relay on issue 53 leaves open (R4).

| Means | What it does | Use and testing | What it holds | What can forge or pass it under (a) |
| :- | :- | :- | :- | :- |
| 1. GitHub auto-merge | "Auto-merge merges a pull request automatically after all required reviews and status checks pass." "People with write permissions to a repository can enable auto-merge for a pull request." "Auto-merge is disabled if someone without write permissions pushes new changes to the head branch or switches the base branch." (G7) [read] | A GitHub feature. Usage not read. | The wait for required checks. No choice of which pull requests: whoever has write access enables it. [read] | Any session with write access enables it on any pull request. A push by someone with write access does not disable it [read, G7], so a moved head stays enabled; it then waits only for the required checks at the new head [inferred]. Not on here: `allow_auto_merge: false` (R3, K1). By R3, REST has no operation that enables it for one pull request [read, R3]. |
| 2. Required status checks pinned to one source | G1: "Any person or integration with write permissions to a repository can set the state of any status check in the repository, but in some cases you may only want to accept a status check from a specific GitHub App. When you add a required status check, you can select an app that has recently set this check as the expected source of status updates. If the status is set by any other person or integration, merging won't be allowed." [read]. In a ruleset the source is the field `integration_id`; R1 has `{"context":"check","integration_id":15368}` [read]. G2 says nothing of the source [read]. | A GitHub feature, used here today for `check`. That a ruleset applies the source as G1 says for branch protection: [inferred]. | A signal that only the named App can set. A status is set on one commit [inferred, from the commit status API's path `/statuses/{sha}`, not read this session], so a status at an earlier commit does not count for a new head [inferred]. | Whoever holds the App's key or a token made from it. The owner, and any session acting as `getfatday`, can change or remove the rule (R1: `bypass_actors` empty, but an admin edits rulesets) [inferred]. Today's source 15368 is GitHub Actions: any workflow can set a status from it, including one a session writes on a pull request branch, so pinning to Actions does not hold against a session [inferred]. |
| 3. A workflow on `pull_request_target` (or `issue_comment`, `workflow_run`) | Runs the default branch's copy: for these events `GITHUB_REF` is "Default branch" (G3, the tables) [read]. "Running untrusted code on the `pull_request_target` trigger may lead to security vulnerabilities. These vulnerabilities include cache poisoning and granting unintended access to write privileges or secrets." (G3). G4: workflows on these triggers "must not explicitly check out untrusted code"; untrusted input goes into "an intermediate environment variable", not an expression in a script [read]. | GitHub Actions is used and tested widely [inferred]. The selection code would be new and untested [inferred]. | Selection by code from `main`, which the pull request it judges cannot change [inferred, from G3]. | Known hazards: checking out the head ("pwn request"), script injection from titles, branch names or comment text, a poisoned cache (G4) [read]. A session acting as `getfatday` can disable the workflow, or merge a change to it, since the code owner rule does not bind that account (R4, lane C) [inferred]. |
| 4. `actions/create-github-app-token` | Makes an installation token in a workflow from an App's ID and private key; "the token is revoked in the `post` step of the action, which means it cannot be passed to another job"; inputs `permission-*` narrow it; "An installation access token expires after 1 hour." (P1) [read] | Kept in GitHub's own `actions` organization, with a test workflow (P1's badge) [read]. Usage not read. | The key stays in the workflow's secret; the token lives one job [read, P1]. | Whoever can run a job that reads the secret: see Section 4 on the environment [inferred]. |
| 5. Mergify | By R3 Section 4, row 7: conditions on `added-files`, `modified-files`, `removed-files` [read, R3]. Not read again. | A commercial hosted App. Usage not read. | The selection class K needs [read, R3]. | Adds a party with write access and the merge. Its own config location and trust model not read. |
| 6. Kodiak | "Add the `automerge` label to auto merge once CI and Approvals pass." Hosted on the Marketplace or self-hosted (P2) [read] | Usage not read. | Its README names no condition on paths [read, P2]; its docs were not read. | A label, which any session with write access can add [inferred]. |
| 7. bulldozer (Palantir) | "automatically merges pull requests (PRs) when (and only when) all required status checks are successful and required reviews are provided." Triggers on labels, comments or branches. Config is "read from the most recent commit on the _target_ branch". It runs as a server you deploy (P3) [read] | Usage not read. | Config from the base, not the pull request [read, P3]. No condition on paths found in its README [read, P3]. | A label or comment, which any session can add [inferred]. Needs a server this repository does not have [read, P3: "Deploy the Bulldozer server"]. |
| 8. Merge queue; push rulesets; "Require workflows to pass" | Not available to a public repository of a personal account (R3 Section 4, rows 2 to 4) [read, R3]. | | | |

**Result [inferred].** COMPOSE, as R3 found: the merge from GitHub (the merge call with `sha`), signals from item 2 with the owner's App as source, the App token from item 4, and the selection in a workflow of item 3 that runs `main`'s copy and checks out nothing. Items 5 to 7 add a third party or a server and do not solve lines 2 and 3; none is chosen.

## 2. Lines 2 and 3 by mechanism

**What a mechanism can hold [inferred].** That the reading and the verdict name the head commit, and that a later commit has neither. Two required statuses, `gate/reading` and `gate/verdict`, each pinned in the ruleset to the owner's App, do that: GitHub refuses the merge while either is missing at the head (G1), and only the App sets them (G1).

**How they are set [inferred].** The reader posts on the pull request a comment whose first line is `READY <40-hex sha>`. The directing session posts `VERDICT ready <40-hex sha>`. A workflow on `issue_comment` (types `created` only, so an edit does nothing), from `main`'s copy (G3), makes an App token and sets the status at that sha only if all hold:

1. The comment is on a pull request into `main` from this repository (not a fork).
2. Its author is `getfatday` (`author_association` `OWNER`). The repository is public, so anyone can comment.
3. The sha in the comment equals the pull request's head now. An older reading names an older sha, and is refused.
4. For `gate/verdict` only: `check` (source 15368) and `gate/reading` are already success at that sha.

A push after the reading moves the head; the new head has neither status, so the merge is refused until both are posted again at it [inferred].

**What no mechanism here holds [inferred].** Who posted. Every session posts as `getfatday` (R4). So the writer, the reader and the directing session can each post either line; the model of the reader is reported by the session, and GitHub records nothing of it. Lines 2 and 3 stay held by instruction for "who"; they become held by mechanism for "at which commit".

**Who could set or forge each signal [inferred]:**

- Any session acting as `getfatday`: posts the comment, so sets either status at the head. Can also disable the workflow, edit the ruleset, or overwrite the secret.
- Any other GitHub user: refused by condition 2.
- A workflow on a pull request branch: cannot set an App-sourced status, since it has no access to the key (Section 4), and a status from `GITHUB_TOKEN` has source 15368, which the ruleset refuses for these two contexts.
- The owner: everything above.

**A stronger "who", and why it is not recommended now [inferred].** Separate Apps for reader and director, each token held only in that role's environment, with the status set directly by the session. On this host a token reaches a session only as an environment variable in the environment's settings (R4, from the findings file of issue 70), and the App token "will expire after 1 hour" (G8). A running session "keeps the values it last read until its VM is next restored or rebuilt" (R4) [read]. No documented host route renews it (Section 4). It also gives each environment, not each session, one identity.

## 3. Selecting class K from the base's code

The same workflow, after it sets `gate/verdict` at sha `S` [inferred, a draft; R3 Section 7 step 5 is its source]:

1. `GET /pulls/{n}`: `state` open, not draft, `base.ref` `main`, `head.repo.full_name` this repository, `head.sha` = `S`.
2. `GET /pulls/{n}/files` (all pages). Each entry: `status` `added`; `filename` begins `research/`; no path part is `.claude`, `CLAUDE.md`, `CLAUDE.local.md` or `AGENTS.md`. The count equals `changed_files`, and is at most 3. The sum of `additions` is at most 500 and of `deletions` 0 (the allowance accepted on issue 51).
3. Merges by the App into `main` in the last 7 days: fewer than 5.
4. `GET /pulls/{n}` again: `head.sha` is still `S`.
5. `PUT /pulls/{n}/merge` with `sha` = `S`. GitHub refuses if the head moved ("SHA that pull request head must match to allow merge", R3, G12) [read, R3], and refuses if any required status is missing at the head (G1).
6. A comment on issue 51 records the pull request, `S` and the merge commit.

The code is in the workflow file on `main` and runs no text of the pull request: it checks out nothing and reads GitHub's fields only. Comment text and file names reach scripts as environment variables (G4). A pull request that changes the workflow is not class K (it touches `.github/`), so the mechanism never merges a change to itself [inferred]. The class does not need a code owner review: `research/` has no owner in CODEOWNERS (R2), and the required count is 0 (R1) [inferred].

A first copy runs in a mode that does not merge: step 5 is replaced by a comment "would merge" or "would not merge" with the reason (R3 Section 7 step 11). The switch is a constant in the workflow file, so changing it needs a pull request [inferred].

## 4. The App

**Steps for the owner** (G9, G10, G11, G5) [read for the steps; the choices are inferred]:

1. GitHub, Settings, Developer settings, GitHub Apps, New GitHub App. Name, for example `agent-handbook-gate`. Homepage URL: the repository's URL (G9 allows it).
2. Webhook: clear **Active** (G9: "if your app will only be used for authentication or does not need to respond to webhooks, deselect this option").
3. Repository permissions: Contents read and write (the merge); Pull requests read and write; Commit statuses read and write; Issues read and write (the record on issue 51). Metadata read is added by GitHub. Nothing else: no Administration, Workflows, Secrets, Actions or Environments. Whether the merge needs both Contents and Pull requests was not read; P1's `permission-*` inputs let each job ask for less.
4. "Where can this GitHub App be installed?": **Only on this account** (G9, G10).
5. Create. Note the App ID. Generate a private key; GitHub "only stores the public portion" (G11).
6. Install the App on the account: **Only select repositories**, `getfatday/agent-handbook`.
7. The repository's Settings, Environments, New environment `class-k-gate`. Deployment branches and tags: **Selected branches and tags**, pattern `main`. G5: "The deployment branch or tag rule is matched against the `GITHUB_REF` of the workflow run"; for `issue_comment` that is the default branch (G3). G5: "Deployment branches and tags are available for all public repositories", and "If you are using GitHub Free, environment secrets are only available in public repositories." No required reviewer: that would put a person before each merge.
8. In that environment: secret `GATE_APP_KEY` (the PEM's text) and variable `GATE_APP_ID`. Then delete the downloaded PEM or move it to a key vault (G11 recommends a vault).

**Where the key is.** In the environment's secret only. No session holds it. "Secrets stored in an environment are only available to workflow jobs that reference the environment" (G5) [read]. A job on any other branch that references the environment is refused by step 7 [inferred, not tested]. G4 also says, of secrets in general: "Any user with write access to your repository has read access to all secrets configured in your repository." [read]. Whether the branch rule holds against that is NOT KNOWN until tested (Section 5, test T4). The key does not expire; it is revoked by deleting it (G11).

**A token in a session.** The design of Sections 2 and 3 needs none. If issue 53's purpose (pull requests authored by the App) is wanted, a token would reach a session only as `GH_TOKEN` in the environment's settings (R4), readable by anyone who uses the environment, and stale within the hour in a running session [read, R4; G8]. The host's network secrets, which keep a value out of the session, "cannot help with ... GitHub (use the repository tools)" (H1, `request_credential`) [read]. So no documented route renews a one-hour token in a session [inferred]. One way with no token in a session: a workflow on `workflow_dispatch` that opens the pull request for a pushed branch with the App's token. Any session can call it, as `getfatday` [inferred, not designed further].

## 5. Recommended design

**Design [inferred].** One App of the owner's, installed here only, with no webhook. Its key only in an environment secret limited to `main`. One workflow on `issue_comment`, from `main`'s copy, that sets `gate/reading` and `gate/verdict` at the head named in a comment, and, for class K only, merges with `sha`. The ruleset requires both statuses from the App. Lines 2 and 3 are then held by mechanism for the commit, and by instruction for who posted.

**The owner's settings, in order:**

1. Create and install the App; make the environment and its secret (Section 4, steps 1 to 8).
2. Merge, by his own act, the pull request that adds the workflow in the mode that does not merge (BY APPROVAL).
3. After tests T1 to T5 pass: add `gate/reading` and `gate/verdict` to ruleset 28410161's required status checks, source the App. From then on every pull request into `main` needs them, his own merges included.
4. Only when the ten conditions hold for class K (R3 Section 7, step 12): merge the pull request that turns merging on.

**Tests before his settings, on scratch branches only [inferred, none run]:**

- T0: the selection and parsing code as a script, with cases from R3 Section 7 step 6 (a modified file, a rename into `research/`, `research/CLAUDE.md`, `research/AGENTS.md`, `HANDOFF.md` beside a new file, over 3 files, over 500 lines), run in a `pull_request` workflow on a scratch pull request, with no secret. `issue_comment` workflows run only from the default branch (G3), so nothing else can run before step 2.

**Tests after settings 1 and 2, before 3 [inferred]:** T1: a comment naming an older sha sets nothing. T2: a push after `READY` leaves the new head without the status. T3: a status `gate/reading` set by a scratch pull request's own workflow (`GITHUB_TOKEN`) is not accepted once setting 3 is made. T4: a scratch branch's workflow that references `class-k-gate` is refused the secret. T5: each fault case of T0 posts "would not merge"; one class K pull request posts "would merge".

**Closing plan and stop.** The stop of class K alone is the owner's "Disable workflow" on the workflow; a session acting as `getfatday` can enable it again (R3 Section 7 step 7, not known). The rest is R3 Section 7 step 8, unchanged.

**Revert path, in this order:** disable the workflow; remove the two statuses from the ruleset; suspend or uninstall the App's installation; delete the environment and the key. A file merged in error is reverted by a pull request through the gate.

**NOT KNOWN:**

- Whether a session can act as `getfatday` (issue 70, question 1). If it can, it can undo every part above: the workflow, the ruleset, the environment. Identity (a) does not change that for this mechanism.
- Whether the environment's branch rule keeps the key from a write-access session (T4), against G4's sentence on secrets.
- Whether a ruleset's `integration_id` holds a status to its source as G1 says branch protection does.
- The least App permissions for `PUT /pulls/{n}/merge`.
- How a one-hour token would be renewed in a running session, if one is needed.
- Who posted a reading, and on which model: no GitHub field shows it under one account.
