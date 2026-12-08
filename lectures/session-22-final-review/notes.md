# Session 22 — Review for the final, and the M8 clinic

Today has no new concept. It gets you ready for three deadlines:

| When | What |
|---|---|
| **Wed Dec 9, 11:59 PM** | M8 is due (extended from tonight) |
| **Wed Dec 9, in class** | M9 demo day and defenses |
| **Mon Dec 14, 8:00–10:00 AM** | The final exam |
| **Mon Dec 14, 11:59 PM** | M9 is due |

1. **The final exam.** What it looks like, what it covers, how to study.
2. **The topics.** Sessions 3 to 12 in a list. Sessions 14 to 21 one at a
   time, each with the idea a question can test.
3. **Practice on your engine: sessions 14 to 17.** UML, patterns, MVC,
   agents.
4. **Practice on your engine: sessions 18 to 21.** Debugging, testing,
   maintenance, perft and FEN.
5. **Practice: code.** A short class, in the final's format.
6. **The M8 clinic.** When your perft count is wrong, divide.
7. **Wednesday.** How demo day runs.

These notes double as the study guide for the final. The practice problems
in sections 3 to 5 are the kind of question the exam asks, each followed by
its answer. None of them *is* an exam question.

## 1. The final exam

**Monday December 14, 8:00–10:00 AM, Thornton 210.** It's a Canvas quiz,
built the same way as the midterm, taken on your own computer.

- **Bring** your computer, its charger, and a pencil and an eraser for
  scratch work.
- **Sit in the front rows**, so I can walk round the room.
- **Closed resource.** The quiz is the only thing open: no notes, no other
  tabs or programs, no phone, no AI tools.
- **DPRC accommodations:** if you have a letter and haven't sent it to me,
  send it today, so the arrangements are made in time.

| Questions | Format | Points |
|---|---|---|
| 1–20 | Short questions. Most are dropdowns: choose the relationship, the pattern, the role, the test case. A few take two or three sentences. | 3 each, 60 |
| 21 | Write a small class, from material before the midterm | 20 |
| 22 | Write a small class, from material after the midterm | 20 |

Budget about 60 minutes for 1 to 20 and 50 for the two code questions,
which leaves 10 to check. As on the midterm, the Tab key leaves the answer
box, so indent with spaces or not at all. Indentation isn't graded.

**What it covers.** Everything from session 3 to session 21. About 60% of
the points are on material after the midterm (sessions 14 to 21), and
about 40% on material before it (sessions 3 to 12).

**How to study.** Answer the practice problems on paper, without notes,
before you read each answer. When a question asks *why*, give
the consequence, not just the name of the principle. For sessions 3 to
12, use the [midterm study guide](../session-13-midterm-review/study-guide.md)
and its coding bank again. Your midterm feedback tells you which of those
to start with.

## 2. The topics

### Before the midterm: sessions 3 to 12

The [midterm study guide](../session-13-midterm-review/study-guide.md)
covers these in full.

- **Modeling:** value, identity, or closed set; `record`, `class`, `enum`;
  `equals` and `hashCode`; immutability; validation in the constructor.
- **Composition and inheritance:** has-a and is-a; `abstract`, `super`,
  `protected`, `@Override`; override and overload; dynamic dispatch;
  interface or abstract class.
- **Collections, generics, exceptions:** `List`, `Set`, `Map`, and
  `Deque` as a stack; declaring the interface type; removing while
  iterating; five ways of saying no; checked and unchecked exceptions.
- **Design quality:** cohesion and coupling; dependency direction; SOLID;
  dependency inversion and dependency injection.
- **Refactoring:** same behaviour, better structure; smells and their
  refactorings; two hats.
- **Information hiding:** invariants; leaking mutable state; tell, don't
  ask; hiding decisions that might change.

### After the midterm: sessions 14 to 21

For each session, the idea a question can test, and where it's taught.

**Session 14, UML.** A class diagram shows what's true at every moment; a
sequence diagram shows one run of one method.

| Relationship | In the code |
|---|---|
| dependency (dashed, open arrow) | a parameter, a local variable, a static call |
| association (solid, open arrow) | a field |
| aggregation (hollow diamond at the whole) | a field holding parts that also live elsewhere |
| composition (filled diamond at the whole) | a field holding a part only the whole uses |
| inheritance (hollow triangle at the parent) | `extends` |
| realization (dashed, hollow triangle at the interface) | `implements` |

Each relationship in one line, read as the first class talking to the
second:

| Relationship | In one line | Example |
|---|---|---|
| dependency | "I use you for a moment." | `MoveGenerator` reads the board it's handed and keeps nothing. |
| association | "I know about you." | The controller keeps a reference to the view. |
| aggregation | "I hold you, but you live on without me." | The board holds pieces; a captured piece lives on in `Move.captured`. |
| composition | "I own you; no one else touches you." | `Game` owns its board; only `Game` changes it. |
| inheritance | "I am a kind of you." | A `Rook` is a `Piece`. |
| realization | "I keep your promise." | `SwingView` implements `BoardView`. |

In a sequence diagram, time runs down the page. A call is a solid arrow
and a return is dashed. `loop` repeats, `alt` chooses one branch (an if
with an else), and `opt` runs or doesn't (an if with no else).
[Session 14 notes](../session-14-uml/notes.md) §3 and §5.

**Session 15, design patterns.** A pattern is a known solution to a
problem that keeps coming back. Know the problem each one solves:

| Pattern | The problem |
|---|---|
| **Command** | A request happens once and is gone, and you want to store it, undo it, or replay it. Make it an object that records what it needs to reverse itself. |
| **State** | An object behaves differently in each mode, and every method has a `switch` on the mode. Make each mode a class behind one interface. |
| Factory, Factory Method | Creating an object needs a decision you want in one place |
| Facade | Callers need one simple entry to a complicated subsystem |
| Decorator | You want to add behaviour to an object without changing its class |

The final asks most about Command and State. A command must record what it
destroys when it's created, because afterwards nothing else knows.
[Session 15 notes](../session-15-design-patterns/notes.md) §7 and §8.

**Session 16, MVC.** Three questions place any line of code: a rule or the
state it works on is **model**; what the user sees, or how they type or
click, is **view**; taking a request, running the rule, and telling the
view is **controller**. The dependency rule: the model knows nothing about
the view or the controller; the view reads the model and never changes it;
the controller holds the view as an interface. Three tests show the split
is right: the model runs with no screen, a new view changes nothing else,
and a rule changes in one place.
[Session 16 notes](../session-16-mvc/notes.md) §2–4.

**Session 17, working with a coding agent.** Write the rules in a file the
agent reads (`AGENTS.md`): do, don't, how to check its work, and when to
stop and ask. Review what it wrote: the diff's file list, the rules, and
running the program, because passing tests don't test a window.
[Session 17 notes](../session-17-ai-views/notes.md) §3 and §4.

**Session 18, debugging.** Five steps in order: reproduce it, read the
evidence, make one guess you could prove wrong, test the guess without
changing anything, then fix it and keep a test. In a stack trace, read the
first line for what went wrong, then open the first frame in your own
code; with `Caused by`, read the last one first. A trace says where the
program failed, and the mistake may be earlier.
[Session 18 notes](../session-18-debugging/notes.md) §1 and §2.

**Session 19, unit testing.** Split the inputs into equivalence
partitions, one test each at least, and test both sides of every
boundary. Expected values come from the specification, not from running
the code. One behaviour per test. Coverage shows which lines no test ran,
not that the ones it ran are right. A test oracle is an independent source
of the right answer.
[Session 19 notes](../session-19-unit-testing/notes.md) §3, §6, and §7.

**Session 20, maintenance.** Before changing code, find the assumption the
new feature breaks: what must the feature know, what do the fields
remember, and what is each method given? If the answer isn't in the
fields or the parameters, the change is bigger than one method. Then:
keep the old tests, write the new test and watch it fail, say what the gap
is, run every test, read the diff.
[Session 20 notes](../session-20-evolution/notes.md) §3 and §4.

**Session 21, perft and FEN.** Backtracking is choose, explore, unchoose.
Perft counts every sequence of exactly *d* moves and tests three
operations: generate, play, and undo. A wrong count proves a bug; a right
count is strong evidence, not proof. FEN writes a position on one line:
pieces, side to move, castling rights, en passant square, then two
counters. The fields after the board are history the board alone doesn't
hold.
[Session 21 notes](../session-21-studio/notes.md) §3–5.

## 3. Practice on your engine: sessions 14 to 17

Every problem uses the engine you built. In class, each one starts with a
slide that reminds you of the code it's about. Where a problem has several
parts, each answer appears right after its part. Write your answer down
before you read it.

### P1. Which UML relationship? (session 14)

The fields and calls, from your engine:

```java
public final class Game {
    private final Board board;                 // only Game changes it
    public GameStatus status() { ... }       // asks a static method of MoveGenerator
}

public final class Board {
    private final Piece[][] squares;           // a captured piece lives on in Move.captured
}

public final class GameController {
    private final Game game;
    private final BoardView view;
}

public final class ConsoleView implements BoardView { ... }
public final class Knight extends Piece { ... }
```

Choose from: dependency, association, aggregation, composition,
inheritance, realization.

| From → to | Answer |
|---|---|
| `Game` → `Board` | **composition**: a part only `Game` changes |
| `Game` → `MoveGenerator` | **dependency**: a static call, nothing kept |
| `Board` → `Piece` | **aggregation**: a captured piece leaves the board but lives on in `Move.captured`, and undo puts the same object back |
| `GameController` → `BoardView` | **association**: a field |
| `ConsoleView` → `BoardView` | **realization**: `implements` |
| `Knight` → `Piece` | **inheritance**: `extends` |

### P2. Draw a sequence diagram (session 14)

The M3 handout describes `Game.undoLastMove()`: if the history is empty,
return `Optional.empty()`. Otherwise remove the last move from `history`,
call `board.undo(move)`, flip `sideToMove` back, and return
`Optional.of(move)`.

With lifelines caller, `Game`, and `Board`: list the messages in order.
Which fragment does the empty-history check become, `loop`, `alt`, or
`opt`, and what goes in its square brackets?

*Answer.*

![Sequence diagram with lifelines caller, Game, and Board. The caller calls undoLastMove() on Game. An alt frame follows. In the branch history is empty, Game returns Optional.empty() to the caller. In the else branch, Game calls history.remove on itself, then undo(move) on Board, then flips sideToMove on itself, then returns Optional.of(move) to the caller.](diagrams/svg/undo.svg)

<!-- mmd:undo -->
```mermaid
sequenceDiagram
    participant C as caller
    participant G as Game
    participant B as Board
    C->>G: undoLastMove()
    activate G
    alt history is empty
        G-->>C: return Optional.empty()
    else else
        G->>G: move = history.remove(last)
        G->>B: undo(move)
        G->>G: sideToMove = sideToMove.opposite()
        G-->>C: return Optional.of(move)
    end
    deactivate G
```
<!-- /mmd:undo -->

It's `alt`, because the method takes one of two paths, like `play` in
session 14. The removal and the flip are calls from `Game` to itself; only
one message goes to `Board`.

### P3. Which design pattern is this? (session 15)

| Pattern | The problem it solves |
|---|---|
| **Command** | a request you want to store, undo, or replay |
| **State** | behaviour that depends on a mode, with a `switch` in every method |
| **Factory** | creating objects needs a decision you want in one place |
| **Facade** | callers need one simple entry to a complicated subsystem |

Choose from: Command, State, Factory, Facade, no pattern.

| In the engine | Pattern |
|---|---|
| `undoLastMove` works because every `Move` records what it captured | **Command** |
| `PieceFactory.create(type, color)` picks the subclass | **Factory** |
| The controller talks to `Game`, never to `Board` or `MoveGenerator` | **Facade** |
| A new controller has a `switch` on "playing / promoting / game over" in every method | **State** |
| `Main` prints a welcome line once | **no pattern**: a method call is simpler |

### P4. What must undo put back? (sessions 15 and 21)

```java
public record Move(Position from, Position to, Piece moved,
                   Piece captured, PieceType promotesTo) { }
```

`Board.undo(move)` puts `moved` back on `from`, and `captured` (or null)
back on `to`. A `Move` is a command: it must record what it destroys,
because after the move nothing else remembers what was there.

| Move | Undo must put back |
|---|---|
| `e2e4`, a quiet move | the pawn on e2, an empty e4, and the side to move |
| `Bxf7`, a capture | also the captured pawn, on f7 |
| `e7e8` promoting to a queen | the **pawn** on e7, not the queen |
| White castles kingside | the king **and** the rook, and the castling rights as they were |
| `e5xd6` en passant | the black pawn on **d5**, not on d6, and the en passant square |

The last two are why M8 had to change `Move`, `Board`, or `Game`: the board
alone can't tell you the castling rights or the en passant square.

### P5. Which role is this line? (session 16)

In your engine, `Game`, `Board`, and the pieces are the model;
`ConsoleView` and your M7 `SwingView` are views; `GameController` is the
controller. The model knows nothing about the view, and the view reads the
model and never changes it.

Choose: model, view, or controller; and OK or breaks the rule.

| In | Line | Answer |
|---|---|---|
| `Knight` | `pseudoLegalMoves(board, from)` | model, OK |
| `Game` | `System.out.println("Check!");` | view, **breaks**: the model knows the screen |
| `SwingView` | `game.play(move);` | controller's job, **breaks**: the view changes the model |
| `SwingView` | `for (Move m : game.legalMoves()) ...` to highlight targets | view, OK: reading is allowed |
| `GameController` | `private final ConsoleView view;` | controller, **breaks**: tied to one view; hold `BoardView` |
| `GameController` | `view.showMessage("Nothing to undo.");` | controller, OK |

### P6. Review the agent's work (session 17)

The M7 instructions file said, in part:

```markdown
## Don't
- Don't change anything in `model/`, `engine/`, or `factory/`.
- Don't call `game.play` or anything that changes the game.

## Check your work
- `./mvnw test` passes, with no test changed or deleted.
- `git diff --stat` lists only new files under `view/` and `Main.java`.

## Stop and ask
If you think a file under "Don't" has to change, stop and explain why.
```

The agent reports "Added a Swing view. It compiles, and all tests pass."
Its diff:

```
 src/main/java/edu/sfsu/csc413/chess/Main.java            |   4 +-
 src/main/java/edu/sfsu/csc413/chess/engine/Game.java     |   9 +
 src/main/java/edu/sfsu/csc413/chess/view/SwingView.java  | 182 +++++++
```

1. Which file breaks a rule? **`engine/Game.java`.**
2. What should the agent have done? **Stopped, and explained why it thought
   `Game` had to change.**
3. Does "all tests pass" mean the window works? **No: the tests don't open
   a window. Run it and look.**

## 4. Practice on your engine: sessions 18 to 21

### P7. Put the debugging steps in order (session 18)

A player reports: "I played `e2e4 d7d5 e4d5`, then pressed Undo. My pawn
went back to e4, but the black pawn on d5 is gone." `Board.undo` should put
`moved` back on `from`, and `captured` back on `to`.

- A. Set a breakpoint in `Board.undo`; look at `move.captured()`.
- B. Play `e2e4 d7d5 e4d5`, undo: it fails every time.
- C. Change `undo` to always put a black pawn on `to`, and run again.
- D. Guess: `undo` puts null on `to` instead of `move.captured()`.
- E. Read the evidence: d5 is empty after undo; the history shows a capture.
- F. Fix it, and add a test that undoes this capture.

*Answer.* **B, E, D, A, F**: reproduce, read the evidence, make one guess,
test the guess by looking, then fix it and keep a test. **C** changes code
on a hunch and only fixes this one case: a white rook captured by black
would come back as a black pawn.

### P8. Which inputs would you test? (session 19)

> `Position.parse(String)` takes a file `a`–`h` and a rank `1`–`8`, like
> `"e4"`. Anything else throws `IllegalArgumentException`.

| Question | Answer |
|---|---|
| Name the four partitions | valid; file off the board; rank off the board; wrong length |
| Rank boundaries: which of `e0` `e1` `e5` `e8` `e9`? | `e0` `e1` `e8` `e9` |
| File boundaries: which of `a4` `d4` `h4` `i4`? | `a4` `h4` `i4` |
| Wrong length: give two | `"e"` and `"e10"` |

`e5` and `d4` are valid but in the middle of their group. `e10` is the one
people miss: a `parse` that reads only two characters accepts it as e1.

### P9. Can you trust this test? (sessions 19 and 21)

An expected value should come from the rules, worked out by hand, or from
an oracle: an independent source, such as published perft counts. A value
copied from running your own code only checks that the code does what it
does today.

Choose: by hand from the rules, a published oracle, copied from the code's
output, or checks almost nothing.

| Test | Answer |
|---|---|
| `assertEquals(20, new Game().legalMoves().size())` | **by hand**: 16 pawn moves and 4 knight moves |
| `assertEquals(8_902, Perft.count(new Game(), 3))` | **published oracle** |
| Kiwipete at depth 3, expected value typed in from what your engine printed | **copied**: a bug in the engine is now in the test too |
| `assertFalse(game.legalMoves().isEmpty())` | **checks almost nothing** |

### P10. Does `Game` already remember it? (session 20)

`Game`'s fields are `board`, `sideToMove`, and `history`, every `Move`
played. A feature can use only the fields and its own parameters; if what
it needs isn't there, the change is bigger than one method.

Choose: already remembered, or needs new state.

| Feature | Answer |
|---|---|
| Highlight the last move in the view | **already remembered**: the last entry of `history` |
| Show the captured pieces beside the board | **already remembered**: each move's `captured` |
| A chess clock for each side | **needs new state**: no field holds time |
| Offer a draw; the other player accepts or declines | **needs new state**: a pending offer, and a new `PlayerAction` |

For a feature that needs new state, write a test of the new behaviour
first and watch it fail, with all the old tests still green. Then change
the code.

### P11. Explain the counts (session 21)

| Depth | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Start position | 20 | 400 | 8,902 | 197,281 |

Kiwipete at depth 1 is 48.

| Question | Answer |
|---|---|
| Why is perft(1) 20? | 16 pawn moves (one or two squares) and 4 knight moves |
| Why is perft(2) exactly 20 × 20? | No white first move can attack or block black, so black always has 20 replies |
| Your Kiwipete depth 1 says 46. Which two moves are missing? | the two **castles** |
| The start position passes depth 4. Is castling right? | **Unknown**: no castle is possible in four moves |

### P12. Read a FEN (session 21)

A FEN has six fields: the pieces (rank 8 first; upper case white; a digit
is that many empty squares), the side to move, castling rights, the en
passant square, and two counters.

```
rnbqkbnr/pp1ppppp/8/2p5/4P3/8/PPPP1PPP/RNBQKBNR w KQkq c6 0 2
```

| Question | Answer |
|---|---|
| Whose move is it? | **White** (`w`) |
| What does `2p5` say about rank 5? | two empty, a **black pawn on c5**, five empty |
| What does `c6` mean? Which move was just played? | the en passant square; black played **c7–c5** |
| White's king moves next. The castling field becomes? | **`kq`** |

## 5. Practice: code

### P13. Printing the moves played (question 22's format)

A view reads the model and never changes it. `game.history()` returns a
copy of the moves, oldest first, and each `Move` prints as its notation:
`history.get(0).toString()` is `"e2e4"`. Chess writes a game in numbered
pairs, white's move then black's:

```
1. e2e4 e7e5 2. g1f3 b8c6 3. f1b5
```

Write:

1. `static String format(List<Move> history)` in a class `MoveList`. It
   returns the moves in numbered pairs, separated by single spaces. An
   empty history gives `""`.
2. Two rows for a `@ParameterizedTest`: the moves and the expected string,
   worked out from the specification.

*Answer.*

```java
public final class MoveList {

    static String format(List<Move> history) {
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < history.size(); i++) {
            if (i % 2 == 0) {
                if (i > 0) {
                    out.append(' ');
                }
                out.append(i / 2 + 1).append(". ");
            } else {
                out.append(' ');
            }
            out.append(history.get(i));
        }
        return out.toString();
    }
}
```

White's moves are at even indexes, so each one starts a numbered pair. The
method only reads the list; it never calls `play`.

| Moves played | Expected | Case |
|---|---|---|
| none | `""` | empty |
| `e2e4` | `"1. e2e4"` | one move, half a pair |
| `e2e4 e7e5` | `"1. e2e4 e7e5"` | one full pair |
| `e2e4 e7e5 g1f3` | `"1. e2e4 e7e5 2. g1f3"` | a new pair starts |

Any two rows answer the question. All four cover zero, one, and many, and
the boundary where a new pair starts.

## 6. The M8 clinic: when the count is wrong, divide

Your perft test gives one number. When it's wrong, that number says
*something* is broken among millions of move sequences, and nothing about
where. The M8 handout's answer is to divide:

1. Print the count under each first move, not just the total.
2. Get the same list from a version you trust. For chess that's Stockfish:
   `position fen <FEN>`, then `go perft 3`.
3. The first move whose count differs is where the bug is. Play that move
   and divide again, one depth lower.
4. Repeat until you reach one position whose list of legal moves is wrong:
   a move missing, or a move that shouldn't be there.

Each step throws away every branch whose count already matches, so you go
from millions of sequences to one position in a few steps.

### Divide on tic-tac-toe

The demo is session 21's tic-tac-toe with one new method, `divide`. It
counts from each legal move separately and prints each count:

```java
/** Prints the count under each legal move, then the total. */
void divide(int depth) {
    long total = 0;
    for (int square : legalMoves()) {
        play(square);
        long count = perft(depth - 1);
        undo(square);
        System.out.printf("%d: %,d%n", square, count);
        total += count;
    }
    System.out.printf("total: %,d%n", total);
}
```

`java TicTacToe 7` divides from the empty board at depth 7.
`java TicTacToe 5 0 2` plays squares 0 and 2 first, then divides at
depth 5.

There are two versions. The correct one plays the part of Stockfish. The
other has one character wrong somewhere: it's "your engine". From the
demo folder, `./slide 1` compares their totals:

```
  depth 1: 9          9
  depth 2: 72         72
  depth 3: 504        504
  depth 4: 3,024      3,024
  depth 5: 15,120     15,120
  depth 6: 54,720     54,720
  depth 7: 148,176    148,392     <-- differs
```

Six depths pass. This is session 21's point again: a right count is
evidence, not proof. Depth 7 is the first to fail.

**Divide at depth 7** (`./slide 2`):

```
  correct            broken
  0: 16,344          0: 16,380           <-- differs
  1: 16,704          1: 16,704
  2: 16,344          2: 16,380           <-- differs
  3: 16,704          3: 16,740           <-- differs
  4: 15,984          4: 16,020           <-- differs
  5: 16,704          5: 16,704
  6: 16,344          6: 16,740           <-- differs
  7: 16,704          7: 16,380           <-- differs
  8: 16,344          8: 16,344
  total: 148,176     total: 148,392      <-- differs
```

Three branches are already right, and we ignore them. Take the first one
that differs, square 0, play it, and divide again at depth 6. Then again.
`./slide 3` does the repetition:

```
  depth 7 after []: first move that differs is 0
  depth 6 after [0]: first move that differs is 2
  depth 5 after [0 2]: first move that differs is 3
  depth 4 after [0 2 3]: first move that differs is 4
  depth 3 after [0 2 3 4]: first move that differs is 7
  depth 2 after [0 2 3 4 7]: first move that differs is 6
```

**One position left** (`./slide 4`): X has played 0, 3, and 7, and O has
played 2, 4, and 6.

```
  X . O
  X O .
  O X .

  correct            broken
  total: 0           1: 1                <-- differs
                     5: 1                <-- differs
                     8: 1                <-- differs
                     total: 3            <-- differs
```

O has three in a row on the diagonal 2, 4, 6. The game is over, and the
correct version has no moves. The broken version offers three, so it
doesn't see the win. The method that decides a game is over is `isWon`,
and it checks the table of lines:

```java
{0, 4, 8}, {2, 4, 7},              // diagonals
```

`7` should be `6`. Without divide, the clue was 216 extra sequences out of
148,392. With it, the clue is one board you can check by eye.

### Your turn

Run your perft test. If it's green on all three positions, help a
neighbour whose test is red. If it's red:

1. Add a divide to your test code, or print one from a `main`: for each
   legal move, play it, count one depth lower, and undo it.
2. Get Stockfish's numbers for the same FEN and depth. Ask me for them, or
   use any Stockfish front end that has `go perft`.
3. Find the first move that differs, play it, and divide again.
4. When you reach one position, write down its FEN and which move is
   missing or extra. That's the bug report you hand to your agent, or fix
   yourself.

Write what you found in `DECISIONS.md` if it changed a design decision,
and in `m8-submission.md` either way.

## 7. Wednesday: demo day

The order of groups is on the [week 16 page](../../weeks/week-16.html).
Each group has **five minutes, a hard stop**:

1. **Demo, three minutes.** Have it running on one laptop before your turn.
   Show the base goal, and the stretch goal if you have it. Run your check
   live: the tests, the count, the replayed game.
2. **Defense, two minutes.** I ask each of you one short question about the
   part you own, or one of its `DECISIONS.md` entries. You answer from the
   code, in your own words, with no agent.

If you can't be in class on Wednesday for a documented reason, tell me
today. M9 is due Monday December 14 at 11:59 PM, after the final.

## Related material

- [Midterm study guide](../session-13-midterm-review/study-guide.md),
  for sessions 3 to 12
- [M8 handout](../../assignments/m8-special-moves/handout.md): "When a count
  is wrong, divide"
- [M9 handout](../../assignments/m9-your-idea/handout.md): demo day and
  your defense
- Demo: [`TicTacToe.java`](demo/TicTacToe.java), the correct version with
  `divide`
