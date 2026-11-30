"""Session 20: draws the castling and en passant boards as SVG files.

Run after changing a position below:

    python3 tools/boards.py

Writes diagrams/svg/NAME.svg. The slides and the notes both use those files,
so the boards look the same everywhere. The pieces are drawn shapes, not font
symbols, so they look the same in every browser.
"""

import pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "diagrams" / "svg"

SQ = 44                 # square size
LABEL = 20              # room for rank and file labels
LIGHT, DARK = "#EEE6D2", "#B58863"
MARK = {"from": "#E9C46A", "to": "#F4A261", "attack": "#E07A7A"}
INK = "#14213D"

# Simple drawn pieces on a 45 x 45 grid, so the boards don't depend on which
# fonts have chess symbols. White pieces are white with a dark outline.
SHAPES = {
    "p": '<circle cx="22.5" cy="14" r="6"/>'
         '<path d="M15 35 Q15.5 24 22.5 21.5 Q29.5 24 30 35 Z"/>'
         '<rect x="11" y="34" width="23" height="5" rx="1"/>',
    "r": '<path d="M11 9 h5 v4 h4.5 v-4 h4 v4 h4.5 v-4 h5 v9 h-23 Z"/>'
         '<rect x="14" y="18" width="17" height="16"/>'
         '<rect x="10" y="34" width="25" height="5" rx="1"/>',
    "k": '<rect x="21" y="5" width="3" height="13"/><rect x="17" y="8" width="11" height="3"/>'
         '<path d="M13 34 Q11 21 22.5 19 Q34 21 32 34 Z"/>'
         '<rect x="11" y="34" width="23" height="5" rx="1"/>',
    "b": '<circle cx="22.5" cy="9" r="3"/>'
         '<path d="M15 34 Q13.5 23 22.5 12.5 Q31.5 23 30 34 Z"/>'
         '<rect x="12" y="34" width="21" height="5" rx="1"/>',
}


def piece(code: str, x: float, y: float) -> str:
    """One piece; code is 'K' for a white king, 'k' for a black one."""
    white = code.isupper()
    style = f'fill="#FFFFFF" stroke="{INK}" stroke-width="1.6"' if white else f'fill="{INK}" stroke="{INK}" stroke-width="1"'
    extra = ""
    if code.lower() == "b":   # the bishop's slit
        extra = f'<path d="M20 21 L26 27" stroke="{"#FFFFFF" if not white else INK}" stroke-width="2"/>'
    return (f'<g transform="translate({x} {y}) scale({SQ / 45:.4f})" {style} stroke-linejoin="round">'
            f'{SHAPES[code.lower()]}{extra}</g>')




def board(pieces: dict, marks: dict | None = None, removed: tuple = ()) -> str:
    """An SVG board. pieces maps 'e1' to 'K'; marks maps a square to from/to/attack;
    removed squares get a red cross."""
    marks = marks or {}
    w = LABEL + 8 * SQ
    h = 8 * SQ + LABEL
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'role="img">']
    for row in range(8):
        rank = 8 - row
        y = row * SQ
        out.append(f'<text x="{LABEL / 2}" y="{y + SQ / 2 + 5}" font-size="13" fill="#6B6B6B" '
                   f'text-anchor="middle" font-family="sans-serif">{rank}</text>')
        for col, file in enumerate("abcdefgh"):
            sq = f"{file}{rank}"
            x = LABEL + col * SQ
            dark = (col + rank) % 2 == 1   # a1 is dark
            fill = MARK.get(marks.get(sq), DARK if dark else LIGHT)
            out.append(f'<rect x="{x}" y="{y}" width="{SQ}" height="{SQ}" fill="{fill}"/>')
            if sq in pieces:
                out.append(piece(pieces[sq], x, y))
            if sq in removed:
                m = SQ * 0.25
                out.append(f'<path d="M{x + m} {y + m} L{x + SQ - m} {y + SQ - m} M{x + SQ - m} {y + m} '
                           f'L{x + m} {y + SQ - m}" stroke="#B3261E" stroke-width="4" stroke-linecap="round"/>')
    for col, file in enumerate("abcdefgh"):
        out.append(f'<text x="{LABEL + col * SQ + SQ / 2}" y="{8 * SQ + 15}" font-size="13" fill="#6B6B6B" '
                   f'text-anchor="middle" font-family="sans-serif">{file}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


PAWNS = {s: "P" for s in ("a2", "b2", "c2", "d2", "f2", "g2", "h2")}
CASTLE = {**PAWNS, "e1": "K", "a1": "R", "h1": "R", "e8": "k"}
KINGS = {"e1": "K", "e8": "k"}


def without(d: dict, *squares: str) -> dict:
    return {k: v for k, v in d.items() if k not in squares}


BOARDS = {
    "castle-before": board(CASTLE),
    "castle-kingside": board({**without(CASTLE, "e1", "h1"), "g1": "K", "f1": "R"},
                             {"e1": "from", "h1": "from", "g1": "to", "f1": "to"}),
    "castle-queenside": board({**without(CASTLE, "e1", "a1"), "c1": "K", "d1": "R"},
                              {"e1": "from", "a1": "from", "c1": "to", "d1": "to"}),
    "castle-attacked": board({**CASTLE, "c4": "b"},
                             {"c4": "attack", "d3": "attack", "e2": "attack", "f1": "attack"}),
    "ep-1": board({**KINGS, "e5": "P", "d7": "p"}, {"e5": "from"}),
    "ep-2": board({**KINGS, "e5": "P", "d5": "p"}, {"d7": "from", "d5": "to"}),
    "ep-3": board({**KINGS, "d6": "P"}, {"e5": "from", "d6": "to"}, removed=("d5",)),
    "ep-question": board({**KINGS, "e5": "P", "d5": "p"}, {"d5": "to"}),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, svg in BOARDS.items():
        (OUT / f"{name}.svg").write_text(svg)
    print(f"wrote {len(BOARDS)} boards to {OUT}")
