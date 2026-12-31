#!/usr/bin/env python3
"""Build a pending-decisions page: build.py page.json out.html

page.json holds the PAGE object that template.html documents.
"""
import json
import re
import sys
from html import escape
from pathlib import Path

START, END = "const PAGE = {", "// ===== End of content ====="


def check(page):
    errors = [f"missing: {k}" for k in ("lang", "key", "title", "asOf") if not page.get(k)]
    questions = [q for q in page.get("items", []) if "sec" not in q]
    entries = questions + page.get("doing", []) + page.get("done", [])
    ids = [q.get("id", "") for q in entries]
    errors += [f"bad id: {i!r} (use a-z, 0-9 and -)" for i in ids if not re.fullmatch(r"[a-z0-9-]+", i)]
    errors += [f"id used twice: {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    errors += [f"{q.get('id')}: no question text (t)" for q in entries if not q.get("t")]
    for q in questions:
        opts = q.setdefault("opts", [])
        keys = [o[0] for o in opts]
        if len(set(keys)) < len(keys):
            errors.append(f"{q.get('id')}: option key used twice")
        if sum(len(o) > 3 and bool(o[3]) for o in opts) > 1:
            errors.append(f"{q.get('id')}: more than one recommendation")
    return errors


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    page = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    errors = check(page)
    if errors:
        sys.exit("\n".join(errors))
    html = Path(__file__).with_name("template.html").read_text(encoding="utf-8")
    data = json.dumps(page, ensure_ascii=False, indent=1).replace("</", "<\\/").replace("<!--", "<\\!--")
    html = html[:html.index(START)] + "const PAGE = " + data + ";\n" + html[html.index(END):]
    html = html.replace("<title>Pending decisions</title>", f"<title>{escape(page['title'])}</title>", 1)
    html = html.replace('<html lang="en">', f'<html lang="{escape(page["lang"])}">', 1)
    Path(sys.argv[2]).write_text(html, encoding="utf-8")
    count = [len([q for q in page.get("items", []) if "sec" not in q]), len(page.get("doing", [])), len(page.get("done", []))]
    print("open {}, in progress {}, done {}".format(*count))


if __name__ == "__main__":
    main()
