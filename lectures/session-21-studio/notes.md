# Session 21 — Evolving and testing complex software

On Monday we changed `Playlist` safely, and saw that castling and en passant
ask the same of your engine. Today's question is the one behind both:

> **How do we change a complex program without breaking what already
> works?**

We answer it for your engine, and borrow one idea from algorithms,
**backtracking**, to use as a testing tool.

1. **Working with existing code.** Why it's most of a software engineer's
   job, and five habits for doing it.
2. **The challenge of testing a chess engine.** Why your 83 tests aren't
   enough once castling and en passant arrive.
3. **A gentle introduction to backtracking.** Choose, explore, unchoose.
4. **Perft.** Backtracking as a testing tool, on tic-tac-toe and then chess.
5. **FEN.** Testing specific chess positions.
6. **Your M8 work.** What you do in class.
7. **M9 and announcements.**

By the end of class you should have a perft test committed in your
repository, passing on the start position and failing on Kiwipete, and an M9 group
of two to four.

## 1. Working with existing code

### Most of the job is changing code that already works

This course had you build an engine from nothing. At work that is the rare
case. Robert Glass, in *Facts and Fallacies of Software Engineering* (2003),
collects the measurements:

- maintenance is **40 to 80 percent** of what software costs over its life,
  about 60 percent on average;
- about **60 percent of maintenance is enhancement**: adding features, not
  fixing bugs.

So your first job will most likely start in a codebase someone else wrote,
and your first tasks will be changes to it, like Monday's shuffle. Reading
and changing existing code safely is the skill you will use most.

### Including your own code

> Any code of your own that you haven't looked at for six or more months
> might as well have been written by someone else.
> — Eagleson's law

In practice it takes much less than six months. Open your M1 code, from
September, and see how much of it you could explain without reading it
again. Write code, tests, and decision records for a reader who has forgotten
everything, including you.

### Five habits for code you didn't write, or don't remember

1. **Run it.** Build it, run it, and run the tests before you read a line.
   You learn whether you're starting from something that works.
2. **Read the tests.** They say what the code promises, and they're the
   closest thing to a specification most projects have.
3. **Check the coverage.** Which lines do the tests never run?
4. **Ask, then check.** Let an AI explain the code, and confirm every claim
   in the code itself.
5. **Write it down.** A diagram, a comment, a decision record: whatever
   you had to work out, so the next reader doesn't have to.

Then, before you change anything, find what it assumes. That was Monday.

### Habit 3: check the coverage

**Coverage** is a record of which lines of your code ran while the tests
ran. A line that no test runs is a line that no test checks.

In IntelliJ, right-click a test class and choose **More Run/Debug → Run
with Coverage** (session 19 §6). Each line is marked green if a test ran it
and red if none did.

Run Monday's obvious fix with the twelve old tests and coverage on:

```java
void shuffle(Random random) {
    this.random = random;
}

Song next() {
    if (random != null) {
        current = random.nextInt(songs.size());
    } else {
        current++;
        ...
```

`shuffle` and the first branch of the `if` are red: no test ever runs them.
The tests were green, but they said nothing about shuffle. **Tests only check
the code they run.**

Coverage works in one direction only. Red means untested. Green means a test
ran the line, not that the test checked the result, which was session 19's
point about weak tests.

### Habit 4: use the agent as a reader before you use it as a writer

An agent reads a whole codebase in seconds, so it's a good way to get a map
of code you don't know. It can also fill in what's missing: documentation
nobody wrote, or a sequence diagram like the ones from session 14. Start the
request with "Don't change anything":

```
Don't change anything. In this project:
- Explain what Game.play does, step by step, with file and line.
- Draw how GameController reaches MoveGenerator as a sequence diagram.
- Which public methods have no test?
- What does this code assume about a move? Show me where.
```

An agent can be confidently wrong about code it skimmed. Ask for the file
and line, then open the file. An answer you haven't checked is a guess.

## 2. The challenge of testing a chess engine

### M8 adds two moves that depend on history

Every move your engine generates today is legal or not because of where the
pieces stand. M8 adds two that also depend on what happened earlier:

- **Castling** is legal only if this king and this rook have never moved.
- **En passant** is legal only right after an enemy pawn moves two squares.

The board doesn't show history. That's Monday's `Playlist` problem again: it
remembered where it was, not where it had been. So M8 changes classes at the
centre of your engine, such as `Move`, `Board`, and `Game`. How will you know
you haven't broken a move that worked yesterday?

### Why your 83 tests aren't enough

- Each test checks one position someone thought of.
- Chess has more positions than anyone could write tests for.
- A bug can hide in a position nobody wrote down: a pinned pawn capturing en
  passant, or a castle through a square a knight attacks.

What we want is a way to check millions of positions without writing a test
for each one. That's **perft**. It's built on an idea from algorithms called
**backtracking**, so that comes first, on a much smaller problem.

## 3. A gentle introduction to backtracking

This is just enough backtracking to understand perft. CSC 510 covers it
properly: its analysis, pruning, and the classic problems.

### Every ordering of A, B and C

Suppose we want every ordering of the letters A, B and C. Each ordering is a
sequence of decisions: which letter first, which second, which third. The
decisions form a tree:

![The orderings of A, B and C as a tree](diagrams/svg/orderings-tree.svg)

Choose A, then B, then C, and we have **ABC**. Go back one step and choose
differently: C, then B, giving **ACB**. When every ordering that starts with A
is done, go back to the start and choose B. Going back to try another choice
is **backtracking**.

### The pattern: choose, explore, unchoose

```java
private static final List<Character> LETTERS = List.of('A', 'B', 'C');

static void orderings(List<Character> chosen) {
    if (chosen.size() == LETTERS.size()) {
        System.out.println(chosen);
        return;
    }
    for (char letter : LETTERS) {
        if (chosen.contains(letter)) {
            continue;
        }
        chosen.add(letter);                 // choose
        orderings(chosen);                  // explore
        chosen.remove(chosen.size() - 1);   // unchoose
    }
}
```

It prints the six orderings in the order of the tree: ABC, ACB, BAC, BCA,
CAB, CBA.

Three lines carry the pattern: **choose** a letter, **explore** every
ordering that continues from there, **unchoose** it. Exploring is the same
problem with one fewer choice, so the method calls itself. That recursion is
what lets the same few lines handle any number of decisions: three letters or
thirty.

The complete program, with `main`, is
[Orderings.java](demo/Orderings.java).

### Tracing the first two orderings

Here is every step of the first branch, the orderings that start with A.
Indentation shows how deep the recursion is.

```text
choose A          [A]
  choose B        [A, B]
    choose C      [A, B, C]   prints ABC
    unchoose C    [A, B]
  unchoose B      [A]
  choose C        [A, C]
    choose B      [A, C, B]   prints ACB
    unchoose B    [A, C]
  unchoose C      [A]
unchoose A        []
```

Each unchoose puts the list back exactly as it was before that choice. That's
why, once ABC is printed, two unchooses bring the list back to `[A]`, and C
can be chosen second.
When the list is empty again, the loop moves on and chooses B first, then C,
the same way.

### What if we forget to unchoose?

Comment out the unchoose line and the program prints only `[A, B, C]`. The
list never shrinks, so after ABC it still holds all three letters, and every
other choice is skipped.

That's the one rule backtracking depends on: **state you change while
exploring must be put back before you try the next choice.**

## 4. Perft: backtracking as a testing tool

Perft uses the same pattern on a game. Instead of letters we choose squares,
and instead of printing each sequence we count it. **perft(*d*)** counts every
sequence of exactly *d* moves from a position; a move by either player counts
as one. In tic-tac-toe there are 9 first moves and 8 replies to each, so
perft(2) is 72.

```java
/** How many sequences of exactly depth moves can be played from here. */
long perft(int depth) {
    if (depth == 0) {
        return 1;
    }
    long total = 0;
    for (int square : legalMoves()) {
        play(square);                // choose
        total += perft(depth - 1);   // explore
        undo(square);                // unchoose
    }
    return total;
}
```

**Why return 1 when `depth` is 0?** The call has reached the end of one
sequence of the length we're counting, and that sequence adds one to the
total.

The demo prints:

```
depth 1: 9
depth 2: 72
depth 3: 504
depth 4: 3,024
depth 5: 15,120
depth 6: 54,720
```

From depth 6 on, the counts are lower than 9 × 8 × 7 × … would give, because
a game that has been won has no more moves. The program doesn't need a
formula for that: it follows the rules.

### The same bug: undo forgets to clear the square

`undo` is perft's unchoose step. Remove one line from it, so it no longer
clears the square:

```java
void undo(int square) {
    // squares[square] = ' ';   removed
    toMove = toMove == 'X' ? 'O' : 'X';
}
```

Now the demo prints:

```
depth 1: 9
depth 2: 8
depth 3: 7
depth 4: 6
depth 5: 5
depth 6: 4
```

Each depth starts from a new game. The first branch is counted correctly, but
nothing is taken back, so every later move is played on a board full of
marks. The exact wrong numbers depend on the code (reusing one game for every
depth gives different ones). What matters is that they're wrong, and the test
below catches it.

### How did we know 9, 8, 7 was wrong?

Only because we had just seen the right counts: 9, 72, 504. Nobody will
remember those next month, or notice when a change breaks them. So we write
them into a test, and the computer checks them every time:

```java
@ParameterizedTest
@CsvSource({
    "1, 9",
    "2, 72",
    "3, 504",
    "4, 3024",
    "5, 15120",
    "6, 54720",
})
void perftMatchesTheKnownCounts(int depth, long expected) {
    assertEquals(expected, new TicTacToe().perft(depth));
}
```

This is `@ParameterizedTest` with `@CsvSource` from session 19 §4: one test
method, one row per case. The expected counts come from an independent
source, here a separate program written in another language. A trusted
source of the right answers is a **test oracle**. Six rows check over 70,000
move sequences.

For tic-tac-toe we had to build the oracle ourselves. For chess we don't: the
counts are published.

### Chess: the same algorithm, a much bigger tree

| Depth | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Tic-tac-toe | 9 | 72 | 504 | 3,024 | 15,120 | 54,720 |
| Chess, from the start | 20 | 400 | 8,902 | 197,281 | 4,865,609 | 119,060,324 |

The chess counts are published by the chess programming community and
matched by every serious engine. If your engine gets a different number,
something is wrong. Depth 4 runs all of your rules, check and pins included,
on almost two hundred thousand positions.

### Perft tests three operations: generate, play, undo

Your engine already has all three: `legalMoves`, `play`, and `undoLastMove`.
If any is wrong, the counts can come out wrong. For undo, that means putting
back everything the move changed:

| After | Undo must put back |
|---|---|
| Any move | The piece, anything it captured, and the side to move |
| A castle | The king *and* the rook |
| An en passant capture | The captured pawn, on its own square, not the square the capturing pawn landed on |
| Every move | The castling rights and the en passant square, as they were before |

Castling and en passant are hard on all three operations: two pieces move,
and extra state has to come back. The M8 grader also checks the unchoose step
directly: `Perft.count` must leave the game exactly as it found it.

### Matching counts don't prove the code is right

Now make `undo` forget to switch the turn back, but still clear the square:

| Depth | 1–6 | 7 | 8 | 9 |
|---|---|---|---|---|
| Correct | 9 … 54,720 | 148,176 | 200,448 | 127,872 |
| Turn not restored | the same | 138,951 | 187,822 | 105,146 |

This bug passes all six rows of the test. It shows only at depth 7. Two bugs
can also cancel each other and give a correct count. So:

- a **wrong count proves a bug**;
- a **right count is strong evidence, not proof**.

Test deep enough, from more than one position, and check directly that undo
restores everything. M8 asks for all three.

## 5. FEN: testing specific chess positions

### Can perft from the start position test castling?

Not at depth 4. Neither side can castle, or capture en passant, within four
moves: castling needs the knight and the bishop out of the way first, and en
passant needs a pawn three squares up the board. Going deeper is slow: depth 6
is 119 million sequences.

Instead, we start perft from a position where castling and en passant are
already possible. For that we need a standard way to write any position down.

### Forsyth–Edwards Notation

FEN writes a chess position on one line of text. This is the start position:

```
rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
```

![The start position](diagrams/svg/fen-start.svg)

The first field is the board:

- rank 8 first, down to rank 1, separated by `/`;
- each rank from file a to file h;
- upper case is white, lower case black: `K` king, `Q` queen, `R` rook,
  `B` bishop, `N` knight (`K` is taken), `P` pawn;
- a digit is that many empty squares.

So `rnbqkbnr` is black's back rank from a8 to h8, and each `8` is an empty
rank. The whole string has six fields, separated by spaces:

| Field | Start | Meaning |
|---|---|---|
| Pieces | `rnbqkbnr/…` | The board |
| Side to move | `w` | `w` or `b` |
| Castling rights | `KQkq` | Castles not yet ruled out by a king or rook move: `K` white kingside, `Q` white queenside, `k` and `q` for black; `-` for none |
| En passant | `-` | The square a pawn just skipped, or `-`. After 1. e4 it would be `e3`. |
| Halfmove clock | `0` | For the fifty-move rule. M8 can ignore it. |
| Move number | `1` | M8 can ignore it. |

A castling right is not the same as castling being legal right now. `K`
means the white king and the h1 rook haven't moved. Castling may still be
illegal this move, because a piece is in the way or the king is in check.

### A position is more than the board

Two games can have the same pieces on the same squares and different legal
moves. In one, a king moved and came back, so it can't castle. In another, a
pawn has just moved two squares, so en passant is possible. That's why FEN
has fields beyond the board, and they're exactly the history your engine
doesn't hold today. Where your engine keeps it is M8's main design decision.

### Kiwipete

Kiwipete is a standard test position, and one of the three in M8:

```
r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1
```

In class we drew it together, one rank at a time, from rank 8 down to rank
1. Rank 8 is `r3k2r`: a rook on a8, three empty squares, the king on e8, two
empty squares, and a rook on h8. Try the other seven ranks yourself, then
check them against the board.

![Kiwipete](diagrams/svg/kiwipete.svg)

| Depth | Perft |
|---|---|
| 1 | 48 |
| 2 | 2,039 |
| 3 | 97,862 |

Two of the 48 first moves are castles, so an engine without castling gets 46.
Before you add castling and en passant, Kiwipete should fail. When they're
right, it passes. That gives you an objective way to know when M8 works.

## 6. Your M8 work

In class, in this order:

1. `./mvnw test`: all 83 tests pass. Commit.
2. Write `PerftTest` with the eleven counts from the
   [M8 handout](https://goleador.github.io/CSC413/guide.html?d=assignments/m8-special-moves/handout).
3. Ask your agent for `Fen.load` and `Perft.count`, with the request below.
4. Run it. Write down the counts you get: they're item 5 of
   `m8-submission.md`, "the first red": your first, failing run.
5. Ask your agent where castling rights and the en passant square should
   live, starting with "Don't change anything". Check its answer in the code.
6. Write that choice as your first `DECISIONS.md` entry.

A first request:

```
Add engine/Fen.java with public static Game load(String fen), and
engine/Perft.java with public static long count(Game game, int depth).
count plays every legal move, counts from there, and undoes the move;
it must leave the game exactly as it found it.

Read the castling and en passant fields from the FEN, but don't add
castling or en passant moves yet.

The start-position rows of PerftTest must pass. Do not change or
delete any test. Run ./mvnw test and show me the result.
```

It has the same shape as Monday's: what to build, what must pass, what it may
not touch, and run the tests. Castling and en passant come in their own
requests after this one, so each diff stays small enough to read.

For step 5:

```
Don't change anything. For castling and en passant, what would this
engine need to remember that it doesn't today? Which classes hold the
board and the move history? Give file and line for each.
```

**Where you should be at the end of class:**

| Test | Expected |
|---|---|
| Your 83 existing tests | Pass |
| Perft, start position, depths 1–4 | Pass |
| Perft, Kiwipete and position 3 | Fail: castling and en passant aren't in yet |

If Kiwipete passes already, check that the test really loads Kiwipete. If the
start position fails, perft has found a bug in your M7 engine: divide by
first move, as the handout shows, and compare with a trusted engine.

## Three things to take from today

| | |
|---|---|
| **Software engineering** | Changing existing software needs a reliable way to check it still works. |
| **Computer science** | Backtracking explores a tree of choices: choose, explore, unchoose. |
| **In practice** | Perft uses backtracking to check your engine on millions of move sequences. |

## 7. M9 and announcements

### What's changed for the end of the course

- **Dropped score.** Your lowest milestone among M0–M8 is dropped, even a
  missing one. M9 can't be dropped.
- **Extra credit.** M9's stretch goal, named in your pitch, earns up to 20%
  extra on M9.
- **M9 is done in groups of two to four**, in one shared repository. Each
  member owns a named part.
- **The defense is on demo day.** Each group has five minutes: a
  three-minute demo, then one question to each member about the part they
  own.

| Date | In class | Due |
|---|---|---|
| Wed Dec 2 | Perft test, M9 groups | M9 pitch, Thu Dec 3, 11:59 PM |
| Mon Dec 7 | Review for the final; M8 retrospective | M8, 11:59 PM |
| Wed Dec 9 | Demo day and defenses: five minutes per group | |
| Mon Dec 14 | Final exam, 8–10 AM | M9, 11:59 PM |

**The final exam** is Monday, December 14, 8–10 AM. Its format is still to
be decided. Bring your computer with its charger, and a pencil and an eraser.
If we use computers, everyone sits in the front rows, not at the back, so I
can walk round the room.

The [syllabus](https://goleador.github.io/CSC413/guide.html?d=Syllabus) has
the details.

### M9: your engine, your idea

Your group chooses what to add to the engine. There is no fixed list, and
ambition is rewarded: a bold goal that lands partway, with an honest record,
can earn as much as a safe one finished. Every idea needs a check you can run
on demo day, the way perft checks M8:

| Idea | How you'd know it works |
|---|---|
| A computer opponent | Random: every move it plays is legal. Smarter: it finds mate in one in positions you choose |
| Chess960 | Its published perft counts |
| PGN import: replay a famous game | It ends in the published final position |
| A UCI adapter | A standard chess program plays a game through it |
| A commentator for illegal moves | One test per reason: pinned, in check, blocked |
| Draws: repetition and the fifty-move rule | Known game sequences that end in each |

The pitch is one per group, in `m9-pitch.md` in the group's repository,
tagged `pitch-m9`, by Thursday, December 3 at 11:59 PM. It has eight parts:

1. **Group**, and the part each member owns.
2. **The idea**, in one sentence.
3. **Why it's interesting** to you.
4. **Base goal:** the smallest version you will demo.
5. **Stretch goal:** the extra credit.
6. **How you'll know it works.**
7. **What it breaks** in your engine: Monday's question.
8. **Risk**, and what you'll show if it happens.

An example, for a computer opponent:

| Part | Example |
|---|---|
| Base goal | Play against the engine in Swing; it picks a random legal move, or a capture if there is one |
| Stretch goal | Minimax two moves deep |
| Check | Base: tests that every move it chooses is legal. Stretch: it finds mate in one in three positions |
| What it breaks | `GameController` asks one view for every move, for both colours |
| Owners | A: the player seam · B: choosing a move · C: the tests and positions |

"What it breaks" is the interesting part. Today the controller asks one
`BoardView` for each move, whoever's turn it is. A computer player needs the
controller to ask a different source for black. That's a seam to design,
and a `DECISIONS.md` entry.

The [M9 handout](https://goleador.github.io/CSC413/guide.html?d=assignments/m9-your-idea/handout)
has the full rules, the demo day format, and the grading.

## Exercises

1. **Four letters.** How many orderings of A, B, C and D are there? Change
   `Orderings` to use four letters and check.
2. **A bug only deep tests find.** Make `undo` in `TicTacToe` forget to switch
   the turn back, and leave the square clearing in. Print depths 1 to 9. At
   which depth does the count first differ? What does that tell you about how
   deep your perft test needs to go?
3. **Test the unchoose step directly.** Write a JUnit test that records the
   board and the side to move, calls `perft(3)`, and checks that both are
   unchanged. Does it catch the bug from exercise 2 at depth 3?
4. **FEN by hand.** Write the FEN for the position after 1. e4 e5. What are
   the side to move and the en passant field?
5. **Your engine.** Which of the four rows in "Undo must put back" does your
   `undoLastMove` already handle? Write the answer as the context of your
   first `DECISIONS.md` entry.

## Related material

- [M8 handout](https://goleador.github.io/CSC413/guide.html?d=assignments/m8-special-moves/handout)
- [M9 handout](https://goleador.github.io/CSC413/guide.html?d=assignments/m9-your-idea/handout)
- [Session 19 notes §7](https://goleador.github.io/CSC413/guide.html?d=lectures/session-19-unit-testing/notes), oracles and perft
- [Session 20 notes](https://goleador.github.io/CSC413/guide.html?d=lectures/session-20-evolution/notes), the four steps, and the rules of castling and en passant
- [Perft results](https://www.chessprogramming.org/Perft_Results) and
  [Forsyth–Edwards Notation](https://www.chessprogramming.org/Forsyth-Edwards_Notation), Chess Programming Wiki
- The demo: [Orderings.java](demo/Orderings.java), [TicTacToe.java](demo/TicTacToe.java) and [TicTacToeTest.java](demo/TicTacToeTest.java)
