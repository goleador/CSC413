"""Draw session 22's diagrams as inline SVG and paste them into slides.html.

Uses session 14's renderer (its Seq class), so the drawings match the ones
students saw there. Each diagram is drawn from the same facts as its .mmd
file next to this script. Run after editing either:

    python3 render.py

It replaces each region between <!-- svg:NAME --> and <!-- /svg:NAME --> in
../slides.html, and writes svg/NAME.svg for the notes.
"""

import importlib.util
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location(
    "uml14", HERE.parent.parent / "session-14-uml" / "diagrams" / "render.py")
uml14 = importlib.util.module_from_spec(_spec)
sys.modules["uml14"] = uml14
_spec.loader.exec_module(uml14)


def undo() -> str:
    """Game.undoLastMove, as the M3 handout describes it."""
    s = uml14.Seq(["caller", "Game", "Board"], gap=340)
    s.call("caller", "Game", "undoLastMove()")
    s.activate("Game")
    s.begin("alt", "history is empty", "caller", "Board")
    s.call("Game", "caller", "return Optional.empty()", ret=True)
    s.divider("else")
    s.self_call("Game", "move = history.remove(last)")
    s.call("Game", "Board", "undo(move)")
    s.self_call("Game", "sideToMove = sideToMove.opposite()")
    s.call("Game", "caller", "return Optional.of(move)", ret=True)
    s.end()
    s.deactivate("Game")
    return s.render("Sequence diagram of Game.undoLastMove")


DIAGRAMS = {"undo": undo}


def main() -> None:
    out_dir = HERE / "svg"
    out_dir.mkdir(exist_ok=True)
    slides = HERE.parent / "slides.html"
    html = slides.read_text()
    for name, make in DIAGRAMS.items():
        drawing = make().replace('id="', f'id="{name}-').replace("url(#", f"url(#{name}-")
        (out_dir / f"{name}.svg").write_text(drawing.replace(
            'style="', 'style="--slide-text:#1a1a1a;--slide-muted:#5a5a68;--code-bg:#f4f4f8;'
            '--slide-bg:#fff;--sfsu-gold:#c99700;background:#fff;', 1))
        pattern = re.compile(rf"(<!-- svg:{re.escape(name)} -->).*?(<!-- /svg:{re.escape(name)} -->)", re.S)
        html = pattern.sub(lambda m: f"{m.group(1)}\n{drawing}\n{m.group(2)}", html)
    slides.write_text(html)


if __name__ == "__main__":
    main()
