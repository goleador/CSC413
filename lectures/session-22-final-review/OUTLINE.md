# Session 22 — Review for the final, and the M8 clinic · outline (revision 2, Dec 6)

**Monday December 7 · 75 min · in person · Objectives: all (review) · M8 due Wednesday Dec 9, 11:59 PM (extended) · M9 demo day Wednesday**

## Week 16 at a glance

| Day | Class | Due |
|---|---|---|
| Mon Dec 7 | Session 22: final review, M8 clinic, demo-day logistics (this outline) | **M8**, 11:59 PM |
| Wed Dec 9 | Session 23: **demo day and defenses**, 5 minutes per group with a hard stop | — |
| Fri Dec 11 | Last day of classes | — |
| Mon Dec 14, 8–10 AM | **Final exam**: a Canvas quiz on your own computer, in the front rows | **M9**, 11:59 PM |

Decided Dec 6:
- The final is a Canvas quiz built the same way as the midterm
  (`grading/midterm/build_canvas_quiz.py`).
- It is cumulative, with about 60% on material after the midterm.
- Monday's "M8 retrospective" slot becomes an M8 clinic, because class is
  before the deadline. The retrospective becomes part of each group's defense.

## The point, in one sentence

*The final asks you to recognise each idea from this semester in a small
example you haven't seen before, so practise by naming the idea and saying
why it fits.*

There is no new concept. The session follows session 13: the topic list,
then practice in the exam's formats, then open questions. *Revision 2, Dec 6:
no pair work. Each problem has a question slide and an answer slide, and the
answers are in the student notes.* The clinic
applies the M8 handout's "when a count is wrong, divide" to students' own
engines.

## What students have seen (sessions 14–21)

| Session | Idea a final question can test |
|---|---|
| 14 UML | Read a class diagram (association, composition, inheritance, multiplicity) and a sequence diagram (who calls whom, in what order) |
| 15 Patterns | Command (a move as an object that can be undone) and State (behaviour that depends on a mode): recognise the problem each one solves |
| 16 MVC | Which part owns a responsibility: model, view, or controller; the model never imports the view |
| 17 Agents | The seam: an interface you write, behind which an agent generates code; written instructions; reviewing a diff |
| 18 Debugging | Reproduce, hypothesise, test the hypothesis, fix; read a stack trace; bisect by halving |
| 19 Unit testing | Equivalence classes and boundaries; arrange-act-assert; `@ParameterizedTest`; what an oracle is |
| 20 Maintenance | Find the assumption a feature breaks; characterization tests before a change; old tests green plus a new red test |
| 21 Perft and FEN | Counting by trying every move (choose, explore, unchoose); why undo must be exact; reading FEN fields; counts as an oracle, and why counts aren't proof |

Before writing practice problems I'll check each idea against the session's
`notes.md`, so every practice problem uses only terms students were taught.

## Plan

| Min | Part | Active |
|---|---|---|
| 0–2 | **Agenda.** The final, practice, the M8 clinic, Wednesday. | |
| 2–8 | **The final.** Canvas, 2 hours, closed resource, front rows, computer and charger. The format, how many points the dropdowns, short answers and code question are worth, what's covered, and the 60/40 weighting. DPRC letters. | |
| 8–16 | **The topic list.** One slide for sessions 3–12, pointing to session 13's study guide. One slide per session for 14–21, using the table above. | |
| 16–52 | **Practice, P1–P13.** One slide per question, then one slide with its answer. About a minute to write an answer down, I call on someone, then the answer slide. P1–P6 cover sessions 14–17, P7–P12 sessions 18–21, and P13 is a code question in question 22's format, given about 5 minutes. | answer first, ~13 |
| 52–68 | **M8 clinic.** The divide procedure from the handout, shown on session 21's `TicTacToe` with a planted bug: per-first-move counts against the correct ones, find the move that differs, go one level down. Then students run divide on their own red perft test, and I walk the room. No `Perft.count` body on the projector. | own engine, 12 |
| 68–75 | **Wednesday.** The demo order (posted on the week 16 page), 5 minutes with a hard stop, the laptop running before your turn, the check run live, one question each. M9 is due Mon Dec 14. Open questions. | |

**Active minutes:** about 13 writing answers before the reveals, plus 12 in the clinic.

## Rule 2

- No `Perft.count`, `Fen.load`, castling, or en passant bodies, on slides or
  in the clinic. The divide demo is on tic-tac-toe, as in session 21.
- No practice problem repeats a final-exam question in any form a student
  could memorise. I'll write the final and the practice set together, so
  each final question can be checked against the practice problems.

## Demo (clinic)

`lectures/session-22-final-review/demo/`: session 21's `TicTacToe.java`, with
a `divide(depth)` that prints the count under each first move, and a
`./slide` script:

- `./slide 1` runs the correct version and prints a divide at depth 3;
- `./slide 1b` plants a bug that only shows up after one particular first
  move (for example, a corner move's undo leaves a mark behind) and divides.
  Students compare the two printouts, find the move, and go one level down.

The correct counts will be checked against session 21's independent count.

## Deliverables after approval

- `OUTLINE.md` (this file), `slides.html`, `slides.md`, `slides.css`, and
  `notes.md`, in session 21's style. `notes.md` doubles as the student study
  guide for the final.
- `notes-INSTRUCTOR-ONLY.md`: the run sheet only. The answers are on the
  slides and in `notes.md`.
- `demo/` with the divide version of `TicTacToe` and `./slide`, run-checked.
- `weeks/week-16.html`, linked from `index.html` and from week 15's
  "next" link, with session 22, demo day, and the final's format.
- A Syllabus revision (Dec 6) announcing the final's format.

## Also this week, outside the deck

1. **The final exam.** `grading/final/`: a `build_canvas_quiz.py` adapted
   from the midterm's, `final.md`, the QTI zip, and
   `final-key-INSTRUCTOR-ONLY.md`. A draft goes to you before Wednesday.
2. **The demo-day run sheet** (`grading/m9-demo-day-INSTRUCTOR-ONLY.md`):
   the group order, a 5-minute timer plan, and one defense question for each
   member, drawn from the part they own in the pitch and, once M8 is in,
   from `DECISIONS.md`.

## Open questions for you

1. **Pitches.** Only 3 `pitch-m9` tags are in the roster repositories. The
   other groups' repositories were submitted on Canvas, and there's no
   Canvas token on this machine (`grading/canvas.env`). Can you add one, or
   paste the list of group repository links?
   - Muska, Khushi Yadav, Drose888888: a computer opponent.
   - Andrew Lin, Chen-Wei Fan, Hsuan-Lu Yang: draw rules.
   - Ivelisse Garcia, Ali Sobhy: a narrator and effects. Its base goal names
     no automated check, and the pitch has no section 8, Risk. Ask for both
     before Wednesday?
2. **The final's point split.** Proposed: 2 hours and 100 points. About 20
   short questions at 3 points each, mostly dropdowns with a few short
   answers (about 60 minutes), plus two code questions at 20 points each
   (about 50 minutes), one written before the midterm and one after. Is that
   right?
3. **Demo day timing.** About 30 students in groups of 2–4 makes 8 to 11
   groups. 11 groups at 5 minutes plus changeover fill 75 minutes, with no
   slack. If there are more than 10 groups, should the last ones defend
   during Monday's clinic, or after the final?
