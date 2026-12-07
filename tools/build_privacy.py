"""Builds privacy/index.html from the app repo's docs/PRIVACY.md.

    python tools/build_privacy.py ../Le-Mans-Ultimate-Broadcaster/docs/PRIVACY.md

Handles the Markdown PRIVACY.md uses: headings, paragraphs, lists, tables,
**bold**, `code` and [links](url). No dependencies.
"""

import html
import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent


def inline(text: str) -> str:
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{html.escape(m[2])}">{m[1]}</a>', out)
    return out


def convert(md: str) -> str:
    lines = md.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    para: list[str] = []
    i = 0

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            flush()
            i += 1
        elif m := re.match(r"(#{1,3}) (.*)", line):
            flush()
            n = len(m[1])
            out.append(f"<h{n}>{inline(m[2])}</h{n}>")
            i += 1
        elif line.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            t = ['<div class="table-scroll"><table>', "<thead><tr>"]
            t += [f"<th>{inline(c)}</th>" for c in head]
            t.append("</tr></thead><tbody>")
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
        elif re.match(r"(- |\d+\. )", line):
            flush()
            ordered = bool(re.match(r"\d+\. ", line))
            items: list[str] = []
            while i < len(lines) and (re.match(r"(- |\d+\. )", lines[i]) or (lines[i].startswith("  ") and items)):
                if re.match(r"(- |\d+\. )", lines[i]):
                    items.append(re.sub(r"^(- |\d+\. )", "", lines[i]))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        else:
            para.append(line.strip())
            i += 1
    flush()
    return "\n".join(out)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    body = convert(Path(sys.argv[1]).read_text(encoding="utf-8"))
    template = (SITE / "tools" / "page.html").read_text(encoding="utf-8")
    page = (
        template.replace("{{title}}", "Privacy policy · Nightlap")
        .replace("{{description}}", "What Nightlap and nightlap.de do with your data.")
        .replace("{{current}}", "privacy")
        .replace("{{body}}", body)
    )
    (SITE / "privacy" / "index.html").write_text(page, encoding="utf-8", newline="\n")
    print("wrote privacy/index.html")


if __name__ == "__main__":
    main()
