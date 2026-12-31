# pending-decisions

A skill for Claude Code that collects everything waiting for your decision on one
page, so questions don't scroll away in the chat.

![Two question cards with options, a recommendation and a note field](screenshot.png)

Each question is a card: what is true now, what it costs, what waits for it, and a
few options with a recommendation. Answer what you want, when you have time, press
**Copy answers**, and paste the text into the chat. Claude acts on it and updates
the page. Unfinished answers stay in your browser across updates.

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
- `template.html`: the page, in English and Japanese. Only the `PAGE` object at the
  top of the script changes from page to page.

## 日本語

Claude Code の skill。判断待ちの質問を 1 枚の page にまとめる。時間のある時に選んで
「回答をコピー」を押し、chat に貼ればいい。書きかけの答えは、page が更新されても
browser に残る。

## License

MIT
