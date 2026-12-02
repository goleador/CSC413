"""Session 21: draws the FEN boards as SVG files (session 20's drawing code, plus queens and knights).

Run after changing a position below:

    python3 tools/boards.py

Writes diagrams/svg/NAME.svg, and copies kiwipete-steps into slides.html
between its <!-- svg:kiwipete-steps --> markers. The slides and the notes both use those files,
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
    "q": '<circle cx="9" cy="12" r="2.6"/><circle cx="16" cy="9" r="2.6"/><circle cx="22.5" cy="8" r="2.6"/>'
         '<circle cx="29" cy="9" r="2.6"/><circle cx="36" cy="12" r="2.6"/>'
         '<path d="M9 14 L13 31 H32 L36 14 L29 26 L22.5 11 L16 26 Z"/>'
         '<rect x="11" y="31" width="23" height="4" rx="1"/><rect x="10" y="35" width="25" height="4" rx="1"/>',
    "n": '<path d="M14 39 H34 Q33 30 31 24 Q35 21 33 13 Q29 7 21 7 L19 4 L17 8 Q12 12 10 20 L11 24 '
         'L15 25 L21 21 Q17 29 14 33 Z"/>'
         '<rect x="11" y="34" width="24" height="5" rx="1"/>',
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


def from_fen(placement: str) -> dict:
    """The pieces field of a FEN string, as a dict from square to piece letter."""
    pieces = {}
    for row, rank_text in enumerate(placement.split("/")):
        col = 0
        for ch in rank_text:
            if ch.isdigit():
                col += int(ch)
            else:
                pieces[f"{'abcdefgh'[col]}{8 - row}"] = ch
                col += 1
    return pieces


def board_by_rank(placement: str) -> str:
    """An empty board, then each rank's pieces in its own <g class="reveal rank-N">,
    from rank 8 down to rank 1, plus a gold outline per rank (hl-N) that the
    slide's CSS shows on the rank being asked about. Inlined into slides.html so
    each arrow press fills one row."""
    pieces = from_fen(placement)
    svg = board({})
    head, tail = svg.rsplit("</svg>", 1)
    out = [head.replace('role="img">', 'role="img" class="rank-steps">', 1)]
    for row in range(8):
        rank = 8 - row
        out.append(f'<rect class="hl hl-{rank}" x="{LABEL + 1.5}" y="{row * SQ + 1.5}" '
                   f'width="{8 * SQ - 3}" height="{SQ - 3}" fill="none" stroke="#C99700" stroke-width="4"/>')
    for row in range(8):
        rank = 8 - row
        out.append(f'<g class="reveal rank-{rank}">')
        for col, file in enumerate("abcdefgh"):
            sq = f"{file}{rank}"
            if sq in pieces:
                out.append(piece(pieces[sq], LABEL + col * SQ, row * SQ))
        out.append("</g>")
    out.append("</svg>")
    return "\n".join(out) + "\n"


def put_in_deck(name: str, svg: str) -> None:
    """Replaces the inline SVG between <!-- svg:NAME --> and <!-- /svg:NAME --> in slides.html."""
    deck_path = HERE.parent / "slides.html"
    deck = deck_path.read_text()
    start, end = f"<!-- svg:{name} -->", f"<!-- /svg:{name} -->"
    if start in deck:
        a = deck.index(start) + len(start)
        b = deck.index(end)
        deck_path.write_text(deck[:a] + "\n" + svg + deck[b:])


START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"
KIWIPETE = "r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R"
TOP3 = {s for s in from_fen(KIWIPETE) if s[1] in "876"}

BOARDS = {
    "fen-start": board(from_fen(START)),
    "kiwipete": board(from_fen(KIWIPETE)),
    "kiwipete-top": board({s: p for s, p in from_fen(KIWIPETE).items() if s[1] in "876"},
                          {s: "from" for s in TOP3}),
    "empty": board({}),
    "kiwipete-steps": board_by_rank(KIWIPETE),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, svg in BOARDS.items():
        (OUT / f"{name}.svg").write_text(svg)
    put_in_deck("kiwipete-steps", BOARDS["kiwipete-steps"])
    print(f"wrote {len(BOARDS)} boards to {OUT}, and the inline Kiwipete steps to slides.html")
