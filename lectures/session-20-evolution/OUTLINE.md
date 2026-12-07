# Session 20 — Changing code you didn't write: evolution, debt, and oracles · outline (revision 1, Nov 29)

**Monday November 30 · 75 min · Objectives 7 and 8 · M7 was due Mon Nov 16 · M8 (special moves, proved by perft) opens today**

## The rest of the course (proposed)

The remaining work is AI-native and done in teams. Students specify and
verify, agents write most of the code, and the teams decide what to build.
Learning is checked by the oracle, the decision record, and the individual
defense.

| Session | Date | Class | Milestone |
|---|---|---|---|
| 20 | Mon Nov 30 | Changing code you didn't write: evolution, debt, oracles (this outline) | **M8 opens.** Teams form |
| 21 | Wed Dec 2 | Studio: team agent setup, perft harness started in class, extension pitches | Pitch due Thu Dec 3 |
| 22 | Mon Dec 7 | Review for the final, plus a short M8 retrospective | **M8 due** |
| 23 | Wed Dec 9 | **Demo day**: each team shows its extension | — |
| — | Mon Dec 14, 8–10 | Final exam | **M9 due**: final submission and individual defense |

**M8, the merge of old M8 (perft) and old M9 (castling and en passant):
"Special moves, proved by perft."** One team repository.

- *Floor* (the same for every team): castling and en passant, plus a JUnit
  perft harness that matches the published counts for three positions:
  - the start position, depths 1–4 (20 / 400 / 8,902 / 197,281);
  - "Kiwipete", depths 1–3 (48 / 2,039 / 97,862);
  - position 3, depths 1–4 (14 / 191 / 2,812 / 43,238).

  The start position alone never reaches castling or en passant by depth 4,
  so loading a position from a FEN string is part of the floor. An agent may
  write it.
- *The team decides* how `Move`, `Board`, and `Game` change to represent
  history, and records each decision in `DECISIONS.md`.
- *AI scope*: agents may write anything, rules included. What the students
  own: the spec they hand over, the oracle, the review, and the record.
- *Submission*: `m8-submission.md` per team, plus one paragraph per member
  saying what they owned.

**M9 (old M10), "Your engine, your idea": final project and defense.**

- Each team pitches an extension in session 21 and builds it through
  Dec 13. There's no fixed list; the pitch says why it's interesting and how
  the team will know it works.
- Example directions, to start the conversation rather than limit it:
  - a computer opponent (minimax), playable against your Swing view;
  - Chess960, or another variant, added without forking the rules;
  - a UCI adapter so a standard chess GUI can drive the engine;
  - PGN import and export, replaying famous games;
  - two players on two machines;
  - a puzzle mode that checks the solution;
  - a commentator that explains why a move is illegal.
- Ambition is rewarded. A pitch that reaches far and lands partway, with an
  honest record, can score as well as a safe one finished.
- *Individual defense*: each member walks through one part they owned and
  one decision from `DECISIONS.md`, and changes something by hand with no
  agent.

## Session 20

Students have changed only code they wrote, plus views an agent generated
behind a seam they designed. M8 is the first time an agent may change the
rules, and the first time a new feature breaks an assumption the whole
design rests on: castling moves two pieces, en passant captures a piece that
isn't on the destination square, and both depend on history the board
doesn't keep.

One idea: *most work on software is changing it, and with an agent the cost
moves from writing code to knowing whether a change is right. Before you
change a design, find the assumptions it rests on and get an oracle that
will tell you when you've broken something. Then hand the change over in
small steps, and write down the decisions.*

What students should be able to do after class, on any project:

1. Explain why code is changed more often than written, and what that means
   when an agent writes it quickly.
2. Find the hidden assumptions in a design, such as "the next song is the
   one after the current one" or "a move moves one piece", and predict which
   classes a new feature will touch.
3. Pin current behaviour with characterization tests before changing it, and
   use an oracle as the check for an agent's change.
4. Name technical debt (deliberate or accidental, careful or reckless),
   including the kinds an agent adds fast: duplicated code, code nobody has
   read, and instructions that no longer match the code.
5. Write a decision record: the context, the decision, the alternatives
   considered, and the consequences.

**What students have seen:**
- Session 11: refactoring and code smells; refactor under green tests.
- Session 12: information hiding.
- Session 15: Command; `Move` stores `captured` so undo can work.
- Session 16: the seam, and "a new view changes nothing else."
- Session 17: `AGENTS.md` (do / don't / check / stop); one run per branch.
- Session 18: the `Playlist` bugs; the debugger; logging.
- Session 19: partitions, boundaries, weak tests, and oracles; perft defined
  with the four start counts; "M8 is a perft harness."
- The engine at `m7`:
  - `Move(from, to, moved, captured, promotesTo)`;
  - `MoveGenerator.legalMoves(board, side)`;
  - `Game` keeps the history for `undoLastMove`.

**Not shown:**
- No castling or en passant bodies; no perft body; no FEN parser. Each
  appears only as a description of the behaviour, or as a question about
  which classes it touches.
- The agent demo runs on `Playlist`, not on the engine.

## 1. Where we are (0–5 min)

- Everything you've built so far was code you wrote. From today, agents
  write most of the code, teams decide what to build, and your job is to
  know whether it's right.
- The plan for the last three weeks on one slide: M8, the pitch, demo day,
  and the defense.

## 2. Software is mostly changed (5–12 min)

- Most of a program's cost comes after its first version: fixes, new
  features, new platforms. (Lehman's laws, in one sentence: a program in use
  must keep changing, or it becomes less useful.)
- An agent makes writing cheap, but not knowing whether the code is right.
  So the questions that matter in maintenance matter more:
  - What does this code assume?
  - How will I know I broke something?
  - Can someone (or an agent) change it next month?
- Question slide: in M7, which took longer, generating the Swing view or
  checking it? (Reveal: their own `m7-submission.md` answers, read out.)

## 3. A feature that breaks an assumption: `Playlist` (12–25 min)

- **The request:** shuffle, with no song repeated until every song has
  played; `previous()` goes back through the songs you actually heard.
- **Exercise (3 min, pairs):** read `Playlist` from session 19. What does
  `next()` assume? Which fields and methods have to change?
- Collect the answers, then reveal: `next()` assumes the next song is
  `current + 1`, and the playlist keeps no history at all. The new feature
  needs a record of what was played, and that isn't one line in `next()`.
- **The general move:** before you change a design, list what it assumes.
  An assumption hides in a signature (what a method is given), a field
  (what's remembered), or a loop (what's assumed to happen once).

## 4. Live: an agent changes code safely (25–45 min)

On the session 19 `Playlist` project, with Claude Code on screen:

1. **Pin what works.** Run session 19's `PlaylistTest`, then add two
   characterization tests for behaviour shuffle must not break (wrapping
   after the last song; `nowPlaying` before the first call). This is the
   regression net.
2. **Write the spec as tests.** Write three tests for shuffle *by hand*,
   from the request rather than from code:
   - every song appears once before any repeats;
   - `previous()` returns what was played;
   - a fixed seed gives a fixed order.
   Watch them fail. This is the oracle for this change.
3. **Hand it over.** Use a short `AGENTS.md` (do / don't / check / stop,
   from session 17): don't change the existing tests; run them; stop and
   ask before changing a public signature.
4. **Judge it.** Read the diff:
   - Did it add history, or fake it?
   - Did any existing test change?
   - Is anything duplicated?

   Students call out what they'd keep or reject.

Whatever the agent produces is used as it comes; if it's right, the review
says so.

## 5. Technical debt (45–53 min)

- Ward Cunningham's metaphor: shipping code you don't fully understand is
  borrowing; every later change pays interest until you repay it.
- Fowler's quadrant on one slide: deliberate or inadvertent, prudent or
  reckless, with one example of each from the course (e.g. "no castling
  yet" in `Move` is deliberate and prudent).
- Debt an agent adds fast, each with a check:
  - duplicated code: search for it;
  - code nobody on the team has read: the review in `mX-submission.md`;
  - instructions that drift from the code: re-read `AGENTS.md` at each
    milestone.
- **Decision records** as the repayment plan: a short `DECISIONS.md` entry
  (context, decision, alternatives, consequences). Write one live for the
  shuffle change.

## 6. Your engine: the assumption hunt (53–68 min)

- **Teams, 12 min, on their own engines:** find where your design assumes
  - a move moves exactly one piece;
  - a captured piece stands on the move's destination square;
  - legality depends only on the board, not on what happened before.

  For each: file and line, and the classes castling or en passant will
  have to touch. (Hints by signature only: `Move`'s fields, what
  `MoveGenerator.legalMoves` is given, what `Board.undo` restores.)
- Two teams read out; compare. No designs are decided in class. That's the
  team's first `DECISIONS.md` entry.

## 7. M8 and the oracle (68–73 min)

- Why perft is the safety net for handing the rules to an agent: any
  mistake shows up as a wrong number.
- The start position never reaches castling or en passant by depth 4, so
  two more positions, set up from FEN strings, are part of M8. FEN is
  described in one line; the handout has the format.
- Teams form tonight. The pitch for the extension is Wednesday's work.

## 8. Exit question (73–75 min)

> A to-do app sorts tasks by due date. The team adds "repeat every week."
> Name one assumption in the current design this breaks, and one test you'd
> write before letting an agent make the change.

## Active minutes

- `Playlist` assumption exercise, 3, plus collection 3.
- Live agent demo (students call the review), 20.
- Quadrant examples, 3.
- Assumption hunt in teams, 12, plus read-outs 3.
- Exit question, 2.

About 46 minutes.

## Deliverables after approval

- `demo/`: `Playlist.java` as at session 19; `PlaylistTest.java` with the
  two characterization tests and three shuffle tests; `AGENTS.md`; the
  agent's result committed as run in rehearsal, for the notes. Run-checked
  against JUnit 5.12.2.
- `notes.md`, `slides.html`, `slides.md`, `notes-INSTRUCTOR-ONLY.md` (demo
  script, assumption-hunt answers for the reference engine, timing).
- M8 handout (`assignments/m8-special-moves/handout.md`) and its starter
  recipe; `m8` tag pushed the day it goes live (I'll ask first).
- `weeks/week-15.html`. Index and `Syllabus.md`:
  - calendar rows 13, 15, 16, and 17;
  - milestones M0–M9;
  - teams of 2–4 from M8 on;
  - an AI scope note: agents may write rules code from M8 on.

## Open questions

1. **Teams.** I'd go back to teams of 2–4 in **one shared repository**
   (built from one member's engine), with every member committing and owning
   a part. Or do you want to keep individual repos with comparison groups?
2. **Renumbering.** Merged milestone = M8, final = M9, so the course has
   M0–M9. Or keep the "M10 defense" name to avoid another renumber?
3. **AI scope.** The earlier plan had castling and en passant hand-written.
   I've dropped that: the oracle and the defense check the learning. Agree?
4. **Defense logistics.** In the exam slot on Dec 14 (which also holds the
   written final), or in 10-minute slots Dec 10–11?
5. **Monday in person or Zoom?** It changes "pairs" to breakout rooms, and
   the read-outs.
