# The style of this site

This file states the rules that the pages of `site/` follow, and where each rule comes from.
It is for a person or an agent that writes or reads a page of the site.

The site is a short way into the Agent Handbook for a reader who is new to the subject.
The library under `library/` holds the rules of the handbook. The site holds none.

This file names its sources. The pages of the site name no product, tool or vendor.

## 1. What the site does not claim

- The site does not conform to ASD-STE100 Simplified Technical English. It takes rules 1 to 6
  below from that standard, as its public sources state them. It does not use the dictionary
  of the standard. No party examined the site against the standard.
- The owner of the standard says where it applies. Source [A]: "It is not intended for
  general-purpose writing, such as international correspondence. However, many of its
  principles (for example, short sentences, one topic per sentence, and the use of the active
  voice) can be effectively adopted and applied in other writing contexts."
- The library does not name this standard. A search of the repository on 2026-12-01 for
  "STE100", "ASD-STE" and "Simplified Technical English" found no file. If the standard
  becomes a rule of the library is a separate change, under `library/front/read.html`,
  Section 7.

## 2. The rules

A procedure is a list of steps that tell the reader what to do. A description is each other
text of a page.

| No. | Rule | Source |
|---|---|---|
| 1 | A sentence of a procedure has 20 words at most. | [C], and rule 5.1 of [D] |
| 2 | A sentence of a description has 25 words at most. | [C], and rule 6.3 of [D] |
| 3 | A paragraph has six sentences at most. It has one topic. | [C], and rules 6.5 and 6.6 of [D] |
| 4 | A step of a procedure has one instruction. The instruction is in the command form. | [A], [C], and rules 5.2 and 5.3 of [D] |
| 5 | Use the active voice. Use the passive voice only when the party that does the action is not known. | [A], [C], and rule 3.6 of [D] |
| 6 | Use one word for one meaning. | [A], [B], [F] |
| 7 | Use the terms of the glossary of the library, with their meanings. Do not use a word from an "Avoid" line of the glossary in the place of its term. | [F] |
| 8 | Give the information in steps. The first page gives each idea in one sentence. The page of an idea has three parts: one sentence, a short explanation with one example, and the manual sections. The manual has the rule. | [E], [G] |
| 9 | The text of a link says what the link opens. | [E] |
| 10 | A page makes no claim that the library does not make. Each page names the manual sections that it comes from. If the site and a manual differ, the manual is correct. | [F], [G] |
| 11 | A page names no product, tool or vendor. | [F] |
| 12 | The pages are static: no script, no event-handler attribute, no form, no frame, and no request to a different site. The type is the type of the reader's own system. | [G] |

### Where the site departs from a rule

- Rule 5. A page keeps the passive voice in words that it takes from the library: a
  definition of the glossary, the name of a rule, and a sentence of a manual that the page
  gives almost word for word. Example: "input that is not trusted". The reason is rule 7
  and rule 10: the words of the library keep their meaning.
- Rule 8. The brief of ticket 138 names the three parts of a page "layers". The site does
  not. In the glossary, a layer is the strength of an enforcer, and `rules.html` uses the
  word with that meaning. A second meaning on the pages would be against rule 6.
- Rules 6 and 7. "Part" is a term of the glossary: one section of the corpus with one load
  rule. No page uses the word with that meaning. The pages and this file use "part" as a
  plain word, and with more than one meaning:
  - a part of a page (`index.html`, and this file);
  - a part of the handbook (the last line of each page, and the status line of `index.html`);
  - a part of a result (`reads.html`) and the two parts of a record (`records.html`);
  - a part of the work or of a need (`done.html`, `change.html`, `work.html`);
  - in this file, a part of the standard, and "part of speech".

  The library also uses "part" as a plain word. Its glossary says, under "People and
  parties": "Who can act, and in what part." ARA-008, Section 4, says: "The working context
  gets a pointer, the full size and the first part." So "part" does not have one meaning on
  the site, and a page does not use it with the meaning of the glossary.

### Words of the site

The site uses these words for its own things, each with one meaning: "site", "page",
"first page", "idea", "example", "manual", "section", "library", "kernel", "glossary",
"handbook". The word "part" is not in this list: see the departure from rules 6 and 7.

## 3. The sources, with their words

Each source was read on 2026-12-01.

**[A]** ASD Simplified Technical English Maintenance Group, "Frequently Asked Questions".
https://www.asd-ste100.org/STE_faq.html

- For rule 6: "In general, each word has only one meaning and is approved with only one part
  of speech."
- For rule 4: "In procedural texts, STE uses a direct language and the imperative (or
  command) form of the verb."
- For rule 5: "In descriptive texts, we also use the active voice. We can use the passive
  voice only if the agent (the person or thing that does the action) is unknown".
- On use outside its field: "Anyone can use the principles of STE in general documents."

**[B]** ASD Simplified Technical English Maintenance Group, "About ASD-STE100".
https://www.asd-ste100.org/about_STE.html

- "The STE standard consists of a set of writing rules and a controlled dictionary."
- "In general, each word has only one meaning and is approved with only one part of speech."
- "53 writing rules in 9 sections that focus on word choice, grammar, sentence structure,
  and style."

**[C]** Wikipedia, "Simplified Technical English".
https://en.wikipedia.org/wiki/Simplified_Technical_English
This is a published summary, not the standard. On the day it was read, the article had a
notice about its own style of writing. It calls its list of rules "non-exhaustive".

- For rules 1 and 2: "Write short sentences: no more than 20 words in instructions
  (procedures) and 25 words in descriptive texts."
- For rule 3: "Write only one topic per paragraph." and "Do not write more than six sentences
  in each paragraph."
- For rule 4: "Write one instruction per sentence."
- For rule 5: "Use the active voice. In descriptive writing, one should use the passive voice
  only when the agent is unknown."

**[D]** ASD-STE100 Simplified Technical English, Issue 9, January 2025: the standard itself.
The page [B] links to its public copy: https://doi.org/10.5281/zenodo.23666005
The standard is the property of its owner, and its notice does not permit a copy of its
text. So this file does not quote it and does not copy its dictionary. It gives rule numbers
only. The writer of this file opened the public copy and found each limit of [C] in the rule
with the number that the table gives. The rules on the count of words are rules 8.4 to 8.7.

**[E]** Jakob Nielsen, "Progressive Disclosure", Nielsen Norman Group, 2006-12-03.
https://www.nngroup.com/articles/progressive-disclosure/

- For rule 8: "Initially, show users only a few of the most important options."
- For rule 8: "Hypertext provides a simple implementation of progressive disclosure:
  higher-level pages contain higher-level concepts and simplified descriptions, and
  lower-level pages fill in the details for those users who want to know everything."
- For rule 9: "label the button or link in a way that sets clear expectations for what users
  will find when they progress to the next level."
- A limit that this source gives: "In practice, designs that go beyond 2 disclosure levels
  typically have low usability because users often get lost when moving between the levels."
  The site has two steps of its own: the first page, then the page of an idea. The three
  parts of a page are on one page, with no step between them. The library is a third step.
  No reader was observed on the site, so it is not known if a reader gets lost there.

**[F]** The library of this repository.

- `library/front/read.html`, Section 1: "One meaning for each word. One answer for each
  question. One place for each answer."
- `library/front/read.html`, Section 2: "Do not use a word from the "avoid" lines of the
  glossary in new text." The same section says of a view of the manuals: "If one of them and
  a manual differ, the manual is correct and the view has a fault."
- `library/front/GLOSSARY.md`, first paragraph: "It is vendor-neutral and names no products."
- `library/front/read.html`, Section 7, rule 10, says what a use of an "avoid" word is: "A
  result is a fault, or a use that is not a term. Decide which."

**[G]** The tracker of this repository.

- Ticket 138, https://github.com/getfatday/agent-handbook/issues/138 : the site gives "the
  same ideas, in layers (one sentence, then a short explanation with an example, then the
  rule in the manual), in simplified technical English", and "every claim on the site points
  to the section of a manual it comes from".
- The brief on that ticket,
  https://github.com/getfatday/agent-handbook/issues/138#issuecomment-7299508012 : "the site
  is static HTML and CSS with no script", and "No script, no event-handler attribute, no
  form, no frame, no external request (fonts and images local or none)."

## 4. What the site does not take from the standard

The site does not follow these parts of [D], as [A], [B] and [C] describe them:

- The dictionary of approved words, with one part of speech for each word.
- The limits on the forms of a verb, and the limit on words that end in "-ing".
- The limit on the length of a noun of more than one word.
- The rules for a safety instruction. The site has none.

## 5. How a sentence is counted

A script counts the sentences. The description of the pull request that made a page has the
script and its result. The script is not in the repository.

- A sentence ends at a period, a question mark or an exclamation mark. It also ends at the
  end of a paragraph, of a list item, of a heading and of a definition.
- A word is a group of characters between two spaces that has a letter or a digit. So a
  number is one word, and a word with a hyphen is one word.
- Text in parentheses counts as one word of its sentence. It is also a sentence of its own.
- An item of a list is a sentence of its own. The words before the colon that starts a list
  are a sentence of their own.
- The script counts each word of quoted text and each word of a heading. By [D], a quoted
  text and a heading count as one word each, so the script is stricter there.
- A step is a sentence of a list of the class `steps`. Its limit is 20 words. The limit of
  each other sentence is 25 words.

The script cannot find the passive voice, or two meanings of one word. A person or an agent
reads the pages for rules 3 to 11.

## 6. What a page looks like

- `index.html`, the first page. Its first part, "In one minute", says what the handbook is,
  who it is for and what to read next, and that nothing in the handbook is tested. Each
  answer names the sections of the library that it comes from. Then the page gives nine words
  of the glossary, the nine ideas, and the full library. Eight of the nine words are in the
  sentences of the nine ideas. Goal is not: the definition of Party needs it. The list does not
  hold each term that the ideas use: for example, Limit, Tool, Trial and Grant are not in it. A
  reader who knows nothing of the handbook must get the three answers from the first part
  alone.
- One page for each idea. The nine ideas are the nine headings of Section 2 of the kernel
  (`library/front/KERNEL.md`), which hold its twenty-one principles.
- Each page of an idea has these headings, in this order: "In one sentence", "In short", "In
  the handbook". The part "In short" has the words of the page and one "Example". Each
  example is from the worked example of a manual, and the page names that section.
- In the part "In the handbook", each line names one manual and one section. Its first link
  opens the manual in the full library, which shows it through a script. Its second link
  opens the section alone, as a file of the library with no design.
- `site.css` is the one stylesheet.

On the published site, the folder `site/` is the root, and `library/` is under `library/`
(`.github/workflows/pages.yml`). So a page links to the library as `library/...`. In the
repository, such a link does not open from `site/`.

## 7. To change a page

1. Read the manual section first.
2. Write no claim that the section does not make.
3. Use the words of the glossary.
4. Count the sentences with the script.
5. Search the page for each word of the "Avoid" lines of the glossary.
6. Decide for each result: a fault, or a use that is not a term.
7. Open the page at the width of a phone.
8. Add a new idea only when the kernel has it.

## 8. Not done

- No reader who is new to the subject read the site.
- Nobody has yet run or tested any part of the handbook on a real system. The site says so
  on each page.
- The kernel is a view of thirteen manuals. So the site has no page for ARA-014.
