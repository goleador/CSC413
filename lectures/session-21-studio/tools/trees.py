"""Session 21: draws the backtracking diagram as an SVG file.

    python3 tools/trees.py

Writes diagrams/svg/orderings-tree.svg. game_tree() and undo_steps() draw the
tic-tac-toe diagrams from an earlier revision; they are kept but not used.
"""

import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "diagrams" / "svg"
INK, MUTED, GOLD, RED = "#14213D", "#6B6B6B", "#C99700", "#B3261E"
FONT = 'font-family="sans-serif"'


def mini(x: float, y: float, marks: dict, size: float = 54, highlight: tuple = ()) -> str:
    """A 3x3 board at (x, y); marks maps a square 0-8 to 'X' or 'O'."""
    c = size / 3
    out = [f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#FFFFFF" stroke="{INK}" stroke-width="1.5" rx="3"/>']
    for i in (1, 2):
        out.append(f'<line x1="{x + i * c}" y1="{y + 4}" x2="{x + i * c}" y2="{y + size - 4}" stroke="{MUTED}" stroke-width="1"/>')
        out.append(f'<line x1="{x + 4}" y1="{y + i * c}" x2="{x + size - 4}" y2="{y + i * c}" stroke="{MUTED}" stroke-width="1"/>')
    for sq, m in marks.items():
        cx, cy = x + (sq % 3) * c + c / 2, y + (sq // 3) * c + c / 2
        color = RED if sq in highlight else INK
        out.append(f'<text x="{cx}" y="{cy + c * 0.3}" font-size="{c * 0.85}" text-anchor="middle" '
                   f'font-weight="700" fill="{color}" {FONT}>{m}</text>')
    return "".join(out)


def edge(x1, y1, x2, y2) -> str:
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{MUTED}" stroke-width="1.2"/>'


def label(x, y, text, size=15, color=INK, anchor="start", weight="400") -> str:
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {FONT}>{text}</text>')


def game_tree() -> str:
    s = 54
    w, h = 760, 330
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">']
    root = (330, 14)
    level1 = [(120, 128, {0: "X"}), (250, 128, {4: "X"}), (380, 128, {8: "X"})]
    level2 = [(30, 248, {0: "X", 1: "O"}), (120, 248, {0: "X", 4: "O"}), (210, 248, {0: "X", 8: "O"})]
    rx, ry = root
    out.append(mini(rx, ry, {}, s))
    for x, y, m in level1:
        out.append(edge(rx + s / 2, ry + s, x + s / 2, y))
        out.append(mini(x, y, m, s))
    out.append(edge(rx + s / 2, ry + s, 500, 150))
    out.append(label(510, 160, "… 9 positions", 15, MUTED))
    px, py = level1[0][0], level1[0][1]
    for x, y, m in level2:
        out.append(edge(px + s / 2, py + s, x + s / 2, y))
        out.append(mini(x, y, m, s))
    out.append(edge(px + s / 2, py + s, 300, 268))
    out.append(label(310, 278, "… 8 under each", 15, MUTED))
    for y, text in ((ry + 33, "depth 0: 1 position"), (py + 33, "depth 1: 9"), (level2[0][1] + 33, "depth 2: 9 × 8 = 72")):
        out.append(label(w - 10, y, text, 16, INK, "end", "700"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def undo_steps() -> str:
    s = 90
    w, h = 760, 200
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">']
    panels = [
        (40, {0: "X"}, (), "1. Play square 0,", "count from there"),
        (300, {1: "X"}, (), "2. With undo: square 0", "is cleared, then play 1"),
        (560, {0: "X", 1: "X"}, (0,), "3. Without undo: two X's,", "a position no game reaches"),
    ]
    for x, marks, hl, l1, l2 in panels:
        out.append(mini(x + 30, 10, marks, s, hl))
        out.append(label(x + 75, 132, l1, 15, INK, "middle"))
        out.append(label(x + 75, 152, l2, 15, INK, "middle"))
    out.append(f'<line x1="270" y1="20" x2="270" y2="170" stroke="{GOLD}" stroke-width="1" stroke-dasharray="4 4"/>')
    out.append(f'<line x1="530" y1="20" x2="530" y2="170" stroke="{GOLD}" stroke-width="1" stroke-dasharray="4 4"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def orderings_tree() -> str:
    """Every ordering of A, B, C as a decision tree; the first path is highlighted."""
    w, h = 760, 300
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">']
    def node(x, y, text, hot=False):
        fill = "#FFF4D6" if hot else "#FFFFFF"
        stroke = GOLD if hot else INK
        return (f'<rect x="{x - 30}" y="{y - 17}" width="60" height="34" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="{2.5 if hot else 1.5}"/>'
                + label(x, y + 6, text, 17, INK, "middle", "700"))
    def link(x1, y1, x2, y2, hot=False):
        return (f'<line x1="{x1}" y1="{y1 + 17}" x2="{x2}" y2="{y2 - 17}" stroke="{GOLD if hot else MUTED}" '
                f'stroke-width="{2.5 if hot else 1.2}"/>')
    ys = [30, 110, 190, 270]
    root = (380, ys[0])
    firsts = {"A": 140, "B": 380, "C": 620}
    edges, nodes = [], [node(*root, "start")]
    for a, x1 in firsts.items():
        hot1 = a == "A"
        edges.append(link(root[0], root[1], x1, ys[1], hot1))
        nodes.append(node(x1, ys[1], a, hot1))
        rest = [c for c in "ABC" if c != a]
        for i, b in enumerate(rest):
            x2 = x1 - 55 + i * 110
            hot2 = hot1 and b == "B"
            edges.append(link(x1, ys[1], x2, ys[2], hot2))
            nodes.append(node(x2, ys[2], a + b, hot2))
            c = [ch for ch in rest if ch != b][0]
            edges.append(link(x2, ys[2], x2, ys[3], hot2))
            nodes.append(node(x2, ys[3], a + b + c, hot2))
    out += edges + nodes
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "orderings-tree.svg").write_text(orderings_tree())
    print(f"wrote 1 diagram to {OUT}")
