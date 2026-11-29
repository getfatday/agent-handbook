# Licences for a handbook of text plus tools, written by AI sessions from extracted sources

Research for the ticket "Which licences fit a handbook of text plus tools, written by AI sessions from extracted sources?" (issue 26, map issue 20). Written 2026-11-28.

**This is not legal advice.** It reports what licence texts, their stewards' own guidance, a statute, an agency and one court opinion say, and how each was read. It picks no licence and states no conclusion about what the owner should choose. The session that wrote it is a language model, not a lawyer. Several of the legal sources were read only through a model-written extract (marked below); nothing here should be relied on for a legal decision without reading the originals or asking counsel.

**Status of this file.** Reading only. Nothing was installed or run except two counting scripts of this session over the repository's own files. The file is on a throwaway branch and is not part of the library.

## 1. How sources were read

Every claim carries one of these marks.

- **[clone]** The steward's or project's own public repository, cloned under `/home/claude/ext/licences/` on 2026-11-28 without checkout, single files displayed with `git show`. "In full" means the whole file was displayed; "part" means the named sections or the lines matching a search, and the claim is limited to those.
- **[web extract]** A page requested through the session's fetch tool, which returned a model-written answer with short quotations, not the page. Quotations under this mark are as the tool gave them and were not compared with the page. Wording between the quotations is the tool's paraphrase.
- **[search title]** Only the title of a search result was seen. The page was not opened.
- **[local]** A file of this repository at `origin/main` commit `a7d73a1`, read in the worktree.
- **[count]** A script count over files that were not read line by line (method in Section 8).

Commits read:

| Repository | Commit | Commit date | Files displayed |
|---|---|---|---|
| `spdx/license-list-data` (licence list version `4103e93`, release date 2026-11-25) | `cc4fe1a` | 2026-11-25 | `text/MIT.txt`, `text/MIT-0.txt` in full; `text/CC-BY-4.0.txt` preamble, Sections 1, 2, 3, 5; `text/CC-BY-SA-4.0.txt` Sections 1 (part), 2, 3; `text/CC0-1.0.txt` in full; `text/Apache-2.0.txt` definition of "Contribution", Sections 2 to 9. `GFDL-1.3`, `BSD-3-Clause`, `0BSD` extracted, not read. |
| `github/choosealicense.com` | `b851d0a` | 2026-11-20 | `no-permission.md`, `non-software.md`, `community.md`, `LICENSE.md` in full; README licence section; front matter of `_licenses/{mit,mit-0,apache-2.0,cc-by-4.0,cc-by-sa-4.0,cc0-1.0}.txt` |
| `github/docs` | `6dd875c` | 2026-11-27 | `licensing-a-repository.md` in full; Terms of Service Sections D.3 to D.9; README licence section; heads of `LICENSE`, `LICENSE-CODE` |
| `github/opensource.guide` | `e7ac98e` | 2026-09-30 | `notices.md` first 30 lines; `_articles/legal.md` lines 84 to 131 and keyword lines; README licence section |
| `apache/www-site` | `75ba4a4` | 2026-11-27 | `content/legal/generative-tooling.md` in full. `content/licenses/icla.txt` is a one-line pointer to a PDF; the agreement itself was **not read** |
| `torvalds/linux` | `946d9ed` | 2026-11-28 | `Documentation/process/submitting-patches.rst` section "Sign your work"; `coding-assistants.rst` in full; `generated-content.rst` first 110 lines |
| `fsfe/reuse-website` | `c4d3981` | 2026-11-19 | `site/content/en/spec-3.3.md` first 90 lines; `faq.md` three passages |
| `mdn/content` | `f57bb8c` | 2026-11-29 | `LICENSE.md` headings and first 40 lines |
| `kubernetes/website` | `38552b3` | 2026-11-27 | head of `LICENSE`; keyword search of `CONTRIBUTING.md` and `README.md` |
| `OWASP/CheatSheetSeries` | `f9bd7a9` | 2026-11-29 | head of `LICENSE.md`; `CONTRIBUTING.md` "Use of AI" |
| `agentskills/agentskills` | `83021e2` | 2026-11-04 | head of `LICENSE`; README and `CONTRIBUTING.md` keyword lines |
| `modelcontextprotocol/modelcontextprotocol` | `df96e7b` | 2026-11-28 | first 40 lines of `LICENSE`; `CONTRIBUTING.md` lines 180 to 196; `AI_POLICY.md` in full |
| `rust-lang/book` | `c976903` | 2026-11-25 | `COPYRIGHT` in full; `CONTRIBUTING.md` licensing lines |
| `agentsmd/agents.md` | `d001185` | not noted | head of `LICENSE` |
| `mattpocock/skills` (clone already at `/home/claude/ext/pocock-skills`) | `bbadaa6` | 2026-11-27 | `LICENSE` in full |

Web pages, all **[web extract]**: Federal Register 88 FR 16190 (govinfo.gov copy); Copyright Office NewsNet issue 1060; *Thaler v. Perlmutter* on law.justia.com; 17 U.S.C. 102 and 107 (govinfo.gov, 2024 edition); creativecommons.org/faq (two windows of 100,000 characters of a 179,715-character page; the tool said the first window was cut before the AI section's answers); wiki.creativecommons.org/CC0_FAQ; Anthropic Consumer Terms of Service (anthropic.com/legal/terms).

## 2. The answer in brief

- **Common pairings.** Of ten public documentation-plus-code repositories read (a hand-picked sample), six split by kind of material (text under a Creative Commons licence, code under MIT, Apache-2.0 or CC0), two carry one Creative Commons licence file, and two carry software licences for everything (one of them a dual licence for a book). GitHub's licence site says both routes are open: a software licence "can be also used for non-software works", and a mixed project "can include multiple licenses, as long as you are explicit about which license applies to each part".
- **Contributor.** On GitHub, a contribution to a repository that carries a licence notice is under that licence by the Terms of Service (D.6), with no extra step. A sign-off (DCO) adds a per-commit certification of the right to submit; a contributor agreement adds whatever it says (the Apache one was not read). The Linux kernel's own rule is that an AI agent must not add the sign-off line; only a person can.
- **AI authorship (United States).** As read through extracts: the Copyright Office says copyright protects only "the product of human creativity", that prompts alone do not make the user the author of the output, and that a person's creative selection, arrangement or modification can be protected, case by case, for the human-authored parts only. The D.C. Circuit held in March 2025 that a work must be "authored in the first instance by a human being". How much of this library is human-authored in that sense is a question of fact this session cannot answer. Every licence on the short list grants only the rights the licensor has; none says what it does for text in which there is no copyright.
- **Quotation.** A count found 5,841 words inside quotation marks among 422,851 words (1.4%); the longest strings that may be a source's wording are 28, 25 and 24 words; the library has no `<blockquote>` element. The count cannot see unmarked close paraphrase, and the sources pages say wording "was not compared with the original pages". No licence of any quoted source was checked.
- **MIT material.** If any part of the MIT-licensed skill repository is carried in, the MIT text has one condition: its copyright notice and permission notice go "in all copies or substantial portions". Nothing from that repository is in this repository now.

## 3. Where the repository stands with no licence

- GitHub's documentation: "without a license, the default copyright laws apply, meaning that you retain all rights to your source code and no one may reproduce, distribute, or create derivative works from your work." [clone, `github/docs` `licensing-a-repository.md`, in full]
- GitHub Terms of Service D.5: by making a repository public "you grant other Users a nonexclusive, worldwide license to use, display, perform and reproduce (by forking) Your Content through the Service as permitted by GitHub's functionality." [clone, `github/docs`, Terms D.3 to D.9]
- choosealicense.com adds that site terms and copyright limitations are not "sufficient for the kinds of collaboration that people usually seek on a public code host", and "Once the work has other contributors (each a copyright holder), 'nobody' starts including you." [clone, `no-permission.md`, in full]
- The Open Source Guides: "if you neglected to license your project from the start, adding a license is effectively the same as changing licenses"; a sole contributor "can add or change to whatever license you or your company wants to", otherwise other copyright holders may have to agree. [clone, `github/opensource.guide` `_articles/legal.md` lines 84 to 92]
- All fifteen commits on `origin/main` have the author name "Claude" (thirteen) or the owner's (two); twelve carry a `Co-Authored-By` line naming a model; none carries `Signed-off-by`. [local, `git log`] No outside person has a commit.

## 4. What is in common use for documentation and code together

Statements of the projects' own files. This is a sample chosen by this session (large documentation projects and projects in the agent field), not a survey; no count across GitHub was read.

| Project | Text | Code | Source |
|---|---|---|---|
| GitHub Docs | CC BY 4.0 ("documentation and content in the assets, content, and data folders") | MIT (`LICENSE-CODE`) | [clone, README licence section] |
| choosealicense.com | CC BY 3.0 Unported | MIT | [clone, README licence section] |
| Open Source Guides | CC BY 4.0 | CC0-1.0 ("Code, including source files and code samples if any in the content") | [clone, `notices.md`] |
| MDN content | CC BY-SA 2.5 ("All prose content") | CC0 for code examples added on or after 20 August 2010; MIT before | [clone, `LICENSE.md` headings] |
| Agent Skills | CC BY 4.0 (documentation) | Apache-2.0 ("code and specification files") | [clone, README, `CONTRIBUTING.md`] |
| Model Context Protocol | CC BY 4.0 ("Documentation contributions (excluding specifications)") | Apache-2.0 for code and specification; older contributions stay MIT until their authors consent | [clone, `LICENSE` first 40 lines] |
| Kubernetes website | CC BY 4.0 (one `LICENSE` file) | not stated separately in what was read | [clone, head of `LICENSE`] |
| OWASP Cheat Sheet Series | CC BY-SA 4.0 (one `LICENSE.md`) | not stated separately in what was read | [clone, head of `LICENSE.md`] |
| The Rust book | "Apache License, Version 2.0 ... or the MIT license ..., at your option" for the whole repository | same | [clone, `COPYRIGHT` in full] |
| AGENTS.md | MIT (one `LICENSE`) | same | [clone, head of `LICENSE`] |

Steward guidance on the split:

- choosealicense.com, "Non-Software Licenses": "Open source software licenses can be also used for non-software works and are often the best choice, especially when the works in question can be edited and versioned as source." On documentation: "If you use different licenses for your software and its documentation, be sure to specify that source code examples in the documentation are also licensed under the software license." On mixed projects: "you can include multiple licenses, as long as you are explicit about which license applies to each part of the project." [clone, `non-software.md`, in full]
- Creative Commons FAQ: "We recommend against using Creative Commons licenses for software." [web extract] choosealicense.com marks CC BY 4.0 and CC BY-SA 4.0 "Not recommended for software." [clone, licence front matter]
- The CC0 FAQ (wiki, last edited 28 September 2016 by the extract): CC0 "is suitable for dedicating your copyright and related rights in computer software to the public domain"; it "has not been approved by the Open Source Initiative" and "does not license or otherwise affect any patent rights you may have". [web extract]
- GitHub's licence detection reads one `LICENSE` file; where a repository has "multiple licenses or other complexity" the licence may not show, and GitHub suggests to "simplify your _LICENSE_ file and note the complexity somewhere else, such as your repository's _README_ file." [clone, `licensing-a-repository.md`]
- The REUSE specification 3.3 is an existing, published method for stating a licence per file: licence texts in a `LICENSES/` directory, an SPDX identifier in or beside every file. [clone, `spec-3.3.md` first 90 lines; the rest of the specification was not read]

What this repository holds, for the split: text as HTML and Markdown under `library/` and `research/`; five Python programs under `tools/`; one workflow file. Some HTML manuals hold inline SVG figures (`<svg` appears in seven of twelve manuals, [count]). The HTML pages carry their own markup and styling, so "text" and "code" are not cleanly separate files in every case.

## 5. Short list of workable choices

"Workable" here means only: a published licence or pairing that at least one project in Section 4 uses for text and code together, or that a steward names for the purpose. Order is not preference. Under "permits" and "requires", the words are the licence text's or its steward's summary; under "leaves uncertain" are the points the sources read do not settle. Section 7 (authorship) applies to every row and is not repeated in each.

### A. CC BY 4.0 for the text, MIT for the tools

- **Permits.** Text: to "reproduce and Share the Licensed Material, in whole or in part" and to "produce, reproduce, and Share Adapted Material", worldwide, royalty-free, irrevocable (Section 2(a)(1)). Tools: to "use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies". [clone, SPDX texts]
- **Requires of a reuser.** Text: keep the creator's identification, a copyright notice, a notice referring to the licence and to the warranty disclaimer, and a link to the material "to the extent reasonably practicable"; "indicate if You modified the Licensed Material"; state the licence (Section 3(a)(1)). These may be met "in any reasonable manner based on the medium, means, and context" (3(a)(2)). Tools: "The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software."
- **Does not give.** CC BY: "Patent and trademark rights are not licensed" (2(b)(2)); no warranty (Section 5). MIT: no warranty; no express patent wording.
- **Leaves uncertain.** Where a rule in the text sits beside a script that enforces it, which licence covers a file that is both (the steward guidance asks the project to say). Whether an audit package that quotes rule text into its output or its checks is "Adapted Material" needing attribution: not addressed in anything read. The CC licences are "irrevocable"; the FAQ says the licensor "may stop distributing under the CC license at any time" but existing licensees keep their rights [web extract].

### B. CC BY 4.0 for the text, Apache-2.0 for the tools

- **Permits.** As A for text. Tools: a copyright licence (Section 2) and an express patent licence from each contributor (Section 3), which ends for a party that starts patent litigation over the work.
- **Requires of a reuser.** Tools: give recipients a copy of the licence; "cause any modified files to carry prominent notices stating that You changed the files"; keep copyright, patent, trademark and attribution notices; carry a `NOTICE` file's attributions if one exists (Section 4).
- **Requires of a contributor, by the licence itself.** Section 5: "any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License".
- **Leaves uncertain.** As A. Also: both projects in the agent field that were read (Agent Skills, Model Context Protocol) use this pairing, and the second is part-way through a change from MIT that needs each earlier author's consent; whether matching them matters for carrying this handbook inside their package formats was not researched.

### C. CC BY-SA 4.0 for the text, a software licence for the tools

- **Permits.** As A.
- **Requires of a reuser.** As A, and for adapted text: "The Adapter's License You apply must be a Creative Commons license with the same License Elements, this version or later, or a BY-SA Compatible License" (Section 3(b)(1)); no added terms that restrict the rights granted (3(b)(3)).
- **Leaves uncertain.** Which licences are on Creative Commons' list of BY-SA compatible licences: the list page was **not read**. Whether an adopter who copies rule text into a private repository's instruction file and changes it has made "Adapted Material" that is then "Shared": the condition applies only "if You Share Adapted Material", and what counts was not researched. The project used as an example by the steward is OWASP; MDN uses the 2.5 version.

### D. One software licence for everything (MIT, Apache-2.0, or "MIT OR Apache-2.0")

- **Permits and requires.** As the tools rows of A and B, applied to the text too. Both texts define their subject to include documentation: MIT, "this software and associated documentation files"; Apache-2.0, "Source" form includes "documentation source". [clone, SPDX texts]
- **Steward position.** choosealicense.com says software licences are "often the best choice" for non-software works that "can be edited and versioned as source". One `LICENSE` file is what GitHub's detection expects.
- **Leaves uncertain.** MIT's condition is tied to "copies or substantial portions of the Software"; how that reads for a person who lifts three rules into their own document is not addressed in anything read. Neither text has a rule about marking adapted prose beyond Apache's "modified files" notice.

### E. A public-domain dedication (CC0-1.0 for everything, or CC0-1.0 for text with MIT-0 for tools)

- **Permits.** CC0: the affirmer "waives, abandons, and surrenders all of Affirmer's Copyright and Related Rights", with a fallback licence "for any purpose whatsoever" if the waiver fails in some jurisdiction (Sections 2, 3). MIT-0 is the MIT text with the notice condition removed. choosealicense.com lists no conditions for either. [clone]
- **Requires of a reuser.** Nothing. Attribution cannot be required.
- **Does not give.** CC0: "No trademark or patent rights held by Affirmer are waived" (4(a)); no warranty, and the affirmer "disclaims responsibility for clearing rights of other persons that may apply to the Work" (4(c)).
- **Bears on Section 7.** CC0 is made "to the extent that he or she is an owner of Copyright and Related Rights in the Work". The REUSE FAQ names CC0 as one of two ways to mark files that "may not be copyrightable", the other being "Simply use your regular copyright and license for this file. There is nothing that stops you from 'claiming' copyright over your own works, even if a court might hypothetically find such files uncopyrightable." [clone, `faq.md` passage "uncopyrightable"]
- **Leaves uncertain.** The waiver is "irrevocable". Whether a dedication is wanted for a work whose README measures success by evidence returning, not by credit, is the owner's question, not a fact.

### F. No licence (as now)

Section 3. choosealicense.com suggests that a project that means it should say so: "a copyright notice and statement that you are not offering any license in a prominent place". The README already says "there is no licence and no contribution process. Both are coming." [local]

### Not on the list, and why

- **GNU FDL 1.3.** In SPDX; text extracted, not read. No project in the sample uses it. Not assessed.
- **CC licences with NonCommercial or NoDerivatives.** Not read. choosealicense.com's non-software page names only CC0, CC BY and CC BY-SA as "open" licences.
- **Copyleft software licences (GPL, MPL).** Not read for this ticket; no documentation project in the sample uses one for prose.

## 6. What each route requires of a contributor

- **Nothing beyond the licence ("inbound = outbound").** GitHub Terms D.6: "Whenever you add Content to a repository containing notice of a license, you license that Content under the same terms, and you agree that you have the right to license that Content under those terms. If you have a separate agreement to license that Content under different terms, such as a contributor license agreement, that agreement will supersede." [clone] The Open Source Guides answer "Does my project need an additional contributor agreement?" with "Probably not." [clone, `legal.md` line 96] Agent Skills, Model Context Protocol and the Open Source Guides each state this in their own contributing file ("By contributing, you agree that your contributions will be licensed under ..."). [clone]
- **A sign-off (Developer's Certificate of Origin 1.1).** A line `Signed-off-by: Name <email>` on each commit, by which the person certifies one of: "(a) The contribution was created in whole or in part by me and I have the right to submit it under the open source license indicated in the file"; (b) it is based on earlier work under an appropriate open source licence; (c) it was passed on unmodified by someone who certified (a) to (c); and (d) agrees the record is public and kept. "using a known identity (sorry, no anonymous contributions.)" [clone, kernel `submitting-patches.rst`, the section in full. The text at developercertificate.org was requested and refused; the kernel's copy is what was read.] The Open Source Guides name a bot (`probot/dco`) that enforces it; that tool was not read.
- **A contributor licence agreement.** The Open Source Guides give four cases where one "may" be wanted: express acceptance, a per-commit representation (met by a DCO), a patent grant where the licence has none (naming the Apache ICLA), and a copyleft project that also ships a proprietary version. They also say a CLA "can create administrative work" and "may be perceived as unfriendly". They add that a CLA is one way to have contributors "pre-approve certain license changes". [clone, `legal.md`] The Apache ICLA itself was **not read**; the Apache guidance quoted below describes its Sections 4, 5, 7 and 8.
- **Disclosure of AI use.** Three of the sampled projects require it in the contribution: Agent Skills ("If you are using any kind of AI assistance ... it must be disclosed in the pull request or issue"), Model Context Protocol (`AI_POLICY.md`, the same rule, with an exception for "trivial spacing or typo fixes"), OWASP Cheat Sheets ("it **must** be declared in any pull request"). [clone] These are review rules; none of the three states a licensing reason.
- **AI and the sign-off.** Linux kernel: "AI agents MUST NOT add Signed-off-by tags. Only humans can legally certify the Developer Certificate of Origin (DCO). The human submitter is responsible for: Reviewing all AI-generated code; Ensuring compliance with licensing requirements; Adding their own Signed-off-by tag to certify the DCO; Taking full responsibility for the contribution". [clone, `coding-assistants.rst`, in full] Its companion file asks contributors to say what tools were used, and "If code was largely generated from a single or short set of prompts, include those prompts." [clone, `generated-content.rst`, first 110 lines]
- **AI and a contributor agreement.** Apache Software Foundation, "ASF Generative Tooling Guidance" version 1.0: a contributor under the ICLA "represent[s] that each of your contributions is your original creation (section 5)", and AI-made content "can be contributed if the contributor ensures that" (1) the tool's terms "do not place any restrictions on use of the output that would be inconsistent with the Open Source Definition, and grant the contributor sufficient rights in the output", and (2) at least one of: the output "is not copyrightable subject matter (and would not be even if produced by a human)"; "No third party materials are included in the output"; or third-party materials are used with permission. It recommends a commit token such as "Generated-by:" or "Co-authored-by:" naming the tool. It says "The above text applies to documentation as well." [clone, in full]

This repository's commits already carry a `Co-Authored-By` line naming the model on twelve of fifteen commits, and none carries a sign-off. [local]

## 7. Authorship of AI-written text, United States

All of this section except the Apache and REUSE lines is **[web extract]**: the tool returned short quotations and paraphrase, and the originals were not seen. It is a report of what those extracts say, not a statement of the law.

- **Statute.** 17 U.S.C. 102(a): "Copyright protection subsists, in accordance with this title, in original works of authorship" "fixed in any tangible medium of expression". 102(b): "In no case does copyright protection for an original work of authorship extend to any idea", "regardless of the form in which it is described, explained, illustrated, or embodied in such work"; the extract's paraphrase is that procedures, processes, systems, methods of operation, concepts, principles and discoveries are excluded. [web extract, govinfo.gov 2024 edition]
- **Copyright Office, registration guidance, 88 FR 16190 (16 March 2023).** "it is well-established that copyright can protect only material that is the product of human creativity." Where a system produces the work from a prompt alone, "the 'traditional elements of authorship' are determined and executed by the technology--not the human user." But "a human may select or arrange AI-generated material in a sufficiently creative way", and for modified material "copyright will only protect the human-authored aspects of the work." An applicant for registration is to disclose AI-generated content, and "AI-generated content that is more than de minimis should be explicitly excluded from the application." [web extract, govinfo.gov] The Apache guidance quotes the same passage at greater length, including that the human-authored aspects "are 'independent of' and do 'not affect' the copyright status of the AI-generated material itself." [clone]
- **Copyright Office, "Copyright and Artificial Intelligence, Part 2: Copyrightability" (announced 29 January 2025, NewsNet 1060).** The report itself was **not read** (the request was refused). The announcement, by the extract's paraphrase: existing principles apply; outputs can be protected where a human's expressive contribution is sufficient, such as human-authored work perceptible in the output or creative arrangement or modification; "Writing prompts alone does not qualify"; no change in law recommended. One quotation: "our conclusions turn on the centrality of human creativity to copyright." [web extract] Apache's summary of the same report: "purely AI-generated output is not copyrightable, but works where a human has creatively selected, arranged or modified AI-generated material may be, assessed case by case." [clone]
- **Court.** *Thaler v. Perlmutter*, No. 23-5233 (D.C. Cir., 18 March 2025): "the Copyright Act of 1976 requires all eligible work to be authored in the first instance by a human being." Also: "the human authorship requirement does not prohibit copyrighting work that was made by or with the assistance" [of artificial intelligence; the extract cut the quotation there]. The court did not decide whether the person who built and used the system was himself the author: "that argument was waived before the agency." [web extract, law.justia.com, which the tool said carries the opinion text] Titles of search results say the Supreme Court denied review in March 2026 [search title; no page opened, no primary source read].
- **Apache's own caution.** "Note that whether AI-generated output is copyrightable subject matter is currently unsettled, and the answer may differ between jurisdictions." [clone]
- **The model provider's terms.** Anthropic Consumer Terms of Service, effective 8 October 2025 by the extract: "Subject to your compliance with our Terms, we assign to you all of our right, title, and interest—if any—in Outputs." [web extract] Which terms governed the sessions that wrote this library (consumer, commercial, or another provider's) is not recorded in the repository and was not established; the commercial terms were not read.

What the licence texts say that bears on this:

- CC BY 4.0 and CC BY-SA 4.0 license only "Copyright and Similar Rights that apply to Your use of the Licensed Material and that the Licensor has authority to license" (definition of Licensed Rights), and "where Exceptions and Limitations apply to Your use, this Public License does not apply, and You do not need to comply with its terms and conditions" (2(a)(2)). The preamble: "Licensors should also secure all rights necessary before applying our licenses" and "should clearly mark any material not subject to the license." [clone] The FAQ: "CC licenses should not be applied to works in the worldwide public domain." [web extract]
- The Creative Commons FAQ's AI section, as far as the extract reached, concerns the use of CC-licensed works to build AI systems. The extract found no answer there on applying a CC licence to AI-written text. [web extract; second window of the page]
- MIT and Apache-2.0 texts say nothing about how the work was made. Apache-2.0 defines "Licensor" as "the copyright owner or entity authorized by the copyright owner". [clone]

What the repository records about how the text was made [local]: the README says "The whole library was written by AI sessions under one person's direction"; `HANDOFF.md` describes blind research, a merge by one session, review by another, and fixes directed by a coordinator; the sources pages mark many sections "Synthesis". The repository does not record, part by part, which words or which selection and arrangement are a person's. This session cannot say which parts a court or the Copyright Office would treat as human-authored, and no source read applies the tests above to a body of rules written by sessions under direction.

## 8. Whether the library quotes its sources at a length that limits the choice

**What each sources page says about how sources were read** [local, keyword lines of each `sources.html`, not the pages in full]:

- ARA-001: vendor documentation pages and two community repositories; an open item reads "Confirm the license of the community scripts. The repository has no root LICENSE file."
- ARA-004, ARA-005, ARA-006: "The research threads read [most] sources through a tool that makes summaries"; ARA-004 and ARA-005 add "Wording was not compared with the original pages."
- ARA-007 to ARA-011: "Each page was read through a tool that makes a summary of the page. Figures were taken from those summaries."
- ARA-012: "Each page was read through a tool that returns an account of the page which a small model writes"; one repository (`pstack`) "cloned and read by this session".
- ARA-002 and ARA-003: the keyword search returned no general statement of the reading method; these two pages were not read further.

So, by the library's own account, most of its text was written from model-written summaries, and its writers did not hold the sources' wording.

**Count** [count]. Script: strip markup from every file under `library/`, `research/drafts/` and `README.md`; count strings inside curly or straight double quotation marks (1 to 2,000 characters). Limits: straight quotation marks can be mis-paired; single quotation marks, block-indented text and unmarked copying are not seen; a quoted string may be the library quoting itself, a term, or the owner, not a source.

- 422,851 words in 69 files; 5,841 words inside quotation marks (1.4%).
- Strings of 25 words or more: four. Two (117 and 93 words) are the owner's research prompts in transcripts of sessions 11 and 10. One (28 words, `library/sessions/s8/sources.html`) and one (25 words, `research/drafts/s12b-draft.md`) are the only long strings that may be a source's wording; the next longest in any sources page is 24 words (`s12/sources.html`).
- In the twelve manuals, the longest quoted string is 15 words (ARA-010); no manual has a quoted string of 25 words or more.
- `<blockquote>` and `<q>` elements: none in any file. Markdown quote lines (`> `): one, in `README.md`, the status note.

**What was not checked.** Whether any quoted string is exact (the library says wording was not compared). Whether tables, lists or figures follow a source's structure closely without quotation marks: ARA-012's sources page describes a five-tier slide from a talk and says the manual's order of ten grounds takes "the shape and four of the ten grounds" from it; ARA-001's transcript says the plan was to "use pstack's rule table as the spine". The licences of the quoted or followed sources: none was looked up, and ARA-001's open item on the community scripts' licence is, as far as the keyword search shows, still open. Whether a model-written summary can itself carry a source's protected expression into the text: not addressed in any source read, except Apache's general statement that "a prominent concern with generative AI is the risk of reproducing copyrightable portions of materials that they were trained on".

**The legal frame, as read.** 17 U.S.C. 102(b) excludes ideas, procedures and methods from protection whatever their form. 17 U.S.C. 107 names "criticism", "comment", "teaching", "scholarship" and "research" among fair-use purposes and four factors, the third being "the amount and substantiality of the portion used in relation to the copyrighted work as a whole". [web extract] Whether any use in the library is fair use is a legal judgment this file does not make. What the licence texts add: CC licences ask licensors to "clearly mark any material not subject to the license. This includes other CC-licensed material, or material used under an exception or limitation to copyright"; CC0's affirmer "disclaims responsibility for clearing rights of other persons that may apply to the Work"; the MIT and Apache texts disclaim warranty of non-infringement or title. [clone] No licence on the short list is, by its text, closed to a work that quotes third-party sources briefly; each leaves the third-party material outside what the licensor grants.

## 9. What the MIT licence of the skill repository requires if any of it is carried in

- The repository `mattpocock/skills` has one root `LICENSE`: "MIT License", "Copyright (c) 2026 Matt Pocock". [clone at `/home/claude/ext/pocock-skills`, commit `bbadaa6`, `LICENSE` in full] Whether any file inside that repository carries a different notice was **not checked**.
- The grant covers "this software and associated documentation files (the "Software")" and includes rights to "use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies".
- The one condition: "The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software."
- choosealicense.com's summary: "Licensed works, modifications, and larger works may be distributed under different terms and without source code." [clone, `_licenses/mit.txt` front matter]
- The Open Source Guides, on a project that takes in MIT material and uses another licence: it can do so "so long as you retain a copy of the MIT license and any associated copyright notices". [clone, `legal.md` line 88]
- Present state: a search of the worktree for "pocock" and "wayfinder" found the words only in session reports, transcripts and sources pages of the library, as references. No file of that repository is in this one; the map says the skills are read from outside. [local, `grep -ril`] What "substantial portion" means for a skill file that is adapted, not copied, is not addressed in anything read.

## 10. Looked for and not found

- A steward statement (Creative Commons, SPDX, OSI, GitHub) on which licence to apply to text written by a model. The Creative Commons FAQ's AI section, as extracted, is about training on CC works. Apache and REUSE are the only stewards read that address output a person may not hold copyright in.
- Any project in the sample whose contributing file gives a licensing reason for its AI disclosure rule.
- A count of how often each pairing is used across public repositories. Section 4 is a hand-picked sample.
- Any source that applies the Copyright Office's tests to rules or documentation written by sessions under one person's direction.
- A licence statement for any source the library quotes.

## 11. Not read, or not verifiable here

- Refused by the fetch tool (a permission request went unanswered): `creativecommons.org/faq/` on the first attempt (read later through an extract), `developercertificate.org`, the Federal Register page for 88 FR 16190 (the govinfo.gov copy was read instead), the Part 2 report PDF at copyright.gov, and `copyright.gov/ai/`.
- Not read at all: the Copyright Office Part 2 report; the Compendium of U.S. Copyright Office Practices; the district-court opinion in *Thaler*; any Supreme Court order; any other AI-authorship case; Creative Commons' compatible-licences page and its own statements on generative AI outside the FAQ; the Apache ICLA and CCLA; OSI's pages; the SPDX specification; the REUSE specification past its first 90 lines; GNU FDL; Anthropic's commercial terms and usage policy; any other model provider's terms; any employer's intellectual-property policy. The Open Source Guides say a person who is a company employee "probably [has] an 'employee IP agreement'" that can bear on a personal project [clone, `legal.md` lines 120 to 124]; whether that applies to the owner was not researched and is not a matter for this file.
- Law outside the United States. The Apache guidance mentions an EU labelling duty for published AI-generated text; it was not followed up.
- Every **[web extract]** claim: the page's wording beyond the short quotations was not seen.
- Sources pages were read by keyword lines; ARA-002 and ARA-003's reading method was not established.

## 12. What `HANDOFF.md` states that these findings bear on

Nothing in `HANDOFF.md` is shown wrong. Its open item "Licence and contribution process." stands. One addition it does not record: ARA-001's sources page still lists "Confirm the license of the community scripts" as an open item carried to session 2, and the keyword search found no later statement that it was done.

## 13. New questions

1. Which parts of the library does the owner regard as his own writing, selection or arrangement, and is that recorded anywhere a later reader can check? (The Copyright Office's test turns on it; the repository does not record it.)
2. Which provider terms governed the sessions that wrote the library and tools, and do they restrict use of output in a way the Apache guidance's first condition asks a contributor to check?
3. Is the audit to quote rule text into its findings or ship rule text inside its package? (That decides whether an attribution or share-alike condition on the text follows the audit into every repository it reads.)
4. Is a contribution written by a contributor's own AI session to be accepted, and with what statement from the person (disclosure line, sign-off by the person, neither)?
5. What licence, if any, do the `pstack` and `poteto-skills` repositories carry, given ARA-001's open item and the library's stated debt to their structure?
