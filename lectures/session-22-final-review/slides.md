**CSC 413 · Week 16 · Monday Dec 7**

# Review for the final, and the M8 clinic

### Name the idea, and say why it fits

San Francisco State University

> No new material today. We get ready for three things: M8, now due Wednesday night, demo day on Wednesday, and the final next Monday. The final shows you small examples you haven't seen, and asks you to name the idea and say why it fits, so that's what we practise.

---

## Here's what we'll cover
- **The final exam**: when, where, and what it looks like
- **The topics**: sessions 3 to 21 on a few slides
- **Practice**: thirteen problems on your engine
- **The M8 clinic**: when your perft count is wrong, divide
- **Wednesday**: demo day

> Everything today is in the session 22 notes, answers included, so you don't need to copy the slides. What you do need is to write your own answer to each problem before I show mine.

---

## Three deadlines
| When | What |
|---|---|
| **Wednesday, in class** | M9 demo day and defenses |
| **Wednesday, 11:59 PM** | M8 is due (extended) |
| **Mon Dec 14, 8:00–10:00 AM** | The final exam |
| **Mon Dec 14, 11:59 PM** | M9 is due |

> Friday is the last day of classes, but we have no class then. After Wednesday, the next time we meet is the final.

---

**Part 1 of 5**

# The final exam

> First the logistics, so nobody is surprised next Monday.

---

**Part 1 · The final**

## Monday December 14, 8:00–10:00 AM, Thornton 210
- A **Canvas quiz**, like the midterm, on your own computer.
- **Bring** your computer, its charger, a pencil and an eraser.
- **Sit in the front rows**, so I can walk round the room.
- **Closed resource**: the quiz is the only thing open. No notes, no phone, no AI tools.

*(reveal)* DPRC letter not sent yet? Send it today.

> It's two hours, not seventy-five minutes like the midterm. Charge your laptop the night before and bring the charger anyway. If you have DPRC accommodations and I don't have your letter, I need it today to arrange the room.

---

**Part 1 · The final**

## What it looks like
| Questions | Format | Points |
|---|---|---|
| 1–20 | Short questions, mostly dropdowns; a few take two or three sentences | 3 each, 60 |
| 21 | Write a small class: material before the midterm | 20 |
| 22 | Write a small class: material after the midterm | 20 |

Budget about **60 minutes** for 1–20 and **50** for the code, leaving 10 to check.

> The dropdowns are the same kind as the midterm: choose the relationship, the pattern, the role, the test case. The Tab key leaves the answer box, so indent with spaces or not at all; indentation isn't graded.

---

**Part 1 · The final**

## What it covers
- **Everything from session 3 to session 21.**
- About **60%** after the midterm (sessions 14–21), **40%** before it.

*(reveal)* Study by answering on paper first, then checking. When a question asks why, give the consequence.

> For sessions 3 to 12, go back to the midterm study guide and its coding bank; your midterm feedback says which topics to start with. For 14 to 21, today's notes are the study guide.

---

**Part 2 of 5**

# The topics

> One slide for everything before the midterm, then one per session after it. For each, the idea a question can test.

---

**Part 2 · Sessions 3–12**

## Before the midterm
- **Modeling:** value, identity, closed set; `record`, `class`, `enum`; `equals` and `hashCode`
- **Inheritance:** abstract classes, overriding, dynamic dispatch, interface or abstract class
- **Collections and exceptions:** `List`, `Set`, `Map`, `Deque`; saying no
- **Design quality:** cohesion, coupling, SOLID
- **Refactoring** and **information hiding**

The midterm study guide covers these in full.

> This is the 40%. The midterm study guide has practice for every line here, and question 21 is drawn from the same kind of class as the midterm's coding question.

---

**Part 2 · Session 14**

## UML: six relationships
| Relationship | Line | In the code |
|---|---|---|
| dependency | dashed, open arrow | a parameter, a local variable, a static call |
| association | solid, open arrow | a field |
| aggregation | hollow diamond at the whole | a field holding parts that also live elsewhere |
| composition | filled diamond at the whole | a field holding a part only the whole uses |
| inheritance | hollow triangle at the parent | `extends` |
| realization | dashed, hollow triangle at the interface | `implements` |

> Two questions choose among the first four. If B changes, does A have to change? Then there's an arrow. How long does A hold on to B: only during a call, or in a field, and is B a part that lives elsewhere too?

---

**Part 2 · Session 14**

## UML: each relationship in one line
| Relationship | In one line | Example |
|---|---|---|
| dependency | “I use you for a moment.” | `MoveGenerator` reads the board it’s handed and keeps nothing. |
| association | “I know about you.” | The controller keeps a reference to the view. |
| aggregation | “I hold you, but you live on without me.” | The board holds pieces; a captured piece lives on in `Move.captured`. |
| composition | “I own you; no one else touches you.” | `Game` owns its board; only `Game` changes it. |
| inheritance | “I am a kind of you.” | A `Rook` is a `Piece`. |
| realization | “I keep your promise.” | `SwingView` implements `BoardView`. |

> Read each line as the first class talking to the second. When you're stuck on a diagram question, say the sentence out loud and see which one is true of the code.

---

**Part 2 · Session 14**

## UML: sequence diagrams
- One run of one method. Time runs down the page.
- A call is a solid arrow; a return is dashed.
- `loop` repeats, `alt` chooses one branch, `opt` runs or doesn't.

*(reveal)* Read the method top to bottom, and the diagram follows it.

> A class diagram is true at every moment; a sequence diagram is one call, followed through the objects it touches. The condition of an alt or opt goes in square brackets.

---

**Part 2 · Session 15**

## Design patterns: know the problem each one solves
| Pattern | The problem |
|---|---|
| **Command** | A request you want to store, undo, or replay. Make it an object that records what it needs to reverse itself. |
| **State** | Behaviour that depends on a mode, with a `switch` in every method. Make each mode a class behind one interface. |
| Factory, Facade, Decorator | Creating in one place; one simple entry; adding behaviour without changing the class |

> The final asks most about Command and State. For Command, remember Move.captured: a command records what it destroys when it's created, because afterwards nothing else knows.

---

**Part 2 · Session 16**

## MVC: three roles and one rule
- **Model:** a rule, or the state the rules work on.
- **View:** what the user sees, or how they type or click.
- **Controller:** takes a request, runs the rule, tells the view.

*(reveal)* The model knows nothing about the view. The view reads the model and never changes it.

> And the controller holds the view as an interface. Three tests show the split is right: the model runs with no screen, a new view changes nothing else, and a rule changes in one place.

---

**Part 2 · Session 17**

## Working with a coding agent
- Write the rules in a file the agent reads: do, don't, check your work, stop and ask.
- Review the diff: which files changed, and does any break a rule?
- Run the program. Passing tests don't test a window.

> "Stop and ask" is the line that matters most: an agent that can't do the job within the rules should say so instead of editing the model. You own what you keep.

---

**Part 2 · Session 18**

## Debugging: five steps, in order
- **Reproduce it**, every time.
- **Read the evidence**: the message, the trace, the wrong value.
- **Make one guess** you could prove wrong.
- **Test the guess** by looking. Change nothing yet.
- **Fix it, and keep a test.**

*(reveal)* In a trace, open the first frame in your own code. With `Caused by`, read the last one first.

> Most lost time comes from skipping step 4: changing code on a hunch, running again, changing something else. And a trace says where the program failed; the mistake may be a few lines earlier.

---

**Part 2 · Session 19**

## Unit testing: choosing the cases
- **Partitions:** groups the specification treats the same way. One test each.
- **Boundaries:** test both sides of every one.
- Expected values come from the **specification**, not from running the code.
- **Coverage** shows what no test ran, not that the rest is right.

> One behaviour per test, so a failure tells you exactly what broke. And a test oracle is any independent source of the right answer: a specification, a simpler version you trust, or published results.

---

**Part 2 · Session 20**

## Maintenance: find the assumption before you change code
| Ask |
|---|
| What must the new feature know? |
| What does the object remember? (its fields) |
| What is each method given? (its parameters) |

*(reveal)* If the answer isn't in the fields or the parameters, the change is bigger than one method.

> Then change it safely: keep the old tests, write the new test and watch it fail, say what the gap is, run every test, read the diff. Playlist remembered where it was, not where it had been; so does a board.

---

**Part 2 · Session 21**

## Perft and FEN
- **Backtracking:** choose, explore, unchoose.
- **Perft** counts every sequence of *d* moves. It tests generate, play, and undo.
- A wrong count proves a bug; a right count is evidence, not proof.
- **FEN:** pieces, side to move, castling rights, en passant square, two counters.

> The FEN fields after the board are history the board alone doesn't hold. That's why your M8 engine had to start remembering things.

---

**Part 3 of 5**

# Practice on your engine

## Write your answer before it appears

> Thirteen problems, all on the engine you built. Each one starts with a slide that reminds you of the code it's about. Where a problem has several parts, each answer appears right after its part. Write yours down first; I'll ask someone before I show it.

---

**P1 · Session 14 · Context**

## Fields and calls in your engine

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

> These are the fields and calls from your own engine, M1 to M6. Read the comments: they decide two of the answers. Session 14 drew most of these arrows; this is a check of whether you remember why.

---

**P1 · Session 14**

## Which UML relationship?

Choose from: dependency · association · aggregation · composition · inheritance · realization
| From → to | Answer |
|---|---|
| `Game` → `Board` | *(reveal)* **composition**: a part only `Game` changes |
| *(reveal)* `Game` → `MoveGenerator` | *(reveal)* **dependency**: a static call, nothing kept |
| *(reveal)* `Board` → `Piece` | *(reveal)* **aggregation**: pieces outlive their square |
| *(reveal)* `GameController` → `BoardView` | *(reveal)* **association**: a field |
| *(reveal)* `ConsoleView` → `BoardView` | *(reveal)* **realization**: `implements` |
| *(reveal)* `Knight` → `Piece` | *(reveal)* **inheritance**: `extends` |

> One pair at a time: say your answer, then I show mine. The hard one is Board to Piece. A captured piece leaves the board but still exists in Move.captured, and undo puts that same object back, so it's aggregation, not composition.

---

**P2 · Session 14 · Context**

## What `undoLastMove()` does (M3 handout)
- Empty history: return `Optional.empty()`.
- Otherwise remove the last move from `history`,
- call `board.undo(move)`,
- flip `sideToMove` back, and return `Optional.of(move)`.

> This is the M3 handout's description, word for word, of a method you wrote in September. Next slide: turn it into a sequence diagram, the way session 14 drew play.

---

**P2 · Session 14**

## Draw the sequence diagram for `undoLastMove()`
- Lifelines: caller, `Game`, `Board`. List the messages in order.
- Which fragment does the empty-history check become: `loop`, `alt`, or `opt`?
- What goes in its square brackets?

> Sketch it on paper: three boxes across the top, dashed lines down, arrows in order. A minute, then the drawing.

---

**P2 · Answer**

## `undoLastMove()` as a sequence diagram

![undo](diagrams/svg/undo.svg)

> It's alt, because the method takes one of two paths, like play in session 14. The removal and the flip are calls from Game to itself. Only one message goes to Board: undo.

---

**P3 · Session 15 · Context**

## Design patterns: the problem each one solves
| Pattern | The problem |
|---|---|
| **Command** | a request you want to store, undo, or replay |
| **State** | behaviour that depends on a mode, with a `switch` in every method |
| **Factory** | creating objects needs a decision you want in one place |
| **Facade** | callers need one simple entry to a complicated subsystem |

> This is a design pattern question. The final will describe a situation and ask which pattern it is, or whether no pattern is needed at all. Your engine already uses three of these four.

---

**P3 · Session 15**

## Which design pattern is this?

Choose from: Command · State · Factory · Facade · no pattern
| In the engine | Pattern |
|---|---|
| `undoLastMove` works because every `Move` records what it captured | *(reveal)* **Command** |
| *(reveal)* `PieceFactory.create(type, color)` picks the subclass | *(reveal)* **Factory** |
| *(reveal)* The controller talks to `Game`, never to `Board` or `MoveGenerator` | *(reveal)* **Facade** |
| *(reveal)* A new controller has a `switch` on "playing / promoting / game over" in every method | *(reveal)* **State** |
| *(reveal)* `Main` prints a welcome line once | *(reveal)* **no pattern**: a method call |

> One row at a time. The last one matters: a pattern has a cost, and if nothing needs storing, undoing, or swapping, a plain method call is the right design.

---

**P4 · Sessions 15 and 21 · Context**

## A `Move` is a command: it must record what it destroys

```java
public record Move(Position from, Position to, Piece moved,
                   Piece captured, PieceType promotesTo) { }
```
- `Board.undo(move)` puts `moved` back on `from`, and `captured` (or null) back on `to`.
- After the move, nothing else remembers what was there.

> Your M3 Move. After Bxf7, the pawn that stood on f7 exists only in captured. Next slide: for five kinds of move, what does undo have to put back? This is session 21's table; M8 made it real.

---

**P4 · Sessions 15 and 21**

## What must undo put back?
| Move | Undo must put back |
|---|---|
| `e2e4`, a quiet move | *(reveal)* the pawn on e2, an empty e4, and the side to move |
| *(reveal)* `Bxf7`, a capture | *(reveal)* also the captured pawn, on f7 |
| *(reveal)* `e7e8` promoting to a queen | *(reveal)* the **pawn** on e7, not the queen |
| *(reveal)* White castles kingside | *(reveal)* the king **and** the rook, and the castling rights as they were |
| *(reveal)* `e5xd6` en passant | *(reveal)* the black pawn on **d5**, not on d6, and the en passant square |

> Every row is the same rule: a command records what it destroys at the moment it's made. The last two are why M8 had to change Move, Board, or Game: the board alone can't tell you the castling rights or the en passant square.

---

**P5 · Session 16 · Context**

## MVC in your engine
- **Model:** `Game`, `Board`, the pieces. The rules and their state.
- **View:** `ConsoleView`, your M7 `SwingView`. What the player sees and clicks.
- **Controller:** `GameController`. Takes an action, runs the rule, tells the view.

The model knows nothing about the view. The view reads the model and never changes it.

> Next slide: six lines of code, each from one of these classes. For each, which role is the line doing, and is it in the right class? A line that does a view's job inside the model breaks the rule.

---

**P5 · Session 16**

## Which role is this line, and is it in the right class?

Choose: model · view · controller, and OK · breaks the rule
| In | Line | Answer |
|---|---|---|
| `Knight` | `pseudoLegalMoves(board, from)` | *(reveal)* model, OK |
| *(reveal)* `Game` | `System.out.println("Check!");` | *(reveal)* view, **breaks**: the model knows the screen |
| *(reveal)* `SwingView` | `game.play(move);` | *(reveal)* controller's job, **breaks**: the view changes the model |
| *(reveal)* `SwingView` | `for (Move m : game.legalMoves()) ...` to highlight targets | *(reveal)* view, OK: reading is allowed |
| *(reveal)* `GameController` | `private final ConsoleView view;` | *(reveal)* controller, **breaks**: tied to one view |
| *(reveal)* `GameController` | `view.showMessage("Nothing to undo.");` | *(reveal)* controller, OK |

> One line at a time. For the ConsoleView field: the controller should hold the BoardView interface, so the Swing view can plug in without changing it. That's dependency inversion from session 10.

---

**P6 · Session 17 · Context**

## M7: the agent's instructions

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

> An excerpt of the AGENTS.md from session 17, the one you gave your agent for M7. Next slide: an agent's report and its diff. Check it against these rules.

---

**P6 · Session 17**

## Review the agent's work

Report: "Added a Swing view. It compiles, and all tests pass."

```
 src/main/java/edu/sfsu/csc413/chess/Main.java            |   4 +-
 src/main/java/edu/sfsu/csc413/chess/engine/Game.java     |   9 +
 src/main/java/edu/sfsu/csc413/chess/view/SwingView.java  | 182 +++++++
```
- Which file breaks a rule? `engine/Game.java`.
- *(reveal)* What should the agent have done? Stopped, and explained why it thought `Game` had to change.
- *(reveal)* Does "all tests pass" mean the window works? No: the tests don't open a window. Run it and look.

> The diff's file list is the fastest review there is: you can check it before reading any code. In session 17 the generated window compiled and passed, and its white pieces were hard to see. Only running it showed that.

---

**P7 · Session 18 · Context**

## A bug report on your engine

> "I played `e2e4 d7d5 e4d5`, then pressed Undo. My pawn went back to e4, but the black pawn on d5 is gone."

`Board.undo` should put `moved` back on `from`, and `captured` back on `to`.

> A player sent this. White's pawn captured on d5, then undo lost the black pawn. Next slide: six things you might do about it. Put them in order, and find the one that doesn't belong.

---

**P7 · Session 18**

## Put the debugging steps in order
- A. Set a breakpoint in `Board.undo`; look at `move.captured()`.
- B. Play `e2e4 d7d5 e4d5`, undo: it fails every time.
- C. Change `undo` to always put a black pawn on `to`, and run again.
- D. Guess: `undo` puts null on `to` instead of `move.captured()`.
- E. Read the evidence: d5 is empty after undo; the history shows a capture.
- F. Fix it, and add a test that undoes this capture.

*(reveal)* **B, E, D, A, F.** C changes code on a hunch, and only fixes this one case.

> The five steps: reproduce, read the evidence, one guess, test the guess by looking, fix and keep a test. C skips testing the guess, and it would make every capture undo to a black pawn: a white rook captured by black would come back as a pawn.

---

**P8 · Session 19 · Context**

## Choosing test cases for `Position.parse`

> `Position.parse(String)` takes a file `a`–`h` and a rank `1`–`8`, like `"e4"`. Anything else throws `IllegalArgumentException`.
- **Partitions:** groups of inputs the specification treats the same way.
- **Boundaries:** where one group meets the next. Test both sides.

> Your M0b method. You can't test every string, so you choose: one input from each partition, and the inputs on both sides of every boundary. Next slide asks you to choose them.

---

**P8 · Session 19**

## Which inputs would you test?
| Question | Answer |
|---|---|
| Name the four partitions | *(reveal)* valid · file off the board · rank off the board · wrong length |
| *(reveal)* Rank boundaries: which of `e0` `e1` `e5` `e8` `e9`? | *(reveal)* `e0` `e1` `e8` `e9` |
| *(reveal)* File boundaries: which of `a4` `d4` `h4` `i4`? | *(reveal)* `a4` `h4` `i4` |
| *(reveal)* Wrong length: give two | *(reveal)* `"e"` and `"e10"` |

> e5 and d4 are valid, but they're in the middle of their group, so they test nothing a boundary doesn't. e10 is the one people miss: a parse that only reads two characters accepts it as e1.

---

**P9 · Sessions 19 and 21 · Context**

## Where does an expected value come from?
- **The rules, worked out by hand.**
- **An oracle:** an independent source, such as published perft counts.
- **Not** from running your own code: that only checks it does what it does today.

> A test is only as good as its expected value. Next slide: four tests from engines like yours. For each, where did the number come from, and can you trust it?

---

**P9 · Sessions 19 and 21**

## Can you trust this test?

Choose: by hand from the rules · a published oracle · copied from the code's output · checks almost nothing
| Test | Answer |
|---|---|
| `assertEquals(20, new Game().legalMoves().size())` | *(reveal)* **by hand**: 16 pawn moves and 4 knight moves |
| *(reveal)* `assertEquals(8_902, Perft.count(new Game(), 3))` | *(reveal)* **published oracle** |
| *(reveal)* Kiwipete at depth 3, expected value typed in from what your engine printed | *(reveal)* **copied**: a bug would be in the test too |
| *(reveal)* `assertFalse(game.legalMoves().isEmpty())` | *(reveal)* **checks almost nothing** |

> The third one is the trap. If your engine has no castling, it prints a smaller number, and copying it locks the bug into the test. The published number is 97,862. Always type the expected value from the source, never from your own output.

---

**P10 · Session 20 · Context**

## What `Game` remembers
- **Fields:** `board`, `sideToMove`, `history` (every `Move` played).
- A feature can use only the fields and its own parameters.

If what it needs isn't there, the change is bigger than one method.

> Session 20's three questions: what must the feature know, what do the fields remember, what is the method given. Next slide: four M9-style features. Which can be built from what Game already remembers, and which need something new?

---

**P10 · Session 20**

## Does `Game` already remember what this feature needs?

Choose: already remembered · needs new state
| Feature | Answer |
|---|---|
| Highlight the last move in the view | *(reveal)* **already remembered**: the last entry of `history` |
| *(reveal)* Show the captured pieces beside the board | *(reveal)* **already remembered**: each move's `captured` |
| *(reveal)* A chess clock for each side | *(reveal)* **needs new state**: no field holds time |
| *(reveal)* Offer a draw; the other player accepts or declines | *(reveal)* **needs new state**: a pending offer, and a new `PlayerAction` |

> For the ones that need new state, the first step is a test of the new behaviour that fails, with all the old tests still green. Then the change. That's the order from session 20, and it's the order M8 followed.

---

**P11 · Session 21 · Context**

## Perft from the start position
| Depth | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Positions | 20 | 400 | 8,902 | 197,281 |

perft(*d*) counts every sequence of exactly *d* moves. Kiwipete at depth 1 is 48.

> These are the published counts in your M8 test. Next slide: four questions about what they mean, each answered from the rules, without running anything.

---

**P11 · Session 21**

## Explain the counts
| Question | Answer |
|---|---|
| Why is perft(1) 20? | *(reveal)* 16 pawn moves (one or two squares) and 4 knight moves |
| *(reveal)* Why is perft(2) exactly 20 × 20? | *(reveal)* No white first move can attack or block black, so black always has 20 |
| *(reveal)* Your Kiwipete depth 1 says 46. Which two moves are missing? | *(reveal)* the two **castles** |
| *(reveal)* The start position passes depth 4. Is castling right? | *(reveal)* **Unknown**: no castle is possible in four moves |

> The last one is why M8 uses three positions. A count from the start position can't test a rule it never reaches. And a right count is evidence, not proof.

---

**P12 · Session 21 · Context**

## FEN: six fields

```
rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
```

Pieces (rank 8 first; upper case white; a digit is empty squares) · side to move · castling rights · en passant square · two counters.

> The start position. Your M8 Fen.load reads all six fields. Next slide: a position two moves later.

---

**P12 · Session 21**

## Read this FEN

```
rnbqkbnr/pp1ppppp/8/2p5/4P3/8/PPPP1PPP/RNBQKBNR w KQkq c6 0 2
```
| Question | Answer |
|---|---|
| Whose move is it? | *(reveal)* **White** (`w`) |
| *(reveal)* What does `2p5` say about rank 5? | *(reveal)* two empty, a **black pawn on c5**, five empty |
| *(reveal)* What does `c6` mean? Which move was just played? | *(reveal)* the en passant square; black played **c7–c5** |
| *(reveal)* White's king moves next. The castling field becomes? | *(reveal)* **`kq`** |

> This is 1. e4 c5. The castling field is a right, not a promise: K means the king and the h1 rook haven't moved, not that castling is legal right now.

---

**P13 · Code, question 22's format · Context**

## A view reads the model: printing the moves played

```java
List<Move> history = game.history();   // a copy, oldest first
history.get(0).toString();             // "e2e4"
```

Chess writes a game in numbered pairs, white's move then black's:

```
1. e2e4 e7e5 2. g1f3 b8c6 3. f1b5
```

> A view's job: read the model, never change it. history() returns a copy, and each Move prints as its notation. The last pair can be half a pair, when white has just moved.

---

**P13 · Code, question 22's format**

## Write `MoveList.format`, and two test rows
- `static String format(List history)` returns the moves in numbered pairs, separated by single spaces. An empty history gives `""`.
- Two rows for a `@ParameterizedTest`: inputs and expected values, worked out from the specification.

Five minutes, on paper.

> On the final you'd type this into a box. Think about the cases first: empty, one move, a full pair, and a half pair at the end.

---

**P13 · Answer**

## `MoveList.format`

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
- White's moves are at even indexes: they start a numbered pair.
- It only reads the list. It never calls `play`.

> Check your own answer for the two places people slip: the space between pairs, and the number, which is i over 2 plus 1, not i. Other correct versions exist; what matters is the output.

---

**P13 · Answer**

## Test rows, from the specification
| Moves played | Expected | Case |
|---|---|---|
| none | `""` | empty |
| `e2e4` | `"1. e2e4"` | one move, half a pair |
| `e2e4 e7e5` | `"1. e2e4 e7e5"` | one full pair |
| `e2e4 e7e5 g1f3` | `"1. e2e4 e7e5 2. g1f3"` | a new pair starts |

> Any two of these rows answer the question; all four cover zero, one, and many, and the boundary where a new pair starts. The expected strings come from the specification, typed by hand.

---

**Part 4 of 5**

# The M8 clinic

## When the count is wrong, divide

> M8 is due Wednesday night. If your perft test is red, this is how to find out why. If it's green, you'll help someone whose isn't.

---

**Part 4 · The clinic**

## A wrong total says something is broken, not where
- Print the count **under each first move**.
- Get the same list from a version you trust: Stockfish's `go perft`.
- Play the first move whose count differs, and divide again.
- Stop at one position whose move list is wrong.

> This is in the M8 handout. Each step throws away every branch whose count already matches, so you go from millions of sequences to one position in a few steps. We'll do it on tic-tac-toe, where the trees are small enough to see.

---

**Part 4 · The clinic**

## Session 21's tic-tac-toe, with `divide`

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

> The same choose, explore, unchoose as perft, but it prints each branch instead of only adding them up. We have two versions: a correct one that plays the part of Stockfish, and one with a single character wrong somewhere, which plays your engine.

---

**Part 4 · The clinic · `./slide 1`**

## The totals: correct against broken

```
  depth 1: 9          9
  depth 2: 72         72
  depth 3: 504        504
  depth 4: 3,024      3,024
  depth 5: 15,120     15,120
  depth 6: 54,720     54,720
  depth 7: 148,176    148,392     <-- differs
```

*(reveal)* Six depths pass. A right count is evidence, not proof.

> [Demo: in session 22's demo folder, ./slide 1.] Ask first: if depths 1 to 6 all match, is the broken version right? Session 21 said no, and here it is. Depth 7 finds it, but 216 extra sequences out of 148 thousand tells you nothing about where.

---

**Part 4 · The clinic · `./slide 2`**

## Divide at depth 7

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

> [./slide 2.] Three branches already match, so we ignore them. Which one do we follow? Any that differs; take the first, square 0, play it, and divide at depth 6.

---

**Part 4 · The clinic · `./slide 3`**

## Divide again, one level down each time

```
  depth 7 after []: first move that differs is 0
  depth 6 after [0]: first move that differs is 2
  depth 5 after [0 2]: first move that differs is 3
  depth 4 after [0 2 3]: first move that differs is 4
  depth 3 after [0 2 3 4]: first move that differs is 7
  depth 2 after [0 2 3 4 7]: first move that differs is 6
```

*(reveal)* Six divides, and one position is left.

> [./slide 3.] The script just repeats what we did by hand: play the first move that differs, divide one level lower. On your engine, you'd load the position after that move as a FEN and ask Stockfish again.

---

**Part 4 · The clinic · `./slide 4`**

## The last position: what's wrong?

```
  X . O
  X O .
  O X .
```

```
  correct      broken
  total: 0     1: 1
               5: 1
               8: 1
               total: 3
```

*(reveal)* O has won on 2, 4, 6. The broken version keeps playing.

*(reveal)* Which method decides that the game is over?

> [./slide 4.] Ask: who has won? Give it a moment; it's the diagonal from top right to bottom left. The correct version has no moves left. The broken one offers three, so it doesn't see the win.

---

**Part 4 · The clinic**

## The bug: one character in `isWon`'s table

```java
private static final int[][] LINES = {
    {0, 1, 2}, {3, 4, 5}, {6, 7, 8},   // rows
    {0, 3, 6}, {1, 4, 7}, {2, 5, 8},   // columns
    {0, 4, 8}, {2, 4, 7},              // diagonals
};
```

*(reveal)* `7` should be `6`. Divide turned 216 extra sequences into one board you can check by eye.

> Nobody finds this by reading the code; it looks right at a glance. The count found that something was wrong, and divide found where. On your engine, the last position is the bug report: a FEN, and the move that's missing or extra.

---

**Part 4 · Your turn, 12 minutes**

## Run your perft test
- **Green on all three?** Help a neighbour whose test is red.
- **Red?** Divide: for each legal move, play, count one depth lower, undo.
- Compare with Stockfish's numbers for the same FEN and depth. Ask me for them.
- Stop at one position: write down its FEN and the missing or extra move.

> I'll walk the room. Write what you find in m8-submission.md either way, and in DECISIONS.md if it changed a design decision. That position and its FEN are what you hand your agent, or fix yourself.

---

**Part 5 of 5**

# Wednesday: demo day

> Last part: how Wednesday runs, so every group is ready.

---

**Part 5 · Demo day**

## Five minutes per group, a hard stop
- **Demo, three minutes.** Running on one laptop before your turn. Show the base goal, and run your check live.
- **Defense, two minutes.** One question each, about the part you own or its `DECISIONS.md` entry. From the code, no agent.

The order is on the week 16 page.

> Have the program open and the tests ready to run before the group ahead of you finishes. If you can't be here Wednesday for a documented reason, tell me today.

---

## Before you go
- **Wednesday:** demo day. Check the order on the week 16 page.
- **Wednesday, 11:59 PM:** M8, tagged, with `m8-submission.md`.
- **Mon Dec 14, 8:00 AM:** the final, Thornton 210. Bring your computer and charger.

> Questions about the final or M8, ask now or after class. The session 22 notes have every practice problem with its answer.

---

# Next: Wednesday Dec 9

## Demo day and defenses

> M8 is due Wednesday at 11:59 PM.
