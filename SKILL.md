---
name: pending-decisions
description: Collects everything that waits for the user's decision on one artifact page - numbered cards with options, a recommendation and a memo field, plus a button that copies all answers as text to paste into the chat. Use when the user asks for 返事待ち, 判断待ち, 質問リスト, "pending questions", "a list of what you need from me", when two or more questions have piled up during long work, and whenever such a page already exists for this session and a question is added, answered or no longer matters.
---

# Pending decisions

Questions asked in chat scroll away. Put them on one page that the user answers
when they have time. Work goes on in the meantime.

The loop: write cards → the user picks options and presses Copy → they paste the
text into the chat → act on it → update the page.

## Which questions go on the page

- Things only the user can decide: approvals, preferences, facts only they have.
- Not things you can find out yourself. Check them first. Also check that every
  old question is still open before you list it.
- A question that stops all work right now: ask in chat too, with a link to the page.

Never put passwords, keys or other secrets on the page.

## Make the page

1. One page per session or project. Look for an existing one first (your memory,
   then the artifact list) and update it instead of making a second.
2. Copy `template.html` to a working folder. Change only the `<title>`, the
   `claude:search` line and the `PAGE` object. Its comments describe the fields.
3. Create the artifact from that file. Without artifact tools, save the HTML
   where the user can open it. It has no dependencies.
4. Give the user the link and save it in memory, with a note that questions go there.

## Write a card

- **Title**: the decision as one question that makes sense without the chat.
- **Body**: what is true now, then what it costs or breaks. Two to four short
  sentences. Someone who has forgotten the whole thread must be able to answer.
  Measurements, file lists and what was not tested go in `more` (folded).
- **`blocks`**: what waits for the answer. If nothing does, say what you will do
  without one. Use a default only for things that are easy to undo. Deleting,
  publishing, spending and sending always wait for a real answer.
- **Options**: two to four. Each label says what will happen, each note says what
  it costs. Mark at most one as `rec`, and only when you do recommend it. For an
  open question use `opts: []`, which leaves just the memo field.
- Most urgent section first. Write in the user's language, using their terms.

`body`, `more`, `t`, `blocks` and the option texts are HTML: escape `<` and `&`
in code, such as `vector&lt;char&gt;`.

## Ids

Answers in progress are saved in the user's browser under `PAGE.key`, the
question `id` and the option key.

- Never change `PAGE.key` or the id of a question that is still open.
- When a question changes so much that an old answer would be wrong, give it a new id.
- Never reuse the id of a removed question.

## When answers come back

The pasted text has one line per answer: `3. [id] question: answer. memo`.

1. Match by id. Numbers shift between versions.
2. The memo wins over the option when they disagree. If it is still unclear, ask
   about that one only.
3. An answer approves what its card said and nothing more.
4. Record decisions where the project keeps them. The page is not an archive.
5. Update the page: remove answered cards, add new ones, set `asOf`. Read the
   live version first if another session may have changed it.

You cannot see what the user selected until they paste it, so never say that they
have or have not answered on the page.
