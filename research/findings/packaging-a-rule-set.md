# Existing ways to package a rule set so it runs in another repository, on more than one agent host

Research for the ticket "What existing, tested ways package a rule set so it runs in another repository, on more than one agent host?" (issue 22, map issue 20). Written 2026-11-28.

**Status of this file.** Reading only. Nothing named here was installed or run, so nothing below says a format works on a host; it says what the format's own repository, specification, documentation or program source states. "Tested" in the ticket title is therefore answered only as "published and, by the project's own files, in use". This session tested nothing. The file is on a throwaway branch and is not part of the library.

**Restarted work.** An earlier session on this ticket was stopped partway and left a draft of this file. A second session treated that draft as unverified: it opened each cited source again and kept a claim only where the source showed it. What changed is listed in Section 13. Every reading mark below describes what the second session itself read.

**Words.** The glossary's term for the versioned unit that carries a corpus to a scope is **package**, with "plugin", "bundle" and "extension" as avoid-words; its term for an on-demand method is **procedure**, with "skill" as an avoid-word (`library/front/GLOSSARY.md`, lines 555 to 561). Below, "plugin", "skill", "extension", "marketplace" and "hook" appear only as the vendors' own names for their formats. A **check** here means shipped executable code that decides something, as opposed to prose a session is asked to follow. A **catalog** is a vendor's "marketplace" file.

## How sources were read

Every claim carries one of these marks.

- **[clone]** The project's own public repository, cloned under `/home/claude/ext/` on 2026-11-28 and opened with shell tools. "In full" means the whole file was displayed. "Lines a to b" or "keyword lines" means only that range or the lines matching a search were displayed, and the claim is limited to what that showed. "Counted" means a script or pattern count over a file that was not read line by line.
- **[web]** A page of `code.claude.com` requested through the session's fetch tool, which returned what appears to be the page's own Markdown. The tool can place a model between the page and the reader, so these are marked apart from clones. Quotations were copied from the returned text.
- **[web extract]** A page for which the fetch tool returned a model-written answer, not the page. One page was read this way (Claude Code's skills page), and the tool reported that it covered only the first 100,000 of 117,904 characters.
- **[local]** A file of this repository at `origin/main` commit `a7d73a1`.

Commits read:

| Repository | Commit | Commit date |
|---|---|---|
| `agentskills/agentskills` | `83021e2be457a9b6679148719c1f6074f0ad975e` | 2026-11-04 |
| `agentplugins/agent-plugins-spec` | `6395e89` | 2026-11-13 |
| `anthropics/claude-code` | `0853251` | 2026-11-28 |
| `anthropics/claude-plugins-official` | `0fbfda5` | 2026-11-25 |
| `cursor/plugins` | `b7b93c36be9bcc36a74db438e0fd385d660bc559` | 2026-11-26 |
| `openai/codex` | `065e18b` | 2026-11-28 |
| `github/docs` (sparse) | `6dd875c` | 2026-11-27 |
| `google-gemini/gemini-cli` | `60f8082` | 2026-11-25 |
| `vercel-labs/skills` | `e7fd0e9` | 2026-11-27 |
| `cli/cli` | `aec3808` | 2026-11-26 |
| `microsoft/apm` | `bc0380d` | 2026-11-26 |
| `agentsmd/agents.md` | `d001185` | 2026-09-10 |
| `dyoshikawa/rulesync` | `ab36ba0` | 2026-11-27 |
| `intellectronica/ruler` | `cb99402` | 2026-11-22 |
| `pre-commit/pre-commit.com` | `544b788` | 2026-11-24 |
| `stbenjam/skillsaw` | `d07410ec956b5f1a074943fa7dc44d133b458f1b` | 2026-11-27 |
| `agent-sh/agnix` | `babffbf6840c21be8f895b3afbb1e8c9b591e534` | 2026-11-26 |

Short hashes are as `git rev-parse --short` printed them.

## Short answer

1. **Two open, cross-host package formats exist, one nested in the other.** Agent Skills (a folder with `SKILL.md`, optional `scripts/`) is the inner unit. Agent Plugins 1.0.0 (a folder with a root `plugin.json`, `skills/` and `mcp.json`) wraps skills and tool-server configuration. Both carry prose and may carry scripts. Neither defines how a package is fetched, updated or pinned, and neither makes a host run a script: a shipped script runs when the session chooses to run it.
2. **Fetching, updating and pinning are done by each host's own catalog or by a separate installer.** Host catalogs pin by git `ref` and full commit `sha` (Claude Code, Copilot CLI, Codex); Cursor's catalog schema has no pin field. Four installers that write to many hosts were read: `npx skills` (lock file with commit and content hash), `gh skill` (preview; pin by tag or commit), APM (manifest plus lock file, per-file hashes), rulesync (manifest plus lock file).
3. **Checks that a runtime runs by itself (event handlers, "hooks") are not portable in a published release.** The Agent Plugins 1.0.0 text keeps them out of version 1 as "too client-specific"; version 1.1.0, which adds them, is marked a working draft. Each host has its own handler format. APM writes handlers into several hosts' own formats; rulesync refuses to install them from a remote source at all.
4. **A check that must run outside any session has older carriers that do not depend on the agent host:** a command-line program from a package registry, a GitHub Action pinned by full commit SHA, a pre-commit hook pinned by `rev`. Two existing linters for agent setups (skillsaw, agnix) ship one checker through several of these carriers and through plugin and skill folders at once.
5. **Evidence of use at scale is thin and is mostly the projects' own claims.** No download or install count could be read. What could be counted is in the table: catalog sizes, client lists, host rows written by installers, one adopters file.

## 1. Agent Skills (the cross-host skill standard)

Source: `agentskills/agentskills` [clone].

- **What it is.** "a skill is a folder containing a `SKILL.md` file", with metadata (`name` and `description` at least) and instructions; skills "can also bundle scripts, reference materials, templates, and other resources" (`README.md`, lines 1 to 60, which reach its end).
- **Format.** `docs/specification.mdx` (in full, 247 lines): YAML front matter then Markdown. Required fields `name` (1 to 64 characters, lowercase letters, digits and hyphens, must match the parent directory name) and `description` (1 to 1024 characters). Optional `license`, `compatibility`, `metadata` (string to string map), `allowed-tools` (marked experimental).
- **Scripts.** The specification names an optional `scripts/` directory that "Contains executable code that agents can run" and says "Supported languages depend on the agent implementation." The words are "can run": the specification states no event on which a host must run them.
- **Version, install, pin.** The specification has no version field; its example puts `version: "1.0"` inside the free `metadata` map. It has no section on installing, updating or pinning a skill (read in full). The guide `docs/skill-creation/using-scripts.mdx` (keyword lines) covers pinning the tools a script calls, for example "Pin versions (e.g., `npx eslint@9.0.0`) so the command behaves the same over time", not pinning the skill.
- **Where hosts look.** `docs/client-implementation/adding-skills-support.mdx` (keyword lines): the specification "does not mandate where skill directories live"; the `.agents/skills/` paths "have emerged as a widely-adopted convention for cross-client skill sharing"; "Some implementations also scan `.claude/skills/`".
- **Validator.** `skills-ref validate ./my-skill` "checks that your `SKILL.md` frontmatter is valid and follows all naming conventions" (specification). The `skills-ref` directory is in the repository; it was listed, not read.
- **Hosts by the standard's own list.** The showcase data file `docs/snippets/clients.jsx` holds 46 `name:` entries (counted; the names were printed, the file was not otherwise read). They include Claude Code, Claude, ChatGPT & Codex, Cursor, GitHub Copilot, VS Code, Gemini CLI, OpenCode, Goose, Amp, Kiro and Roo Code. A listing is the project's own claim of support.
- **Hosts checked from the host's own files** (four):
  - *GitHub Copilot.* Its documentation source calls the specification an "open standard" and gives project locations "`.github/skills`, `.claude/skills`, or `.agents/skills`" (`github/docs`, `content/copilot/concepts/customizations/agent-skills.md`, keyword lines) [clone].
  - *Codex.* Program source holds the constant `".agents/skills"` (`codex-rs/exec-server/src/discoverV2/capability_locations.rs`, line 37, found by search) and comments on parsing "`SKILL.md` frontmatter" (`codex-rs/skills/src/parser.rs`, comment lines by search) [clone]. That shows a path and a parser exist in code, not how the released program behaves.
  - *Gemini CLI.* "Workspace skills: Located in `.gemini/skills/` or the `.agents/skills/`" alias (`docs/cli/skills.md`, keyword lines) [clone].
  - *Claude Code.* "Claude Code skills follow the Agent Skills open standard"; project skills load from `.claude/skills/<skill-name>/SKILL.md` and plugin skills from `<plugin>/skills/<skill-name>/SKILL.md` [web extract]. In the rows of the location table that the extract returned there is no `.agents/skills` row, and a search of the Claude Code changelog for `.agents` returned no line [clone]. So this session has no first-party evidence that Claude Code reads `.agents/skills`; the extract did not cover the last part of the page.
- **Governance.** "originally developed by Anthropic, released as an open standard" (`README.md`). Code Apache 2.0, documentation CC-BY-4.0.

## 2. Agent Plugins (the cross-host package standard)

Source: `agentplugins/agent-plugins-spec` [clone]. `spec/1.0.0.md` was read at lines 1 to 300 and 400 to 640 of 640; the body of Section 7.2 on tool-server configuration (lines 301 to 399) was not read.

- **What it is.** "an open, vendor-neutral standard for packaging reusable components that extend AI agents into distributable plugins. The published 1.0 specification defines a portable package format for Agent Skills and MCP servers; the 1.1.0 working draft adds portable hooks." (`README.md`, lines 1 to 40).
- **Format.** A directory with `plugin.json` at its root (Section 4.1). The manifest's schema is closed: "the only permitted top-level fields are `$schema`, `name`, `version`, `description`, `author`, `homepage`, `repository`, `license`, `keywords`, and `extensions`" (Section 5.2). Components are found at fixed places, `skills/` and root `mcp.json`, and "`plugin.json` cannot override these locations" (Section 6.1). "Agent Plugins v1 defines exactly two component types: **skills** and **MCP servers**" (Section 7). Skills "MUST conform to the Agent Skills specification" (Section 7.1).
- **Scripts.** A skill inside may carry `scripts/` (the layout in Section 4.2 shows `skills/summarize/scripts/analyze.sh`). `PLUGIN_ROOT` is "for referencing bundled scripts, binaries, and config files that ship with the plugin", provided to subprocesses the host launches, "i.e., stdio MCP servers" (Section 9.1). In 1.0.0 a tool server is the only subprocess a host starts.
- **Event handlers are out of version 1.** "Other proposed component types — such as commands, hooks, agents, rules, and LSP servers — remain too client-specific for a stable portable contract and are outside the v1 format until their formats converge." (Design Decisions, non-normative). A host may keep its own handlers in a directory named for its reverse-domain namespace, and the standard "assigns no portable discovery, validation, loading, or failure semantics" to that (Section 8). `spec/1.1.0.md` carries "**Status: Working Draft**" and adds a root `hooks.json` (first 12 lines, headings and keyword lines only; Section 7.3 "Hooks" runs from line 453 to 1191 and was not read).
- **Version.** "Plugins SHOULD use Semantic Versioning for `version`" and "Clients MAY use `version` to determine whether updates are available and whether caches are stale." (Section 10.2). A host must not reject a manifest only because `version` is not valid semantic versioning (Section 5.4).
- **Not in it.** The word "marketplace" occurs 0 times in `spec/1.0.0.md` and 0 times in `FUTURE_CONSIDERATIONS.md` (counted). A host must be able to "load a plugin from a directory path" (Section 11.1); nothing read says how the directory arrives. `FUTURE_CONSIDERATIONS.md` (first 80 lines): "v1.0.0 does not specify how clients or users can verify the origin or integrity of a plugin" and "does not define a trust model, permission system, or sandboxing requirements"; "No test harness or validation tool is specified." So fetching, catalogs, pinning and integrity are each host's business.
- **Who.** `MAINTAINERS.md` (in full) lists a steering committee of five, with affiliations Amazon, Cursor, Microsoft, OpenAI and Vercel. No Anthropic or Google affiliation is listed.
- **Hosts, each checked from the host's own files:**
  - *Codex.* Program source lists `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json` as the one supported schema, with the manifest at `plugin.json` (`codex-rs/utils/plugins/src/plugin_namespace.rs`, lines 1 to 30). An error string reads "missing .codex-plugin/plugin.json or valid Agent Plugin manifest" (`codex-rs/core-plugins/src/plugin_bundle_archive.rs`, line 68, by search) [clone].
  - *GitHub Copilot.* "For a new plugin, use Agent Plugins 1.0 unless you require configurable component paths." Copilot CLI "recognizes the canonical `$schema` values for Agent Plugins (Open Plugin Spec) v1.0.0 ... and v1.1.0". The same pages warn that the format's "schema and component locations are not supported by every surface in the same way" (`github/docs`, `content/copilot/concepts/customizations/plugins.md`, first 60 non-blank lines; `content/copilot/reference/copilot-cli-reference/cli-plugin-reference.md`, keyword lines) [clone].
  - *Cursor.* `pstack/plugin.json` and `origin-apps/plugin.json` in `cursor/plugins` name the 1.0.0 schema (search; first 400 bytes of the first) [clone]. That shows two of Cursor's own plugins are published in the format; no Cursor program or documentation saying how the host loads it was read.
  - *Claude Code.* Its manifest reference says "Save the manifest at `.claude-plugin/plugin.json` under the plugin root", and of a `$schema` field "Claude Code ignores it at load time"; a search of that page for "agent plugins" and "agent-plugins" returned no line [web]. A search of `CHANGELOG.md` for "agent plugins", "agent-plugins.org" and "open plugin" returned no line [clone]. The same page says "The manifest is optional. Without it, Claude Code loads the components it finds in the standard layout", and the standard layout puts skills in `skills/` at the plugin root [web]. From those two statements this session infers that a folder in the Agent Plugins layout, listed in a Claude Code catalog, would have its `skills/` found while its root `plugin.json` went unread. That is an inference, not something read or run.
  - *Gemini CLI.* A search of `docs/` and `packages/` for "agent-plugins.org" returned no file [clone].

## 3. Host package formats and their catalogs

### 3.1 Claude Code plugins

Sources: `anthropics/claude-code`, `anthropics/claude-plugins-official` [clone]; four documentation pages [web], one [web extract].

- **Contents.** `.claude-plugin/plugin.json`, with optional `commands/`, `agents/`, `skills/`, `hooks/`, `.mcp.json` (`claude-code/plugins/README.md`, in full). "A `CLAUDE.md` at the plugin root isn't loaded as context ... To include instructions that load into Claude's context, put them in a skill." (manifest reference) [web].
- **Checks.** Yes, and run by the runtime: `plugins/security-guidance/hooks/hooks.json` in `claude-plugins-official` binds shell commands of the form `bash "${CLAUDE_PLUGIN_ROOT}/hooks/..."` to the events `SessionStart`, `UserPromptSubmit` and `PostToolUse` (first 45 lines) [clone].
- **Install.** `/plugin install {plugin-name}@claude-plugins-official` (`claude-plugins-official/README.md`, first 60 lines) [clone]. For another catalog: `claude plugin marketplace add <owner>/<repo>` then `claude plugin install <plugin>@<catalog>`; a catalog is "a directory or repository with a `.claude-plugin/marketplace.json` file" ("Create a marketplace" page) [web].
- **Update.** "Background auto-update is off for your marketplace by default, and `marketplace.json` has no field to turn it on. A user or an admin turns it on". Without it, users run `/plugin marketplace update <name>` or `claude plugin update <plugin>@<name>`. "Users get a new copy only when the plugin's computed version differs from the one they have"; with `version` omitted "users track your commits instead" ("Host and maintain a marketplace" page) [web]. The changelog (line 213) records a planned change: "on or after November 30, 2026: plugin marketplaces in managed `extraKnownMarketplaces` will auto-update by default" [clone].
- **Pinning.** Source types `github`, `url` and `git-subdir` share `ref` ("a branch or tag") and `sha` ("a full 40-character lowercase commit SHA. When you set both `ref` and `sha`, Claude Code checks out `sha`"); `archive` takes a `sha256`; `npm` takes a `version` "or range" (marketplace reference, "Plugin sources") [web]. A user can also pin the catalog itself by appending `#<ref>` to the add command ("Host and maintain") [web]. Changelog, keyword lines: "Added `engines["claude-code"]` to `plugin.json`: plugins outside their stated Claude Code version range are not installed, updated or loaded" [clone].
- **What the catalogs in the repositories show.** In the official catalog, 317 entries: 163 of source kind `url`, 98 `git-subdir`, 55 a relative path, 1 `command`; 261 carry a `sha` and 97 a `ref` (counted by script; one entry printed, with `"ref": "v1.5.5"` and a 40-character `sha`). The catalog in `anthropics/claude-code` itself points its entries at `"ref": "main"` (first 1,500 bytes), a moving reference, not a pin [clone].
- **Evidence of use.** The 317-entry catalog. Its README says third-party submission has moved to a web directory and that the file "is being phased out for third-party plugins", so this number will not track use from here on. No install counts were found in either repository.

### 3.2 Cursor plugins

Source: `cursor/plugins` [clone].

- **Contents.** "Each plugin is a standalone directory at the repository root with its own `.cursor-plugin/plugin.json` manifest" (`README.md`, first 30 lines). The manifest schema's properties include `commands`, `agents`, `skills`, `rules`, `hooks`, `mcpServers` and `minClientVersions` (property names listed by script from `schemas/plugin.schema.json`; the schema was not read).
- **Checks.** Three plugins carry `hooks/hooks.json` (`continual-learning`, `ralph-loop`, `advisor`) and several skills carry `scripts/` (file search). Contents not read.
- **Install.** `/add-plugin pstack` (`pstack/README.md`, lines 10 to 36); `/add-plugin create-plugin` (`create-plugin/README.md`, by search).
- **Pinning and update.** `schemas/marketplace.schema.json` (in full): a catalog entry allows exactly `name`, `source`, `description` and `minClientVersions`, with no other property permitted; `source` is a string, "Path to the plugin directory (relative to the marketplace root) or a remote URL". So Cursor's published catalog schema has no `ref` or `sha` field. How Cursor updates an installed plugin was not found in this repository.
- **Evidence of use.** `.cursor-plugin/marketplace.json` lists 160 entries (counted by script). No counts of installs.

### 3.3 Codex plugins

Source: `openai/codex` [clone], program source only. `docs/skills.md` and `docs/agents_md.md` (in full) are each one line pointing to a web page that was not read.

- **Catalog locations Codex reads** (`codex-rs/core-plugins/src/marketplace.rs`, lines 20 to 25):

  ```
  ".agents/plugins/marketplace.json",
  ".agents/plugins/api_marketplace.json",
  ".claude-plugin/marketplace.json",
  ".cursor-plugin/marketplace.json",
  ```

  So a catalog file written for Claude Code or for Cursor sits at a path Codex also looks at. Whether every entry in such a file loads in Codex was not checked.
- **Pinning.** The git source kind carries `ref_name` and `sha`; there is also an `Npm` source kind with `package` and `version` (same file, lines found by search).
- **Checks.** Files named `executor_hooks.rs` exist in `core-plugins/src` (listing, not read). skillsaw's README says Codex plugins "can place OpenAI metadata and hooks in `plugin.json` under `extensions.com.openai`" (lines 118 to 134) [clone]; that is a third party's description.
- **Install and update commands.** Not read. Files named `marketplace_add.rs` and `marketplace_upgrade.rs` exist (listing).

### 3.4 GitHub Copilot plugins

Source: `github/docs` documentation source [clone].

- **Surfaces.** VS Code, Copilot CLI, the Copilot app and the cloud agent. "A plugin can contain components that only work in a particular surface." (`concepts/customizations/plugins.md`, first 60 non-blank lines).
- **Contents.** Custom agents, skills ("Task-specific instructions, scripts, and resources"), hooks ("a `hooks.json` file in the plugin root, or in `hooks/`"), extensions, tool-server and language-server configuration (same page). In the Agent Plugins layout "Other components, including agents, hooks, commands, and LSP servers, are client-specific", read from a `com.github.copilot` directory that "Other clients ignore"; these are "not portable Agent Plugins components" (same page; `reference/plugin-and-marketplace-reference.md`, lines 18 to 45).
- **Manifest and catalog locations.** Legacy manifests: "`.plugin/plugin.json`, `plugin.json`, `.github/plugin/plugin.json`, or `.claude-plugin/plugin.json` (checked in this order)". Catalog: "`marketplace.json`, `.plugin/marketplace.json`, `.github/plugin/marketplace.json`, or `.claude-plugin/marketplace.json` (checked in this order)" (`reference/copilot-cli-reference/cli-plugin-reference.md`, lines 386 to 400). So Copilot CLI reads the manifest and catalog paths of a Claude Code plugin.
- **Install and update.** `copilot plugin marketplace add`, `copilot plugin update NAME` or `--all`. Plugins from the built-in catalog "automatically update at the start of each session in a trusted working directory"; a catalog the user added "can opt into the same" with `autoUpdate: true` (same file, keyword lines).
- **Pinning.** "Both the `github` and `url` source types accept an optional `sha` field to pin installs to an exact commit ... `sha` must be a full 40-character commit SHA. Pin to a `sha` for reproducible installs that are immune to force-pushes or tag/branch moves." (same file).
- **Evidence of use.** None read.

### 3.5 Gemini CLI extensions

Source: `google-gemini/gemini-cli`, `docs/extensions/` [clone, in part].

- **Contents.** Extensions "package prompts, MCP servers, custom commands, themes, hooks, sub-agents, and agent skills" (`index.md`, first 8 lines). Manifest `gemini-extension.json` in the root directory, with `version` and `contextFileName`; hooks "in a `hooks/hooks.json` file within your extension directory"; skills as `skills/<name>/SKILL.md` (`reference.md`, keyword lines and lines 262 to 274).
- **Install and update.** `gemini extensions install <source> [--ref <ref>] [--auto-update] [--pre-release] [--consent] [--skip-settings]`; "Gemini CLI creates a copy of the extension during installation. You must run `gemini extensions update` to pull changes from the source." (`reference.md`, lines 10 to 30).
- **Pinning.** "Users can optionally depend on a specific branch, tag, or commit using the `--ref` argument." (`releasing.md`, lines 60 to 82).
- **Evidence of use.** A public gallery that "automatically indexes public extensions" carrying the GitHub topic `gemini-cli-extension` (`releasing.md`, lines 10 to 32). The gallery was not opened; no count.
- **Other hosts.** None found: the manifest is Gemini's own, and the search for the Agent Plugins schema in this repository returned nothing. The skills inside an extension are in the shared skill format.

## 4. Installers that write to many hosts

### 4.1 `npx skills` (Vercel Labs)

Source: `vercel-labs/skills` [clone]; package version 1.9.1 by its `package.json`.

- **Install.** `npx skills add owner/repo`, optionally `--skill <name> -a <agent>`; sources include GitHub shorthand, GitLab and Azure Repos URLs and SSH git hosts (`docs/commands.md`, keyword lines). Project scope by default, `-g` for the user; a symlink from each host's directory to one copy (marked recommended) or copies with `--copy` (same file).
- **Hosts.** `docs/agents.md` holds a table of host, flag, project path and user path with 66 rows, some naming several hosts (counted; first 14 lines and five rows read). Rows read: Claude Code to `.claude/skills/`; Cursor, Gemini CLI, GitHub Copilot and Codex to `.agents/skills/`.
- **Pinning.** "Pin a release tag or full commit": `npx skills add owner/repo@v1.2.3 --skill my-skill` (`docs/commands.md`). `skills-lock.json` "records a `computedHash` for each project skill" (SHA-256 over the installed files) and, for a git source, "the `commit` the skill came from"; `skills install` then fetches "that commit, not the latest commit on `ref`" (`README.md`, lines 80 to 115). The README's command table labels restoring from the lock file `npx skills experimental_install` (keyword lines).
- **Update.** `npx skills check`, `npx skills update` (`docs/commands.md`, keyword lines).
- **Checks.** It installs what the skill folder holds, scripts included. Nothing read says it runs them.
- **Bears on kernel principle 11.** "The CLI collects anonymous usage data. Set `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` to disable telemetry and security-audit requests." (`README.md`). Repository and skill identifiers are sent for repositories "that GitHub positively confirms are public"; "Other remote source types may include source and skill identifiers in install telemetry" (`docs/troubleshooting.md`, keyword lines).
- **Evidence of use.** A public directory site is linked from the README; the session's network layer refused it. No count read. One use seen: skillsaw's README tells readers to run `npx skills add stbenjam/skillsaw` (lines 40 to 57) [clone].

### 4.2 `gh skill` (GitHub CLI)

Source: `cli/cli`, `pkg/cmd/skills/` [clone]: `install/install.go` lines 88 to 150, `update/update.go` lines 81 to 106, `skills.go` keyword lines.

- **Status.** The command's short text is "Install and manage agent skills (preview)", and its long text ends "subject to change without notice."
- **Install.** A GitHub repository in `OWNER/REPO` form, a skill name, `--agent` and `--scope`, or `--dir`. "At project scope, several agents (including GitHub Copilot, Cursor, Codex, Gemini CLI, Antigravity, Amp, Cline, OpenCode, and Warp) share the `.agents/skills` directory." Skills are found "using the `skills/*/SKILL.md` convention defined by the Agent Skills specification".
- **Pinning.** Without a version the command resolves "1. Latest tagged release in the repository 2. Default branch HEAD". "To pin to a specific version, either append `@VERSION` to the skill name or use the `--pin` flag. The version is resolved as a git tag or commit SHA."
- **Update.** `gh skill update` compares "the local tree SHA (from `SKILL.md` frontmatter) against the remote repository"; "Pinned skills ... are skipped with a notice." "Installed skills have source tracking metadata injected into their frontmatter", so the installed file differs from the published one.
- **Publish.** `gh skill publish --dry-run` "to validate without publishing" (`publish/publish.go`, keyword lines; the rest of the command was not read).
- **Evidence of use.** It ships inside the GitHub CLI. No count read.

### 4.3 APM, Agent Package Manager (Microsoft)

Source: `microsoft/apm` [clone]: `README.md` lines 1 to 140, `docs/src/content/docs/reference/targets-matrix.md` first 80 lines, `ADOPTERS.md` in full. Version 0.39.0 by `pyproject.toml`. No program source was read; everything here is the project's own description.

- **What it is.** "One manifest, one lockfile and one org policy for the skills, plugins and MCP servers your agents load". Hosts named in the README: GitHub Copilot, Claude Code, Grok Build, Cursor, OpenCode, Codex, Gemini CLI, Windsurf, Kiro.
- **Install and pinning.** Dependencies are declared in `apm.yml`; "`apm install` writes each one in every harness's own format and records the exact commit, plus a SHA-256 hash of every file it wrote, in `apm.lock.yaml`." "No account and no registry: packages come from git." Publishers "tag a release and consumers pin `your-org/your-package#v1.2.0`; fixes reach them as Dependabot or Renovate pull requests". "`apm install --frozen` installs exactly what the lockfile records".
- **Checks.** The targets matrix marks event handlers ("hooks") as deployed for copilot, claude, cursor, codex, gemini, antigravity, windsurf and kiro, and not for grok-build or opencode. So APM carries handlers by writing each host's own format, not through a shared one. "`apm approve` records, in `apm.yml`, which packages may deploy executables". The README adds: "APM governs what gets installed; your harness governs what runs."
- **Evidence of use.** `ADOPTERS.md` lists nine organisations or projects, each marked "Production" (ENCAMINA, EPAM, Grupo Universal, Lloyds Banking Group, oh-my-agent, PRODYNA SE, Sopra Steria, Supermodular, WTW). The file says an entry is made by form or pull request and "records usage, not endorsement"; nobody outside the project is shown to verify it. skillsaw ships an `apm.yml` naming five targets (first 15 lines) [clone].

### 4.4 rulesync

Source: `dyoshikawa/rulesync` [clone]: `README.md` lines 1 to 75 and keyword lines, `docs/guide/declarative-sources.md` lines 1 to 140 (long lines cut at 420 characters) and keyword lines after that. Version 43.16.0 by `package.json`.

- **What it is.** "A Node.js CLI tool that automatically generates configuration files for various AI development tools from unified AI rule files." Its README table of tools has columns for rules, ignore, mcp, commands, subagents, skills, hooks, permissions and checks (header row read; the rows were not).
- **Fetching a rule set from another repository.** "Rulesync can fetch rules, skills, commands and subagents from external repositories using the `install` command": sources are declared in `rulesync.jsonc`, then `rulesync install && rulesync generate`. A source may be a GitHub repository, any git remote, or (marked experimental) an npm-compatible registry.
- **Pinning.** A source may carry a ref (`owner/repo@v1.0.0:path/to/skills`). "Each source's ref is resolved to a commit SHA and stored in `rulesync.lock`"; `--frozen` will "Fail if a lockfile is missing or does not cover declared sources"; `--update` re-resolves.
- **Checks.** Deliberately not from a remote source: "MCP servers, hooks, and permissions cannot be installed from `sources`. Installing them from a remote source would let that source run commands on each developer's machine or widen what agents may do without asking". The guide's alternative is a shared tree checked out at a specific commit that the adopter reviews, which `--frozen` "does not fetch or verify".
- **Evidence of use.** None read. The README carries an npm downloads badge, which is an image link this session did not open.

## 5. Instruction-file conventions (prose only)

- **AGENTS.md.** "a simple, open format for guiding coding agents" (`agentsmd/agents.md`, `README.md`, first 25 non-blank lines) [clone]. It is one Markdown file in the repository that adopts it; the part of the README read shows no manifest, no version field and no install step. The site's source says it is "used by over 60k open-source projects" and names the "Agentic AI Foundation" (`pages/_app.tsx`, `components/AboutSection.tsx`, keyword lines); these are the project's own claims. Hosts checked from their own files: Claude Code, "in a project with no CLAUDE.md, Claude Code reads AGENTS.md instead" (`CHANGELOG.md`, line 4805) [clone]; Gemini CLI's documentation shows `AGENTS.md` among `context.fileName` values (`docs/cli/gemini-md.md`, line 105) [clone]; Codex has a one-line documentation stub for it (above). It ships no check and has no pin: a rule set carried this way is a copy inside someone else's file.
- **Ruler.** "a **single source of truth** for all your AI agent instructions, automatically distributing them to the right configuration files"; its README carries the notice "Beta Research Preview" (`intellectronica/ruler`, `README.md`, first 30 non-blank lines and keyword lines) [clone]. A search of the README for "fetch", "git url" and "lock" found nothing about fetching a rule set from another repository; the rest of the README was not read.

## 6. Carriers for a check that runs outside any session

These are not agent formats. They are listed because the ticket names "plain CLI or CI action, package registries", and because the map's notes say a guard is a mechanism outside any session.

- **GitHub Action.** A workflow in the adopting repository names an action by reference. GitHub's documentation source: "Pin actions to a full-length commit SHA ... This helps mitigate the risk of a bad actor adding a backdoor to the action's repository"; "Pin actions to a tag only if you trust the creator" (`github/docs`, `content/actions/reference/security/secure-use.md`, lines 141 to 150) [clone]. It runs on the workflow's runner whatever agent host wrote the change, and reaches only repositories hosted on GitHub.
- **pre-commit hook.** The adopting repository lists a hook repository and `rev`, "the revision or tag to clone at"; `pre-commit autoupdate` moves it, and `--freeze` will "Store "frozen" hashes in `rev` instead of tag names" (`pre-commit/pre-commit.com`, `sections/plugins.md` and `sections/cli.md`, keyword lines) [clone]. It runs on the committer's machine, so a session that commits can skip it; that limit is this session's reasoning, not a statement read in the source.
- **Command-line program from a package registry.** Pinned by exact version at the call (`npx package@version`, `uvx package==version`), as the Agent Skills scripting guide advises (Section 1) and as skillsaw's own skill instructs (below).

**Two existing checkers ship through several carriers at once** [clone]:

- *skillsaw.* A Python package run with `uvx skillsaw` (`README.md`, lines 58 to 68); a GitHub Action whose `version` input is the "PyPI version of skillsaw to install" (`action.yml`, first 14 lines); a pre-commit hook pinned by `rev: v0.12.1  # or a full commit SHA` (`.pre-commit-hooks.yaml`, first 15 lines); a root `plugin.json` naming the Agent Plugins 1.0.0 schema (in full); `.claude-plugin/` with `plugin.json` and `marketplace.json`, and a `.codex-plugin/plugin.json` (listing); six skill folders under `skills/` (listing); an `apm.yml` (first 15 lines).
- *agnix.* `npx agnix .`, `npm install -g agnix`, `cargo install agnix-cli`, a Homebrew tap, a GitHub Action used as `agent-sh/agnix@v0` (`README.md`, keyword lines; `@v0` is a moving tag, not a pin); a `.pre-commit-hooks.yaml` (first 14 lines); `plugin/` and `skills/` folders (listing).

**The layout in one of them, read:** `skills/skillsaw-lint/SKILL.md` (first 45 of 91 lines) holds no checking code. Its folder holds only `SKILL.md`. It tells the session to "Run the skillsaw CLI for every step below", to look for "a pinned version before installing", and to use `uvx skillsaw==<version>`. So the deciding code is one command-line program and the skill is prose that tells a session how to call it at a pinned version. agnix's skill and plugin folders were listed, not read, so the same is not shown for agnix.

**One plugin published to two hosts from one source** [clone]: pstack in `cursor/plugins`. Cursor installs `pstack/`; "claude code installs a generated copy of pstack ... from `harness/pstack/`"; after a change "run `node scripts/generate-pstack-harness-trees.mjs` ... and commit the result. ci fails while the generated copy is out of date"; "a step that needs a cursor-only feature ... is skipped with a one-line note"; and "claude code leaves auto-update off for third-party marketplaces, so pstack stays on the version you installed" (`pstack/README.md`, lines 10 to 36). The same repository carries a `.claude-plugin/marketplace.json` whose pstack entry points at `./harness/pstack/claude-code` (first 700 bytes), and that folder holds both a root `plugin.json` and a `.claude-plugin/plugin.json` (file search). So a vendor that sits on the shared standard's steering committee ships a generated second copy and an adapter to reach a second host.

## 7. What this means for the handbook's rule set (this session's reading, not a decision)

- The handbook's first reading level is prose that loads on demand, which is what a skill is. A folder of skills inside an Agent Plugins 1.0.0 package is the widest carrier found for that prose: two hosts' own files say they read the package format (Codex, Copilot), one host's own plugins are published in it (Cursor), and the skill format inside is read from `.agents/skills` or `.claude/skills` by more. Claude Code needs its own catalog file and reads its own manifest path.
- A script shipped in a skill is a check only if the session runs it. By the handbook's own order of trust (kernel principle 15) that is an instruction asking for a check, not a check. The carriers that run a check without the session's consent are the host event handlers (not portable in a published release) and the carriers of Section 6 (portable, outside the host).
- No format read gives a single pin that holds on every host. Pinning is per catalog (`sha`), per installer (lock file) or per call (`@version`). An adopter on two hosts would hold two pins unless one installer writes both.
- Every format read fetches from a git repository or a registry, and several write into the adopting repository (`.agents/skills`, lock files). The map rules out "an audit that changes the repository it reads"; installing a package into a repository is a write by the installer, before any audit runs. Whether that counts is a question for the owner (Section 11).
- All of this is reading. Which of these formats loads the handbook's text on which host is not known until it is tried.

## 8. Looked for and not found

- A published, non-draft cross-host format for event handlers. Found only the Agent Plugins 1.1.0 working draft.
- A cross-host catalog standard. The Agent Plugins 1.0.0 text does not use the word "marketplace"; each host has its own catalog file, though Codex and Copilot CLI also look at `.claude-plugin/marketplace.json`.
- A version or pin field in the Agent Skills specification. Not there; version is free metadata.
- First-party evidence that Claude Code or Gemini CLI reads a root `plugin.json` in the Agent Plugins format. Claude Code's manifest reference, its changelog, and Gemini CLI's `docs/` and `packages/` were searched and returned nothing. Not found is not the same as absent: Claude Code's program source is not public.
- First-party evidence that Claude Code reads `.agents/skills`. Not in the changelog; not in the part of the skills page the extract covered.
- A pin field in Cursor's catalog schema. The schema, read in full, has none.
- Install or download counts for any format. None is in the repositories read; `api.npmjs.org` and `skills.sh` were refused by the network layer, and the GitHub API for repositories outside this one was refused, so star counts were not read either.
- A signed or attested package in any of the agent formats. `FUTURE_CONSIDERATIONS.md` of Agent Plugins lists origin and integrity as future work. `codex-rs/core-plugins/src` has a file named `remote_bundle_signing_key_cache_tests.rs` (listing only, not read).
- A rule set comparable to the handbook's (rules about agent setups, with checks) already shipped in one of these formats, other than the two linters above. Not searched for beyond what the earlier audit research (issue 23) named.

## 9. Not read, or not verified

- OpenAI's Codex documentation pages for skills, plugins and AGENTS.md (the repository only links to them). Codex facts come from program source read by keyword, which shows that a path or field exists in code, not how the released program behaves. Codex's install and update commands were not read.
- Cursor's documentation and program. Cursor facts come from its plugins repository only.
- VS Code's "Agent Plugins authoring reference", which GitHub's documentation links to.
- Claude Code's documentation beyond four pages: "Create a marketplace" and "Host and maintain a marketplace" (whole returned text read), "Marketplace reference" (the "Plugin sources" section only), "Plugin manifest reference" (the "Manifest file" section and keyword lines). The skills page was read only as a model-written extract of its first 100,000 characters. The plugin loading, dependencies, organisation and hooks pages were not read.
- `api.npmjs.org` and `skills.sh`: refused by the network layer (HTTP 403 from the proxy).
- The Agent Plugins 1.1.0 draft beyond its status line, headings and keyword lines. Lines 301 to 399 of the 1.0.0 text.
- APM beyond its README, the head of its targets matrix and its adopters file. rulesync beyond the parts named in Section 4.4. Ruler beyond the head of its README.
- agnix's skill and plugin folders (listed only). Five of skillsaw's six skills.
- The Model Context Protocol registry as a carrier (a tool server could expose rules and checks). Not opened.
- Other hosts' own formats (OpenCode, Goose, Amp, Kiro, Windsurf, Junie and the rest of the 46). Their support for the skill format rests on the standard's own showcase list and on the installers' tables.
- GitHub reusable workflows and GitHub's own count of public actions.
- Nothing was installed or run. No claim here says a package loads on a host.

## 10. Statements in `HANDOFF.md` this research bears on

`HANDOFF.md` [local, in full] says nothing about packaging beyond the open item "The audit itself, read-only first." Nothing in it is shown wrong by these findings.

## 11. New questions

- Does installing the handbook's package into an adopter's repository (files under `.agents/skills`, a lock file) fall under "an audit that changes the repository it reads", or is the ruled-out thing only a change made by the audit run itself?
- Is the audit's deciding code one command-line program with prose wrappers that call it at a pinned version (the layout read in skillsaw), or prose procedures a session follows? The packaging choice follows from this, not the other way round.
- Which hosts must the first release run on? Agent Plugins 1.0.0 has first-party evidence for Codex and Copilot only; Claude Code needs its own catalog file and reads its own manifest path, and pstack's generated second copy shows one vendor's cost of reaching it.
- Who holds the pin: the adopter's lock file, the handbook's catalog `sha`, or the call (`@version`)? This decides what "which version of the rules produced this finding" can mean in a field record.
- An installer that sends usage data by default (`npx skills`) meets kernel principle 11 and the private-by-default rule of the feedback record. Is recommending it acceptable, and with which switches?
- rulesync refuses to install event handlers and tool servers from a remote source, on the ground that the source could then run commands on the adopter's machine. Does the handbook's package take the same line (prose and a pinned outside program only), or ship handlers?

## 12. Table

"Can ship checks" answers whether the format can carry executable checking code. The note says who decides that it runs. Every cell rests on the section named in the first column; nothing in the table was run.

| Format | Hosts that read it | Can ship checks (yes/no) | Install and update path | Pinning | Evidence of use |
|---|---|---|---|---|---|
| Agent Skills, `SKILL.md` folder (Section 1) | By the standard's own showcase file, 46 named clients (counted, a claim). Checked from the host's own files: GitHub Copilot, Codex, Gemini CLI, Claude Code. Shared project path `.agents/skills` (not found for Claude Code, which uses `.claude/skills`) | Yes: `scripts/`. Run only when the session chooses to | None defined by the specification. Copy the folder, or use an installer (rows below) | None defined; `version` is free metadata | The 46-entry showcase; four installers target it; no counts read |
| Agent Plugins 1.0.0, root `plugin.json`, `skills/`, `mcp.json` (Section 2) | Checked: Codex (program source), GitHub Copilot (documentation source). Cursor publishes two of its own plugins in it. Nothing found for Claude Code or Gemini CLI | Yes, through scripts in the skills inside. No for event handlers the runtime runs (1.1.0 working draft only) | Not defined by the specification; each host's catalog | `version` field (semantic versioning recommended); the fetch pin is the host's | Steering committee from Amazon, Cursor, Microsoft, OpenAI, Vercel; seen in pstack, origin-apps, skillsaw; no counts read |
| Claude Code plugin, `.claude-plugin/` (Section 3.1) | Claude Code. Its manifest and catalog paths are also read by Copilot CLI, and its catalog path by Codex | Yes: event handlers run by the runtime, plus skills with scripts | `claude plugin marketplace add`, `claude plugin install name@catalog`; `claude plugin update`; background auto-update off by default for a catalog a user adds | Catalog entry `ref` and full `sha`; `sha256` for an archive; `#ref` on the catalog; `engines` range in the manifest | Official catalog of 317 entries, 261 with a `sha` (counted); the file is being phased out for third parties |
| Cursor plugin, `.cursor-plugin/` (Section 3.2) | Cursor. Its catalog path is also read by Codex | Yes: `hooks`, skills with scripts (schema property names and file search; contents not read) | `/add-plugin name`; update path not found | None: the catalog schema, read in full, has no pin field | Catalog of 160 entries (counted); no install counts |
| Codex plugin, `.codex-plugin/` or an Agent Plugins manifest (Section 3.3) | Codex | Yes by file names and a third party's README; not read | Catalog at `.agents/plugins/marketplace.json` and three other paths; commands not read | Git source `ref_name` and `sha`; an npm source with `version` | None read |
| GitHub Copilot plugin (Section 3.4) | Copilot CLI, VS Code, Copilot app, cloud agent; components differ by surface | Yes: `hooks.json`, skills with scripts | `copilot plugin marketplace add`, `copilot plugin update`; auto-update for the built-in catalog, opt-in for others | Catalog entry `ref` and full 40-character `sha` | None read |
| Gemini CLI extension, `gemini-extension.json` (Section 3.5) | Gemini CLI only | Yes: `hooks/hooks.json`, skills with scripts | `gemini extensions install <GitHub URL or path>`; `gemini extensions update`; `--auto-update` | `--ref` branch, tag or commit | A public gallery indexed by GitHub topic; not opened, no count |
| `npx skills` installer (Section 4.1) | Writes skill folders for 66 table rows of hosts (counted) | Carries the skill's scripts; nothing read says it runs them | `npx skills add owner/repo`; `npx skills update`; sends usage data unless switched off | `owner/repo@tag-or-commit`; `skills-lock.json` with commit and SHA-256 content hash | Version 1.9.1; directory site refused; one use seen (skillsaw); no counts read |
| `gh skill` installer, preview (Section 4.2) | Writes skill folders for many hosts; `.agents/skills` shared by nine named | Carries the skill's scripts; nothing read says it runs them | `gh skill install OWNER/REPO SKILL`; `gh skill update` | `--pin` or `@VERSION`, a git tag or commit SHA; pinned skills skipped on update | Ships inside the GitHub CLI, marked preview; no counts read |
| APM, `apm.yml` and `apm.lock.yaml` (Section 4.3) | By its own files: Copilot, Claude Code, Grok Build, Cursor, OpenCode, Codex, Gemini CLI, Windsurf, Kiro and others | Yes by its targets matrix: event handlers written in eight hosts' own formats; program not read | `apm install` from git; updates as dependency pull requests | `#tag` in the manifest; lock file with exact commit and per-file SHA-256; `--frozen` | Its own adopters file: nine named, all "Production", self-reported; one use seen (skillsaw) |
| rulesync, `rulesync.jsonc` and `rulesync.lock` (Section 4.4) | Generates each host's own files; hosts in its README table, rows not read | No from a remote source: handlers, tool servers and permissions are refused by design. Prose, skills, commands and subagents only | `rulesync install` then `rulesync generate`; `--update` | `@ref` on the source; commit SHA in the lock file; `--frozen` | Version 43.16.0; no counts read |
| AGENTS.md, one file in the adopting repository (Section 5) | Checked: Claude Code (when no `CLAUDE.md`), Gemini CLI (configurable), Codex (stub). The site lists more | No | Copy text into the file; no update path | None | The project's own claim of over 60,000 open-source projects |
| Ruler (Section 5) | Generates each host's own instruction files | No (prose and configuration) | Run the tool inside the adopting repository | None found for a remote rule set in the part read | Not read |
| Command-line program from a package registry (Section 6) | Any host and no host: runs outside the session, or is called by a skill | Yes | `npx pkg@version`, `uvx pkg==version`, global install | Exact version at the call or in a lock file | skillsaw and agnix ship this way; no counts read |
| GitHub Action (Section 6) | None needed; runs in a workflow, for repositories on GitHub | Yes | `uses: owner/repo@ref` in the adopter's workflow; update by editing the reference | Full-length commit SHA (GitHub's own advice); a tag only if the creator is trusted | skillsaw and agnix each ship one; GitHub's totals not read |
| pre-commit hook (Section 6) | None needed; runs at commit on the committer's machine | Yes | Entry in `.pre-commit-config.yaml`; `pre-commit autoupdate` | `rev` tag, or commit with `--freeze` | skillsaw and agnix each ship one; totals not read |

## 13. What the restart kept and changed

The second session opened every source the draft cited. Kept, after re-reading: the structure, the claims of Sections 1, 2, 3.3, 3.4, 3.5, 4.1 and 4.2, the catalog counts of Section 3.1, and the table's columns. Changed:

- **Wrong in the draft, corrected.** rulesync was described as not fetching a rule set from another repository at a pinned version; its guide shows it does, with a lock file, and that it refuses remote handlers (now Section 4.4). The security-guidance handler file was cited without its repository; it is in `claude-plugins-official`. skillsaw has six skill folders, not five, and also ships a pre-commit hook and a Codex manifest. The `npx skills` host table has 66 rows, not "about 68". The Cursor "about 60 plugins" figure came from a partly read README table; the catalog has 160 entries.
- **Stronger than the draft, because more was read.** Cursor's catalog schema was read in full, so "no pin found in the part read" became "no pin field". Claude Code's catalog documentation, which the draft recorded as refused, was reached this time, so install, update and pin behaviour now rest on the documentation and not on a third party's README. The Agent Plugins 1.0.0 text was read almost whole, not a fifth of it. Gemini CLI was added as a fourth host checked for the skill format. The "thin wrapper" layout, which the draft inferred from a listing, was read in one skillsaw skill.
- **Added.** APM's targets matrix and adopters file. Copilot CLI reading Claude Code's manifest path. The inference about an Agent Plugins folder in a Claude Code catalog, marked as an inference.
- **Removed.** The draft's note that the map was out of date about the library-check workflow; the map now states that the workflow is on `main`.
