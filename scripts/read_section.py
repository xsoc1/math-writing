"""Print one reference or a named Markdown section, including its subsections."""
from pathlib import Path
import re
import sys

from lint_math import visible_lines

REFERENCES = Path(__file__).resolve().parents[1] / "references"


def section(text: str, title: str) -> str:
    lines = text.splitlines()
    # Use the original line, so quoted example headings do not start sections.
    headings = []
    for line_no, _ in visible_lines(text, markdown=True):
        match = re.match(r"^(#{1,6})\s+(.+)$", lines[line_no - 1])
        if match:
            headings.append((line_no - 1, len(match[1]), match[2].strip()))
    # Accept either the printed heading or the link fragment used in SKILL.md.
    key = title.casefold().replace(" ", "-")
    matches = [(i, depth) for i, depth, name in headings if name.casefold().replace(" ", "-") == key]
    if len(matches) != 1:
        raise ValueError(f"需要唯一的标题：{title}（找到 {len(matches)} 处）")
    start, level = matches[0]
    end = next((i for i, d, _ in headings if i > start and d <= level), len(lines))
    return "\n".join(lines[start:end]).rstrip()


def read(target: str) -> str:
    file, marker, title = target.partition("#")
    path = (REFERENCES.parent / file).resolve()
    if path.parent != REFERENCES or path.suffix != ".md":
        raise ValueError("只读取本技能 references/ 下的 Markdown 文件")
    text = path.read_text(encoding="utf-8")
    return section(text, title) if marker else text.rstrip()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit('用法：python scripts/read_section.py "references/文件名.md#标题"')
    try:
        data = read(sys.argv[1])
    except (ValueError, OSError) as error:
        sys.exit(str(error))
    sys.stdout.buffer.write((data + "\n").encode("utf-8"))
