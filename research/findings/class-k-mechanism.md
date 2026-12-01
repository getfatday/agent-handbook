# Class K: a mechanism that merges it with no person before it, under the owner's GitHub App

Work for issue 51 of `getfatday/agent-handbook`, by the brief at https://github.com/getfatday/agent-handbook/issues/51#issuecomment-7311986516. Written 2026-12-01 (UTC) by one worker session, on the branch `research/class-k-mechanism` made from `main` at `dc7cc70`. The session reports its model as Claude Opus 5.5 (`claude-opus-5-5`). A research branch: no pull request, not to be merged.

**Marks.** [read]: a sentence or field read in this session, from the source named. [inferred]: this session's reasoning, not tested. [tested]: run and seen. Nothing in this file is [tested]. Nothing here has been run on a real system. No App, setting, ruleset, environment, secret or workflow was made or changed.

**Sources** (each read in this session, 2026-12-01):

- R1: ruleset 28410161, by `GET /repos/getfatday/agent-handbook/rulesets/28410161`.
- R2: `.github/workflows/library-check.yml` and `.github/CODEOWNERS` at `dc7cc70`.
- R3: `research/findings/narrow-merge-class.md` at `068a404`, Sections 1, 4 and 7 only.
- R4: the relay on issue 53 (comment 7311974510), its question (comment 7311504541), and the judgment of lane C (issue 56, comment 7304107379).
- G1: GitHub Docs, "About protected branches". G2: "Available rules for rulesets". G3: "Events that trigger workflows". G4: "Secure use reference". G5: "Deployments and environments". G6: "GITHUB_TOKEN". G7: "Automatically merging a pull request". G8: "Generating an installation access token for a GitHub App". G9: "Registering a GitHub App". G10: "Installing your own GitHub App". G11: "Managing private keys for GitHub Apps". Each read as the article body served by `docs.github.com/api/article/body`.
- G13: "Reviewing and modifying installed GitHub Apps", read as G1 to G11 (correction round 1).
- M1: Mergify, "Mergify Configuration File" (`docs.mergify.com/configuration/file-format.md`), its section "Configuration file name". M2: "Built-in Merge Protections", its section "Configuration changed". M3: "Security", its table "GitHub App required permissions". Read in correction round 1.
- P1: the README of `actions/create-github-app-token` (branch `main`). P2: the README of `chdsbd/kodiak` (`master`). P3: the README of `palantir/bulldozer` (`develop`).
- H1: the host's documentation, topics "environment.secrets", "environment.network" and "github.access", and the descriptions of the host's tools `request_credential`, `get_environment` and `create_environment`.

**Not read:** Mergify's documentation beyond M1 to M3, its terms and its price; Kodiak's documentation beyond its README; the REST reference for "Merge a pull request" and for commit statuses (R3 cites the first as G12); GitHub's page "Securely using pull_request_target"; usage counts of any project (`gh api` on other repositories is refused here, so stars and installs were not read).

## 1. What exists and is tested (ARA-004)

"Under (a)" below means: the App exists, and sessions still act as `getfatday` for comments, since the design sets no token in a session (Section 2). Which of the owner's other rights the host's routes pass on to a session is open (R4; Section 5, NOT KNOWN).

| Means | What it does | Use and testing | What it holds | What can forge or pass it under (a) |
| :- | :- | :- | :- | :- |
| 1. GitHub auto-merge | "Auto-merge merges a pull request automatically after all required reviews and status checks pass." "People with write permissions to a repository can enable auto-merge for a pull request." "Auto-merge is disabled if someone without write permissions pushes new changes to the head branch or switches the base branch." (G7) [read] | A GitHub feature. Usage not read. | The wait for required checks. No choice of which pull requests: whoever has write access enables it. [read] | Any session with write access enables it on any pull request. G7 names only a push by someone without write permissions [read, G7]. That a push by someone with write access does not disable it, so a moved head stays enabled and waits only for the required checks at the new head, is an inference, not tested [inferred; R3 Section 4, row 1 gives it the same way]. Not on here: `allow_auto_merge: false` (R3, K1). By R3, REST has no operation that enables it for one pull request [read, R3]. |
| 2. Required status checks pinned to one source | G1: "Any person or integration with write permissions to a repository can set the state of any status check in the repository, but in some cases you may only want to accept a status check from a specific GitHub App. When you add a required status check, you can select an app that has recently set this check as the expected source of status updates. If the status is set by any other person or integration, merging won't be allowed." [read]. In a ruleset the source is the field `integration_id`; R1 has `{"context":"check","integration_id":15368}` [read]. G2 says the same for a ruleset: "When you add a required status check rule, you can select an app as the expected source of status updates. The app must be installed in the repository with the `statuses:write` permission, must have recently submitted a check run, and must be associated with a pre-existing required status check in the ruleset. If the status is set by any other person or integration, merging won't be allowed." [read] | A GitHub feature, used here today for `check`. That a ruleset holds a status to its source is documented (G2) [read]; not tested here. | A signal that only the named App can set. A status is set on one commit [inferred, from the commit status API's path `/statuses/{sha}`, not read this session], so a status at an earlier commit does not count for a new head [inferred]. | Whoever holds the App's key or a token made from it. The owner can change or remove the rule (R1: `bypass_actors` empty, but an admin edits rulesets) [inferred]; a session acting as `getfatday` can only if the host's routes pass on that right, which is not known (R4) [read, R4]. Today's source 15368 is GitHub Actions: any workflow can set a status from it, including one a session writes on a pull request branch, so pinning to Actions does not hold against a session [inferred]. |
| 3. A workflow on `pull_request_target` (or `issue_comment`, `workflow_run`) | Runs the default branch's copy: for these events `GITHUB_REF` is "Default branch" (G3, the tables) [read]. "Running untrusted code on the `pull_request_target` trigger may lead to security vulnerabilities. These vulnerabilities include cache poisoning and granting unintended access to write privileges or secrets." (G3). G4: workflows on these triggers "must not explicitly check out untrusted code"; untrusted input goes into "an intermediate environment variable", not an expression in a script [read]. | GitHub Actions is used and tested widely [inferred]. The selection code would be new and untested [inferred]. | Selection by code from `main`, which the pull request it judges cannot change [inferred, from G3]. | Known hazards: checking out the head ("pwn request"), script injection from titles, branch names or comment text, a poisoned cache (G4) [read]. A session acting as `getfatday` can merge a change to it, since the code owner rule does not bind that account (R4, lane C) [inferred]; whether it can disable the workflow depends on the host's routes, not known (R4) [read, R4]. |
| 4. `actions/create-github-app-token` | Makes an installation token in a workflow from an App's ID and private key; "the token is revoked in the `post` step of the action, which means it cannot be passed to another job"; inputs `permission-*` narrow it; "An installation access token expires after 1 hour." (P1) [read] | Kept in GitHub's own `actions` organization, with a test workflow (P1's badge) [read]. Usage not read. | The key stays in the workflow's secret; the token lives one job [read, P1]. | Whoever can run a job that reads the secret: see Section 4 on the environment [inferred]. |
| 5. Mergify | By R3 Section 4, row 7: conditions on `added-files`, `modified-files`, `removed-files` [read, R3]. It reads its configuration from one of `.mergify.yml`, `.mergify/config.yml`, `.github/mergify.yml` and their `.yaml` forms, "from the default repository branch configured on GitHub" (M1) [read]. A pull request into the default branch that changes that file gets a `Configuration changed` check, which must succeed; one that deletes it gets a success (M2) [read]. | An App that Mergify runs; whether hosted only, its terms and its price not read [inferred, from M3's "Mergify requests a fixed set of GitHub App permissions"]. Usage not read. | The selection class K needs [read, R3], from the base's file [read, M1]. | Mergify's App asks for Contents, Pull requests, Issues, Checks, Actions, Workflows and Pages read and write, and Administration read (M3) [read]: a new party with the merge and with write to workflows. A session acting as `getfatday` can merge a pull request that edits or deletes the file (M2 checks only that a new file is valid) and so change the selection; the code owner rule does not bind it (R4, lane C) [inferred]. Mergify's conditions do not hold lines 2 and 3 at the head unless a signal does (Section 2) [inferred]. |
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

**What no mechanism here holds [inferred].** Who posted. Every session posts as `getfatday` (R4), and the design sets no token in a session, so under it this is known: one session can post both lines. So the writer, the reader and the directing session can each post either line; the model of the reader is reported by the session, and GitHub records nothing of it. Lines 2 and 3 stay held by instruction for "who"; they become held by mechanism for "at which commit".

**Who could set or forge each signal [inferred]:**

- Any session acting as `getfatday`: posts the comment, so sets either status at the head. Whether it can also disable the workflow, change the switch of Section 5, edit the ruleset or overwrite the secret depends on which of the owner's rights the host's routes pass on, which is not known: R4 leaves open "Whether the host's App credential can change the ruleset", and lane C saw "the host's proxy refused both ways for a session to delete" a branch [read, R4].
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

While the switch `CLASS_K_MERGE` is `off` (Section 5), step 5 is replaced by a comment "would merge" or "would not merge" with the reason (R3 Section 7 step 11) [inferred].

## 4. The App

**Steps for the owner** (G9, G10, G11, G5) [read for the steps; the choices are inferred]:

1. GitHub, Settings, Developer settings, GitHub Apps, New GitHub App. Name, for example `agent-handbook-gate`. Homepage URL: the repository's URL (G9 allows it).
2. Webhook: clear **Active** (G9: "if your app will only be used for authentication or does not need to respond to webhooks, deselect this option").
3. Repository permissions: Contents read and write (the merge); Pull requests read and write; Commit statuses read and write (G2's `statuses:write`); Issues read and write (the record on issue 51). Metadata read is added by GitHub. Nothing else: no Administration, Workflows, Secrets, Actions or Environments. Whether the merge needs both Contents and Pull requests was not read; P1's `permission-*` inputs let each job ask for less.
4. "Where can this GitHub App be installed?": **Only on this account** (G9, G10).
5. Create. Note the App ID. Generate a private key; GitHub "only stores the public portion" (G11).
6. Install the App on the account: **Only select repositories**, `getfatday/agent-handbook`.
7. The repository's Settings, Environments, New environment `class-k-gate`. Deployment branches and tags: **Selected branches and tags**, pattern `main`. G5: "The deployment branch or tag rule is matched against the `GITHUB_REF` of the workflow run"; for `issue_comment` that is the default branch (G3). G5: "Deployment branches and tags are available for all public repositories", and "If you are using GitHub Free, environment secrets are only available in public repositories." No required reviewer: that would put a person before each merge.
8. In that environment: secret `GATE_APP_KEY` (the PEM's text) and variable `GATE_APP_ID`. Then delete the downloaded PEM or move it to a key vault (G11 recommends a vault).

**Where the key is.** In the environment's secret only. No session holds it. "Secrets stored in an environment are only available to workflow jobs that reference the environment" (G5) [read]. A job on any other branch that references the environment is refused by step 7 [inferred, not tested]. G4 also says, of secrets in general: "Any user with write access to your repository has read access to all secrets configured in your repository." [read]. Whether the branch rule holds against that is NOT KNOWN until tested (Section 5, test T4). The key does not expire; it is revoked by deleting it (G11).

**A token in a session.** The design of Sections 2 and 3 needs none. If issue 53's purpose (pull requests authored by the App) is wanted, a token would reach a session only as `GH_TOKEN` in the environment's settings (R4), readable by anyone who uses the environment, and stale within the hour in a running session [read, R4; G8]. The host's network secrets, which keep a value out of the session, "cannot help with ... GitHub (use the repository tools)" (H1, `request_credential`) [read]. So no documented route renews a one-hour token in a session [inferred]. One way with no token in a session: a workflow on `workflow_dispatch` that opens the pull request for a pushed branch with the App's token. Any session can call it, as `getfatday` [inferred, not designed further].

## 5. Recommended design

**Design [inferred].** One App of the owner's, installed here only, with no webhook. Its key only in an environment secret limited to `main`. One workflow on `issue_comment`, from `main`'s copy, that sets `gate/reading` and `gate/verdict` at the head named in a comment, and, for class K only and while the switch `CLASS_K_MERGE` is `on`, merges with `sha`. The ruleset requires both statuses from the App. Lines 2 and 3 are then held by mechanism for the commit, and by instruction for who posted.

**The owner's settings, in order** [inferred, but where marked]:

1. Create and install the App; make the environment, its secret, and its variable `CLASS_K_MERGE` set to `off` (Section 4, steps 1 to 8). The job that merges reads the switch from `vars` and merges only when it is `on`; G5: environment variables "are only available to workflow jobs that reference the environment" [read].
2. Merge, by his own act, the pull request that adds the workflow (BY APPROVAL). From then on it sets the two statuses on pull requests into `main`, so the App has "recently submitted" them before setting 3 (G2) [read for the condition].
3. A second ruleset, on the branch `scratch/gate-base` only: require `gate/reading` and `gate/verdict`, then select the App as their source. G2 asks that the App be "associated with a pre-existing required status check in the ruleset" [read], so the contexts go in first [inferred]. Tests T3a to T3c run here. `main`'s ruleset is not changed.
4. After tests T1 to T5 pass: in ruleset 28410161, add `gate/reading` and `gate/verdict`, then select the App as their source. From then on every pull request into `main` needs them, his own merges included. Delete the ruleset of setting 3.
5. Only when the ten conditions hold for class K (R3 Section 7, step 12) [read, R3]: set `CLASS_K_MERGE` to `on`.

**Tests before his settings, on scratch branches only [inferred, none run]:**

- T0: the selection and parsing code as a script, with cases from R3 Section 7 step 6 (a modified file, a rename into `research/`, `research/CLAUDE.md`, `research/AGENTS.md`, `HANDOFF.md` beside a new file, over 3 files, over 500 lines), run in a `pull_request` workflow on a scratch pull request, with no secret. `issue_comment` workflows run only from the default branch (G3), so nothing else can run before setting 2.

**Tests after settings 1 and 2, before 4 [inferred, none run]:** T1: a comment naming an older sha sets nothing. T2: a push after `READY` leaves the new head without the status. T4: a scratch branch's workflow that references `class-k-gate` is refused the secret. T5: with the switch `off`, each fault case of T0 posts "would not merge"; one class K pull request posts "would merge".

**After setting 3, before 4 [inferred, none run]:** T3a: the ruleset offers the App as source for the two contexts. If it does not, the App's commit statuses do not count as G2's "check run", and the workflow sets the two as check runs instead, which needs the App's Checks permission, read and write. T3b: a pull request from `scratch/gate-head` into `scratch/gate-base`, whose own `pull_request` workflow sets `gate/reading` and `gate/verdict` with `GITHUB_TOKEN`, reads `mergeable_state` `blocked`. T3c: a branch with a pull request into `main` whose head got both statuses from the App through comments, opened a second time into `scratch/gate-base`, reads not `blocked` for these two. A status belongs to a commit, not to a pull request, so the App's statuses show on both. Neither scratch pull request is merged.

**Closing plan and stop [inferred, but where marked].** One workflow sets the two statuses for every pull request and merges class K. So disabling it stops every merge into `main` after setting 4, the owner's and a revert's included, until he edits the ruleset (R1: `bypass_actors` empty) [read, R1]. The stop of class K alone is setting `CLASS_K_MERGE` to `off`: one act of the owner's in the environment's settings, and the gate goes on setting statuses. Whether a session acting as `getfatday` can set it back to `on` depends on the host's routes, not known (R4) [read, R4]; R3 Section 7 step 7 asks for that test on the stop, and it carries to the switch. The rest is R3 Section 7 step 8, unchanged [read, R3].

**Revert path, in this order [inferred, but where marked]:**

1. Set `CLASS_K_MERGE` to `off`. Class K stops; every other merge into `main` still passes the gate.
2. Remove the two statuses from ruleset 28410161. Merges into `main` no longer need the workflow.
3. Disable the workflow, or merge a pull request that deletes it. "Disable a workflow" is a REST operation (R3, G12 there) [read, R3].
4. Suspend or uninstall the App's installation: "To keep the GitHub App installed for future use but temporarily block it from accessing resources owned by your account, click **Suspend**", and **Uninstall** blocks it (G13) [read].
5. Delete the environment and the key (G11) [read].

A file merged in error is reverted by a pull request, merged by the owner: through the gate before step 2, with no gate after it.

**NOT KNOWN:**

- Which of the owner's rights the host's routes pass on to a session: whether one can change the ruleset, the switch, the environment or its secret, or enable the workflow (R4: "Whether the host's App credential can change the ruleset"). If it can, it can undo the parts it reaches. That a session posts as `getfatday` is known, and the design needs it (Section 2).
- Whether the environment's branch rule keeps the key from a write-access session (T4), against G4's sentence on secrets.
- Whether a ruleset holds a status to its App source in practice: G2 documents it; not tested (T3b, T3c). Whether the App's commit statuses meet G2's "recently submitted a check run" (T3a).
- The least App permissions for `PUT /pulls/{n}/merge`.
- How a one-hour token would be renewed in a running session, if one is needed.
- Who posted a reading, and on which model: no GitHub field shows it under one account.
