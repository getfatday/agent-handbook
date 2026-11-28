# S12b research summary: how mature fields grade risk, bound loss and close one-way doors

Date of research: 28 November 2026. About 45 searches and about 55 page fetches. Every fetch came back as a small model's summary of the page, not raw text, so "full page" below means "page fetched and summarized". Several long documents were read only for their first 100,000 characters (marked "partial"). None of the figures was measured on AI agents; applying them to agents is inference. This file is the summary the session handed back; the full vendor-neutral draft is in the session's draft.

## Findings per question

**A. Dimensions.** The fields do not use a binary "reversible" flag.
- Confirmed and measured: worst-case size (severity class, capital thresholds); bounded in advance (hard caps); time to detect (5-second alert rule; 258-day breach lifecycle); exposure window; rate and repetition (message limits, execution throttles); who bears the loss (written allocation rules in payments); novelty (standard-change criteria, predefined limits for new algorithms, longer periods for accounts under 30 days old).
- Split: reversibility becomes restore time, restore completeness, and sunk share (investment theory defines irreversibility as sunk cost).
- Merged: detectability goes into time to detect, kept as a "can it fail silently" flag.
- Reclassified: state / money / information / belief is a classifier that selects the mitigation, not a scale. The incident-response standard grades functional impact, data impact and recoverability separately.
- Added from sources: exposed population (canary fraction); independence of safeguards; process speed against human speed; cost of delay; actor reliability per task type.
- Key comparison (assembled): exposure window against time to harm. A leaked key was abused in 1 minute, while 90% of leaked secrets were still valid after 5 days.

**B. Kinds of "cannot be undone".** Six residues, each with the mitigation fields use:
- State: restore, roll forward, additive change.
- Disclosed information: rotate or revoke, contain, notify.
- Another party's reliance: designed windows (30 minutes for erroneous trades, 120 days for card disputes, 60 days for account errors, 5–30 seconds undo-send, recall only before reading and inside one organization), plus prior contract terms.
- Spent money or time: bound beforehand, insure, accept.
- Belief: fast, coherent correction from the same sender. It reduces the effect and never removes it.
- Harm to a person: prevention only.
- No mitigation (synthesis): bodily harm; information that cannot be made worthless; unique state with no copy; reliance by a party outside any window who owes nothing back.

**C. Ordered stack.**
- Hierarchy of controls: eliminate, substitute, engineer, administer, protect. Stated reason: the upper levels work "without significant human interaction".
- Layers of protection: a layer counts only if effective, independent and auditable. Teaching values for probability of failure on demand: control system 0.1; alarm plus operator 0.1; relief device 0.01; manual emergency stop 0.4; automatic safety functions 0.1 down to 0.00001 by integrity level. Human error is an initiating cause, not a layer.
- Algorithmic-trading rule: test, authorize, predefined limits, pre-trade blocks, throttle, 5-second alerts, kill function, post-trade reconciliation, annual review. An override is one trade, temporary, verified by risk and authorized by a named person.
- Security: contain before eradicate; predefine criteria; automate containment.
- General form (assembled, 11 layers): remove, substitute, bound, block, stage, detect, stop, person, correct, compensate, learn. The person sits at layer 8.

**D. Spending risk.**
- Error budget policy: four-week window; all releases halt except top-priority and security fixes when the budget is spent; one incident above 20% of budget forces a postmortem; disputes go to one named executive.
- Canary arithmetic: 5% exposure × 20% failure ≈ 1% overall.
- Risk appetite: management writes it, the board concurs.
- Market access rule: pre-set credit and capital thresholds, automated and pre-trade, with annual CEO certification.
- Failure mode: breached limits were raised and the risk model changed (the 2012 "whale" trades, at least $6.2bn).
- Budget sizes are business judgment, not derived.

**E. Earning and losing authority.**
- Credit "low-and-grow" is the only fully statistical scheme found.
- Staged driver licences work in aggregate; which component works is unknown.
- Clinical entrustment has five supervision levels, by supervisor judgment ("usually on multiple occasions"), with no number.
- Trust research: calibration, resolution, specificity; failures cost about three times what successes earn; early failures last.
- Statistics: zero failures in n runs bounds the rate at 3/n (95%). Rare severe events cannot be bounded by track record in useful time (the self-driving miles study).
- No source gives a formula from history to limit size.

**F. Plan to close the door.** Assembled contents: residue, trigger, first move, contain-first, owner, time limit, what it cannot restore, external window, dependencies, last tested, stop function, record. Evidence of untested plans failing: the GitLab 2017 database loss, the S3 2017 restart, the 2021 Facebook backbone outage, Knight's missing incident procedure, and 3% go-around compliance.

**G. What fails.**
- Approval failed: Citibank's three-person "six-eye" approval; drug alert overrides; insufficient evidence for double checks; change boards; surgical time-outs.
- Limit or stop missing: Knight; the S3 tool with no minimum-capacity check; the CrowdStrike update with no staged rings.
- Stop worked: a 5-second exchange pause in the 2010 flash crash.
- "Reversible" was not: the Mizuho order that could not be cancelled; Citibank's recall notices; the GitLab backups.

## Evidence table

| Finding | Figure | Source URL | How read |
|---|---|---|---|
| Origin of one-way / two-way door | "consequential and irreversible or nearly irreversible"; heavy process on light decisions causes "slowness, unthoughtful risk aversion" | https://sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm | Full page (2015 letter); quotes only |
| Knight Capital | 4M+ orders, 45 min, 212 customer orders, $460M+ loss; 97 unheeded emails; $12M penalty | https://www.sec.gov/news/press-release/2013-222 | Full page |
| Market access rule | automated pre-trade; 2-minute delay ≈ 120,000 orders / $720M example; CEO certification | https://www.federalregister.gov/documents/2010/11/15/2010-28303/risk-management-controls-for-brokers-or-dealers-with-market-access | Partial |
| EU algorithmic trading rule | kill function; alerts within 5 seconds; predefined limits at deployment; override rule | https://ec.europa.eu/finance/securities/docs/isd/mifid/rts/160719-rts-6_en.pdf | Full page |
| 2010 flash crash | 75,000 contracts, $4.1bn; 5-second pause; 20,000+ trades broken at 60% threshold | https://SEC.GOV/files/marketevents-report.pdf | Partial |
| Erroneous trade review | 30-minute window; 10% / 5% / 3% bands | https://nasdaqtrader.com/Trader.aspx?id=ClearlyErroneous | Full page |
| Mistaken payment despite approval | $894M sent, $7.8M intended; noticed after about 15–16 hours; warning showed no amount | https://www.nysd.uscourts.gov/sites/default/files/2021-02/20cv6539%20Citibank%20Opinion.pdf | Partial |
| Whale trades | all five major limits breached; limits raised; at least $6.2bn | https://www.hsgac.senate.gov/subcommittees/investigations/rep/senate-investigations-subcommittee-holds-hearing-and-releases-report-on-jpmorgan-chase-whale-trades/ | Full page (summary of report) |
| Fat-finger order not cancellable | about ¥40bn loss; ¥10.7bn awarded | https://www.finextra.com/newsarticle/25054/mizuho-fails-in-legal-bid-to-claw-back-over-40-billion-yen-in-fat-finger-trading-losses | Secondary |
| Error budget policy | 4-week window; freeze; 20% rule | https://sre.google/workbook/error-budget-policy/ | Full page |
| Canary bounds budget | 5% × 20% ≈ 1% | https://sre.google/workbook/canarying-releases/ | Full page |
| External approval | no correlation with change fail rate; negative with lead time, frequency, restore | https://octopus.com/blog/change-advisory-boards-dont-work | Secondary (quotes the book) |
| Delivery benchmarks 2024 | elite restore under 1 hour; low 1 week–1 month | https://octopus.com/blog/2024-devops-performance-clusters | Secondary |
| Untested backups | 5 mechanisms; about 18 h recovery; about 6 h of data, 5,000 projects, 700 accounts | https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/ | Full page |
| Tool without bounds | about 4 h; restart unexercised for years | https://aws.amazon.com/message/41926 | Full page |
| Audit tool bug; recovery depended on failed network | no duration given | https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/ | Full page |
| No staged rollout | fix added deployment rings | https://crowdstrike.com/wp-content/uploads/2024/08/Executive-Summary_Root-Cause-Analysis_Channel-File-291.pdf | Full page |
| Change classes | standard = pre-authorized, low risk, common, procedural | https://blogs.bmc.com/changes-types-standard-vs-normal-vs-emergency-change | Secondary |
| Leaked key abuse | first use in 1 minute | https://comparitech.com/blog/information-security/github-honeypot | Full page; single experiment |
| Secrets stay valid | 90% valid after 5 days | https://www.helpnetsecurity.com/2024/03/15/github-sensitive-information-exposure/ | Secondary (vendor report) |
| Breach lifecycle | 258 days; 42% self-detected | https://newsroom.ibm.com/2024-07-30-ibm-report-escalating-data-breach-disruption-pushes-costs-to-new-highs | Press release |
| Containment and prioritization | predefined criteria; functional and data impact, recoverability | https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-61r3.pdf | Partial |
| Hierarchy of controls | five levels and stated reason | https://cdc.gov/niosh/hierarchy-of-controls/about | Full page |
| Layer values | 0.1 / 0.1 / 0.01 / 0.4 | https://safeche.engin.umich.edu/tutorials/lopa-tutorial | Full page (teaching material) |
| Integrity levels | 0.1 down to 0.00001; criticisms | https://en.wikipedia.org/wiki/Safety_Integrity_Level | Tertiary |
| Layered defence model | active failures, latent conditions | https://pmc.ncbi.nlm.nih.gov/articles/PMC1117770 | Full page |
| Vigilance limit | about half an hour | https://blog.acolyer.org/2020/01/08/ironies-of-automation/ | Secondary summary of the 1983 paper |
| Alert overrides | 46.2%–96.2% across 23 studies | https://pubmed.ncbi.nlm.nih.gov/32706721/ | Abstract |
| Double checking | 13 studies; insufficient evidence | https://pubmed.ncbi.nlm.nih.gov/31391315/ | Abstract |
| Wrong-site surgery | 1 in 112,995; protocol would prevent 62%; 15–20% inconsistent time-outs | https://www.clinician.com/articles/121163-study-why-are-wrong-site-surgeries-still-occurring | Secondary |
| Never events | 29 events; unambiguous, serious, usually preventable | https://psnet.ahrq.gov/primer/never-events | Full page |
| Standing orders | +24 percentage points median, 27 studies | https://www.thecommunityguide.org/findings/vaccination-programs-standing-orders | Full page |
| Go-around compliance | about 3% of unstable approaches | https://flightsafety.org/go-around-final-report-public/ | Landing page only |
| Account error rules | 60 days; 10 business days; 45 / 90 days; 20 days for new accounts | https://www.law.cornell.edu/cfr/text/12/1005.11 | Full page |
| Card dispute windows | 120 days typical, up to 540 | https://docs.adyen.com/risk-management/understanding-disputes/dispute-timeframes | Full page (processor documentation) |
| Push-payment fraud scheme | £85,000 cap; 50/50 split; 5 business days; £100 excess; 86% refunded | https://www.which.co.uk/news/article/new-bank-transfer-fraud-refund-scheme-sees-86-of-losses-refunded-aeiEe6B5zQNB | Secondary |
| Credit low-and-grow | about $700 → $2,700 in 5 years; 12% of cards per year; 80% lender-initiated | https://www.federalreserve.gov/econres/notes/feds-notes/more-credit-more-debt-new-evidence-on-automated-credit-decisions-20260116.html | Full page |
| Recall and undo-send | 10–30 seconds; recall only if unread, same organization | https://www.techrepublic.com/article/how-and-when-to-use-the-recall-feature-in-outlook-and-other-email-systems/ | Secondary |
| Correction leaves residue | persistence d = 0.75–1.06; N = 6,878 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5673564 | Partial |
| Correction, second meta-analysis | r = −.05; 32 studies; delay and repetition hurt | https://digitalcommons.chapman.edu/comm_articles/61 | Abstract |
| First impressions | explicit views flip, implicit ones lag; diagnostic or reinterpreting facts reverse them | https://spsp.org/news-center/character-context-blog/can-we-undo-our-first-impressions | Secondary (researcher's blog) |
| Trust concepts | calibration, resolution, specificity; early failures last | https://csel.eng.ohio-state.edu/productions/intel/research/trust/Lee%20%26%20See%20Trust%20Review.pdf | Partial |
| Trust asymmetry | −3.7 to −5.0 against +1.2 to +1.9 | https://arxiv.org/pdf/2107.07374 | Full page; one experiment |
| Reliability crossover | 0.70; 20 studies | https://scilit.com/publications/9eef420e7b307afbf03cc65cccfa2c0e | Abstract |
| Rule of three | 3/n at 95%; 4.61/n at 99% | https://en.wikipedia.org/wiki/Rule_of_three_(statistics) | Tertiary |
| Track record cannot prove rare-event safety | hundreds of millions to hundreds of billions of miles | https://www.rand.org/pubs/research_reports/RR1478.html | Landing page |
| Staged licences | median −15.5% crashes; components unknown | https://www.cochrane.org/evidence/CD003300_graduated-driver-licensing-reducing-motor-vehicle-crashes-among-young-drivers | Review summary |
| Entrustment levels | five levels; no number | https://pmc.ncbi.nlm.nih.gov/articles/PMC3613304 | Full page |
| Option value of waiting | $800 worked example; waiting has no value if the option expires or no information arrives | https://www.nber.org/papers/w3307.pdf | Partial |
| Precaution critique | "condemns the very steps that it requires" | https://www.stat.berkeley.edu/~aldous/157/Papers/sunstein_prec.pdf | Full page |
| Risk appetite | management develops, board concurs | https://www.coso.org/_files/ugd/3059fc_b0013c9344764b0b8c30a7eb7e5c27c9.pdf | Full page |

## Prior art found

- Layers of protection analysis, with its independence test and per-layer values.
- The hierarchy of controls.
- The layered-defence ("Swiss cheese") model.
- The algorithmic-trading control stack (the EU technical standard and the US market access rule).
- Error budget policy plus canary arithmetic.
- Standard / normal / emergency change classes.
- The incident response sequence: contain, eradicate, recover.
- Entrustable activities with five supervision levels.
- Calibration / resolution / specificity of trust.
- Real-options treatment of irreversibility.
- The rule of three.

## What is synthesis

- The six-residue classification, and the short list of true one-way doors.
- The 11-layer general stack, and the claim that a person belongs at layer 8.
- "A mitigation slower than the harm is not a mitigation."
- A track record raises limits only for failures frequent enough to appear in it.
- An owner can accept only loss that falls on the owner.
- All scale rules (one session through to no person present).
- The three scenario verdicts.

## Where fields disagree

- Value of a person. Process safety credits about a factor of ten; delivery research and the double-check review credit about none. The session reads the gap as a difference in conditions (single clear alarm versus a high-volume stream); that reading is the session's.
- Detailed corrections. One meta-analysis found detail increases both the debunking effect and the persistence.
- Precaution. Environmental economics supports delay under irreversibility with learning; critics say delay has its own irreversible costs. Both agree waiting pays only if it brings information.
- Security against recovery. One operator accepts slower recovery as the price of hardening.
- Integrity levels. Criticized as process-based and tautological for software.

## Open questions and gaps

- No sourced formula from "n clean runs" to limit size.
- No way to predict the value of an approval step from its design.
- Not verified this session (in the draft from background knowledge or search titles only): minimum equipment list repair-interval categories; embargo practice and two-person rules for mass communication; consumer liability cap amounts; error accounts; market-wide breaker thresholds; "process safety time"; the 2010 complacency and automation-bias review and the four-stage levels-of-automation paper's criteria (both fetches failed); the Citibank appeal reversal in 2022 (search titles only); "330 breaches" (press only; the Senate summary says all five major limits).
- Several headline figures rest on secondary or vendor sources: go-around 3%, 90% of secrets still valid, the delivery benchmarks.
- Whether trust-asymmetry and 70%-crossover findings from human–aid experiments carry over to authority granted to agents is untested.
