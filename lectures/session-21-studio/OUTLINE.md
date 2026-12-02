# Session 21 — Evolving and testing complex software · outline (revision 4, Dec 1)

**Wednesday December 2 · 75 min · in person · M8 due Mon Dec 7 · M9 pitch due Thu Dec 3**

## Revision 4 (Dec 1): backtracking made lighter

1. Working with existing code (10 min).
2. The challenge of testing a chess engine (5).
3. A gentle introduction to backtracking (10), on every ordering of A, B and
   C: the tree, choose/explore/unchoose, recursion, and putting state back.
   Deeper treatment is left to CSC 510.
4. Perft: backtracking as a testing tool (10).
5. FEN (8).
6. M8 work (20).
7. Three takeaways, then M9 and announcements (10).

## Revision 3 (Dec 1, after an external review)

The session is now built around one question: **how do we change complex
software without breaking what already works?** It runs in eight parts, each
starting from a problem:

1. Changing software that already works (7 min).
2. How do we know the engine still works? (5)
3. Perft on tic-tac-toe, with the game tree and formula against rules (10).
4. Implementing perft: recursion, backtracking, the invariant, the oracle,
   and why counts aren't proof (12).
5. To chess (4).
6. FEN: why, the format, and Kiwipete (10).
7. M8 work (15).
8. M9 and announcements, forming groups (10).

The run sheet has the slide-by-slide timing. The plan below is revision 2,
kept for the record.

## The point, in one sentence

*A count you can check against published numbers turns "is my engine
right?" into a test, and it only works if every move can be taken back
exactly.*

That second half is Monday's lesson again: taking a castle or an en passant
capture back needs history the board doesn't hold.

Students leave with:

- a committed `PerftTest`: green on the start position, red on Kiwipete;
- an M9 group of 2–4 and a draft `m9-pitch.md`.

## Plan

| Min | Part | Active |
|---|---|---|
| 0–2 | **Agenda.** Recap, counting, FEN, your perft test, M9. | |
| 2–17 | **1. Working in code that already exists.** Maintenance is 40–80% of software cost, most of it enhancements (Glass). Eagleson's law: your own code is a stranger's after six months. Five habits: run it, read the tests, check the coverage, ask then check, write it down. Demo: coverage on Monday's obvious fix shows the shuffle branch never ran. The agent as a reader ("Don't change anything…", ask for file and line). Their turn: ask their agent what castling needs remembered, and check one line. Then Monday's four steps on M8. | ask and check, 3 |
| 17–27 | **2. Counting by trying every move, on tic-tac-toe.** Predict depth 1 and 2. Run depths 1–6. Why depth 6 < 15,120 × 4. Broken `undo`. The counts as a `@CsvSource` test. | predict, 3 |
| 27–35 | **3. FEN.** Read the start FEN. Pairs decode Kiwipete's first three ranks. Which fields are history? | decode in pairs, 4 |
| 35–55 | **4. Studio: your perft test.** Same as before. | 20 |
| 55–58 | **5. What's changed.** Same as before. | |
| 58–73 | **6. Your M9 group and pitch.** Form groups (3), write (9), one or two read-outs. | form and write, 12 |
| 73–75 | **Before you go.** Push the red test tonight. Pitch tagged `pitch-m9` by Thursday 11:59 PM. Next: Monday, review for the final. | |

**Active minutes:** 3 + 3 + 4 + 20 + 12 = 42.

*Revision 2, Dec 1: part 1 rewritten around working in existing code, at the instructor's request.*

## Demo

`lectures/session-21-studio/demo/TicTacToe.java`, with one `main` that prints
the counts for depths 1–6, and a `./slide` script like session 20's:

- `./slide 2` runs the correct version;
- `./slide 2b` swaps in the broken `undo` and runs that.

The numbers were checked by an independent count: 9, 72, 504, 3,024, 15,120,
54,720.

## Rule 2: no milestone solution bodies

`Perft.count` is a required M8 method, so its body never appears.
Tic-tac-toe's `count` has the same shape: play each move, count from there,
undo. It's on a different game, and the M8 handout already describes the
algorithm in a sentence. **Is that close enough for you, or should
tic-tac-toe stay prose-only?**

## Deliverables after approval

- `OUTLINE.md` (this), `slides.html`, `slides.md`, `slides.css`, and
  `notes.md`, in session 20's look.
- `demo/` with `TicTacToe.java` and `./slide`, run-checked.
- A Kiwipete board as SVG, from session 20's `tools/boards.py` with knight
  and queen shapes added.
- `notes-INSTRUCTOR-ONLY.md`: the run sheet and the answers for decoding
  Kiwipete.
- The week 15 page links session 21.

## Already done (Dec 1)

- `assignments/m8-special-moves/handout.md`: castling and en passant, FEN,
  the perft test, `DECISIONS.md`, and `m8-submission.md`. Required entry
  points are `engine.Fen.load(String)` and `engine.Perft.count(Game, int)`.
- `assignments/m9-your-idea/handout.md`: the pitch, rules, demo day and
  defense, the extra credit, and grading.
- `Syllabus.md` and `index.html`:
  - M0–M9;
  - the lowest of M0–M8 is dropped;
  - extra credit;
  - the AI note;
  - schedule rows 13–17;
  - a December 1 revision.
- `weeks/week-15.html`.
