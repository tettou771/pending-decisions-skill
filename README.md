# pending-decisions

A skill for Claude Code that collects everything waiting for your decision on one
page, so questions don't scroll away in the chat.

![Two question cards with options, a recommendation and a note field](screenshot.png)

Each question is a card: what is true now, what it costs, what waits for it, and a
few options with a recommendation. Answer what you want, when you have time, and
press **Submit**. The answers go to the Claude session as a comment on the page.
Claude sums them up in the chat, you say "ok" once, and it acts on them and updates
the page. The "ok" is needed because Claude Code treats a comment posted by a button
as coming from the page, not from you. Unfinished answers stay in your browser
across updates.

Answered questions move to two folded lines at the bottom, **In progress** and
**Done**. One that needs you again comes back to the top. Done ones disappear after
about a day.

Submit needs a running session that watches the page. When there is none, press
**Copy answers** and paste the text into the chat.

## Install

```bash
git clone https://github.com/tettou771/pending-decisions-skill.git ~/.claude/skills/pending-decisions
```

Update with `git -C ~/.claude/skills/pending-decisions pull`.

## Use

Ask for it: "put the questions you have for me on a page", or 「返事待ちをまとめて」.
Claude also uses it when questions pile up during long work.

The page is a claude.ai artifact, private to you until you share it. Where artifacts
are not available, the same HTML file works on its own.

## Files

- `SKILL.md`: when to use it and how to write the cards
- `template.html`: the page, in English and Japanese
- `build.py`: puts a small JSON file with the questions into the template, so Claude
  never has to write or read the HTML. Needs Python 3, nothing else.

The skill tells Claude to hand page updates to a subagent, which keeps the page out
of your main session's context.

## 日本語

Claude Code の skill。判断待ちの質問を 1 枚の page にまとめる。時間のある時に選んで
「送信」を押すと、Claude の session に届く。
button から送った物は本人の発言として扱われないので、chat で一言「ok」と返すと動き出す。
session が動いていない時は「回答をコピー」で chat に貼る。答えた物は下の「進行中」と「完了」に畳まれ、また判断が要る
時は上に戻る。書きかけの答えは、page が更新されても
browser に残る。

## License

MIT
