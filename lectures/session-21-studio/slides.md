**CSC 413 · Week 15 · Wednesday Dec 2**

# Evolving and testing complex software

### How do we change software safely, without breaking what already works?

San Francisco State University

> Today has one question: how do you change a large program without breaking what already works? We answer it for your engine, which is about to get castling and en passant. On the way we borrow one idea from algorithms, backtracking, and use it as a testing tool.

---

## Here's what we'll cover
- **Working with existing code**: it's most of the job
- **The challenge of testing a chess engine**: why 83 tests aren't enough
- **A gentle introduction to backtracking**
- **Perft**: backtracking as a testing tool
- **FEN**: testing specific chess positions
- **Your M8 work**, 20 minutes in class
- **M9 and announcements**

> Parts 1 and 2 are the problem. Parts 3 to 5 build the tool that answers it. Part 6 is you using it on your engine, and part 7 is the end of the course.

---

**Part 1 of 7**

# Working with existing code

> Before the engine, the bigger picture. If you work as a software engineer, this is most of the job.

---

**Part 1 · Existing code**

## Most of the job is changing code that already works
- Maintenance is **40 to 80 percent** of what software costs, about 60 on average.
- About **60 percent** of maintenance is adding features, not fixing bugs.

Robert Glass, *Facts and Fallacies of Software Engineering*, 2003

*(reveal)* Your first job will most likely start in a codebase someone else wrote.

> This course had you write an engine from nothing, which is the rare case. At work you'll join a team with years of code, and your first tickets will be changes to it, like Monday's shuffle. The skill is reading and changing code safely, and it's the one that lasts.

---

**Part 1 · Existing code**

## Including your own code

> Any code of your own that you haven't looked at for six or more months might as well have been written by someone else.

Eagleson's law

*(reveal)* Write code, tests, and decision records for a reader who has forgotten everything, including you.

> It doesn't take six months. I wrote Playlist for session 18, and to teach Monday I had to read it again like a stranger. Your M1 code is three months old: open it tonight and see how much you remember.

---

**Part 1 · Existing code**

## Five habits for code you didn't write, or don't remember
- **Run it.** Build it, run it, and run the tests before you read a line.
- **Read the tests.** They say what the code promises.
- **Check the coverage.** Which lines do the tests never run?
- **Ask, then check.** Let an AI explain; confirm every claim in the code.
- **Write it down.** A diagram, a comment, a decision record.

Then, before you change anything, find what it assumes. That was Monday.

> Copy these five down; they work on any codebase, in any language. Running it first tells you whether you're starting from something that works. The tests are the closest thing to a specification most projects have. For habit 4, start the request with "Don't change anything" and ask for file and line, then open the file: an agent can be confidently wrong about code it skimmed. The notes have example questions.

---

**Part 1 · Habit 3**

## Check the coverage: which lines did the tests run?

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

Monday's obvious fix, with the 12 old tests, run with coverage.

*(reveal)* `shuffle` and the first branch are never run. Tests only check the code they run.

> [Demo: in session 20's demo folder, ./slide 10, then right-click PlaylistTest → More Run/Debug → Run with Coverage.] IntelliJ marks each line green if a test ran it and red if none did. Red lines are code nobody has checked. Green only means a test ran it, not that the test checked the result: that was session 19's point about weak tests.

---

**Part 2 of 7**

# The challenge of testing a chess engine

> Now your engine. M8 changes code at its centre, so this question is the whole milestone.

---

**Part 2 · Testing a chess engine**

## M8 adds two moves that depend on the game's history

### Castling

Legal only if this king and this rook have never moved.

### En passant

Legal only right after a pawn moves two squares.

*(reveal)* The board doesn't show history, so core classes will change: `Move`, `Board`, `Game`.

*(reveal)* How will you know you haven't broken a move that worked yesterday?

> Every other move so far was legal or not just from where the pieces stand. These two depend on what happened earlier, which is Monday's Playlist problem: remembering where you are, not where you've been. Changing those classes can break moves that work today. Ask the room how they would find out.

---

**Part 2 · Testing a chess engine**

## Why your 83 tests aren't enough
- Each test checks one position someone thought of.
- Chess has more positions than anyone could write tests for.
- A bug can hide in a position nobody wrote down.

*(reveal)* Could we check millions of positions without writing a test for each one?

> Your tests are good at the cases you imagined. The bugs in move generators live in the cases nobody imagined: a pinned pawn capturing en passant, a castle through a square attacked by a knight. The answer is perft. It's built on an idea from algorithms called backtracking, so that comes first, on a much smaller problem.

---

**Part 3 of 7**

# A gentle introduction to backtracking

> Just enough backtracking to understand perft. CSC 510 covers it properly: analysis, pruning, and classic problems.

---

**Part 3 · Backtracking**

## Every ordering of A, B and C

![A decision tree: start, then A, B or C, then the two remaining letters, ending in the six orderings ABC, ACB, BAC, BCA, CAB, CBA. The path to ABC is highlighted.](diagrams/svg/orderings-tree.svg)

Choose A, then B, then C: **ABC**. Go back one step and choose differently: **ACB**.

*(reveal)* Going back to try another choice is backtracking. Each decision is a branch in a tree.

> Follow the gold path: A, then B, then C, and we have ABC. Then step back to A and take the other branch, C then B. After both orderings that start with A, step back to the start and choose B. Six leaves, six orderings.

---

**Part 3 · Backtracking**

## The pattern: choose, explore, unchoose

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

Exploring is the same problem with one fewer choice, so the method calls itself.

*(reveal)* Recursion lets the same few lines handle any number of decisions.

> [Demo: ./slide 13] Three lines carry the pattern: add a letter, explore everything after it, remove it again. The check at the top stops the recursion when all three letters are chosen. Run it: six orderings, in the order of the tree.

---

**Part 3 · Backtracking**

## Tracing the first two orderings
| Step | The list after it | Prints |
|---|---|---|
| *(reveal)* choose A | [A] |  |
| *(reveal)* choose B | [A, B] |  |
| *(reveal)* choose C | [A, B, C] | **ABC** |
| *(reveal)* unchoose C | [A, B] |  |
| *(reveal)* unchoose B | [A] |  |
| *(reveal)* choose C | [A, C] |  |
| *(reveal)* choose B | [A, C, B] | **ACB** |
| *(reveal)* unchoose B | [A, C] |  |
| *(reveal)* unchoose C | [A] |  |
| *(reveal)* unchoose A | [ ] |  |

*(reveal)* Each unchoose puts the list back the way it was before that choice. Next, B goes first.

> One row per step; indentation shows how deep the recursion is. Before each unchoose row, ask: what does the list hold now? When it's empty again we're back at the start, and the loop tries B the same way.

---

**Part 3 · Backtracking**

## What if we forget to unchoose?

```java
chosen.add(letter);                 // choose
orderings(chosen);                  // explore
// chosen.remove(chosen.size() - 1);   unchoose removed
```

*(reveal)*

```
[A, B, C]
```

*(reveal)* The list never shrinks, so every later branch starts with the letters already used. Changed state must be put back.

> [Demo: ./slide 15] Predict first: how many orderings will it print? Only one. After ABC, the list still holds A, B and C, so every other choice is skipped. Remember this bug: in perft, undo is the unchoose step.

---

**Part 4 of 7**

# Perft: backtracking as a testing tool

> Same pattern, a game instead of letters, and a count instead of a printout.

---

**Part 4 · Perft**

## Perft for tic-tac-toe: count every sequence of moves

```java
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

Squares instead of letters. A count instead of a printout.

Why return 1 when `depth` is 0?

*(reveal)* We've reached the end of one sequence of the length we're counting. It adds one.

> [Demo: ./slide 17] Perft counts every sequence of exactly depth moves; a move by either player counts as one. Nine first moves, eight replies to each: 72 at depth 2. We count the ends of the paths, so a call with depth 0 adds one. The whole program is in the demo folder; run it and you get 9, 72, 504, 3,024, 15,120 and 54,720.

---

**Part 4 · Perft**

## The same bug: `undo` forgets to clear the square

```java
void undo(int square) {
    // squares[square] = ' ';   removed
    toMove = toMove == 'X' ? 'O' : 'X';
}
```

*(reveal)*

```
depth 1: 9
depth 2: 8
depth 3: 7
depth 4: 6
depth 5: 5
depth 6: 4
```

*(reveal)* Only the first branch is counted. Every later move starts on a board full of marks nobody took back.

> [Demo: ./slide 18] Predict before I run it. Each depth starts from a new game, so the first branch is counted right; after that the board is full. The exact wrong numbers depend on the code, for example whether one game is reused for every depth. What matters is that they're wrong.

---

**Part 4 · Perft**

## How did we know 9, 8, 7 was wrong?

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

We remembered the right counts. A test remembers them for us.

*(reveal)* A trusted source of right answers is a **test oracle**. For chess, the counts are published.

> [Demo: ./slide 19] Ask first: how did we know 9, 8, 7 was wrong? Only because we'd just seen 9, 72, 504; nobody will remember those next month, so we put them in a test, the @ParameterizedTest from session 19, one row per depth. For tic-tac-toe I checked the counts with a second program; for chess you don't have to, because they're published, and that's the next slide.

---

**Part 4 · Perft**

## Chess: the same algorithm, a much bigger tree
| Depth | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Tic-tac-toe | 9 | 72 | 504 | 3,024 | 15,120 | 54,720 |
| Chess, from the start | 20 | 400 | 8,902 | 197,281 | 4,865,609 | 119,060,324 |

*(reveal)* The chess counts are published and checked. If your engine gets a different number, something is wrong.

> Your engine already has the three operations perft needs: legalMoves, play, and undoLastMove. Depth 4 runs all of your rules, check and pins included, on almost two hundred thousand positions. The counts are on the Chess Programming Wiki, and every serious engine matches them.

---

**Part 4 · Perft**

## Perft tests three operations: generate, play, undo
| After | Undo must put back |
|---|---|
| Any move | The piece, anything it captured, the side to move |
| A castle | The king *and* the rook |
| En passant | The captured pawn, on its own square, not the one the capturer landed on |
| Every move | Castling rights and the en passant square, as they were |

*(reveal)* Castling and en passant are hard on all three: two pieces move, and extra state must come back.

> Perft plays and takes back millions of moves. If undo misses any row of this table, the counts go wrong, and the M8 grader also checks that perft leaves the game exactly as it found it.

---

**Part 4 · Perft**

## Matching counts don't prove the code is right

Make `undo` forget to switch the turn back, but still clear the square:
| Depth | 1–6 | 7 | 8 | 9 |
|---|---|---|---|---|
| Correct | 9 … 54,720 | 148,176 | 200,448 | 127,872 |
| Turn not restored | the same | 138,951 | 187,822 | 105,146 |

*(reveal)* Test deep enough, from more than one position, and check directly that undo restores everything.

> This bug is invisible to all six rows of our test. It shows up only at depth 7. Two bugs can also cancel each other out and give a correct count. A count that's wrong proves a bug; a count that's right is strong evidence, not proof. That's why M8 asks for three positions and a check that the game is unchanged.

---

**Part 5 of 7**

# FEN: testing specific chess positions

> Perft from the start position has a blind spot.

---

**Part 5 · FEN**

## Can perft from the start position test castling at depth 4?

*(reveal)* No. Neither side can castle, or capture en passant, within four moves.

*(reveal)* Going deeper is slow: depth 6 is 119 million sequences.

*(reveal)* Instead, start perft from a position where castling and en passant are possible.

> Castling needs the knight and bishop out of the way first, which takes more than two moves for each side. So we need a way to set up any position, and a standard way to write one down. That's FEN.

---

**Part 5 · FEN**

## The start position, as FEN

```
rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
```
- Rank 8 first, down to rank 1, split by `/`
- Each rank from a to h
- Upper case white, lower case black: `K Q R B N P`
- A digit is that many empty squares

![The standard starting position.](diagrams/svg/fen-start.svg)

> Read the first rank together: r n b q k b n r is black's back rank, a8 to h8. Then eight black pawns, then four empty ranks written as 8, then white's pawns and back rank. N is the knight, because K is taken by the king.

---

**Part 5 · FEN**

## Six fields, separated by spaces
| Field | Start | Meaning |
|---|---|---|
| Pieces | `rnbqkbnr/…` | The board |
| Side to move | `w` | `w` or `b` |
| Castling rights | `KQkq` | Castles not yet ruled out by a king or rook move; `-` for none |
| En passant | `-` | The square a pawn just skipped, or `-` |
| Halfmove clock | `0` | For the fifty-move rule; M8 can ignore it |
| Move number | `1` | M8 can ignore it |

> K is white kingside, Q white queenside, lower case for black. A right doesn't mean castling is legal right now: pieces may be in the way, or the king in check. It means the king and that rook haven't moved. After 1. e4 the en passant field would say e3, the square the pawn skipped. Notice which two fields you can't see on a board.

---

**Part 5 · FEN**

## A position is more than the board

Two games can have the same pieces on the same squares and different legal moves.
- One king has moved and come back: no castling.
- One pawn has just moved two squares: en passant is possible.

*(reveal)* Where does your engine keep that? That's M8's design decision.

> That's why FEN has fields beyond the board, and it's the Playlist problem again. The castling and en passant fields are exactly the history your engine doesn't hold today.

---

**Part 5 · FEN · Your turn, together**

## Let's draw Kiwipete, one rank at a time

```
r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1
```

![kiwipete-steps](diagrams/svg/kiwipete-steps.svg)
- Ranks go top to bottom: 8 first.
- A letter is a piece. Uppercase is white.
- A digit is that many empty squares.
- Every rank adds up to 8.

> The gold rank is the one to ask about: "Who can tell me what goes on the top row?" Take an answer, then press the arrow to fill it in. Eight presses, one per rank; ask for the reasoning on ranks with digits, like p1ppqpb1. Rank 8: rook, three empty, king, two empty, rook.

---

**Part 5 · FEN**

## Kiwipete: a standard test position

![Kiwipete: kings e1 and e8, rooks in the corners, white queen f3, black queen e7, pawns on d5, e4, b4 and h3, among others.](diagrams/svg/kiwipete.svg)
| Depth | Perft |
|---|---|
| 1 | 48 |
| 2 | 2,039 |
| 3 | 97,862 |

*(reveal)* Your Kiwipete test will fail until castling and en passant work. When it passes, they do.

> This is the board we just drew. Two of the 48 first moves are castles, so an engine without castling gets 46. Kiwipete is full of castling, en passant, and pins, which is why it's in every engine's test suite. Now we have an objective way to know when M8 works.

---

**Part 6 of 7**

# Your M8 work

> Twenty minutes on your own engine. I'll walk round.

---

**Part 6 · Your M8 work**

## In class, in this order
- `./mvnw test`: all 83 tests pass. Commit.
- Write `PerftTest` with the handout's eleven counts.
- Ask your agent for `Fen.load` and `Perft.count` (next slide).
- Run it. Write down the counts you get.
- Ask your agent where castling rights and en passant should live. Check its answer in the code.
- Write that choice as your first `DECISIONS.md` entry.

> The handout has the counts and the exact signatures the grader calls. Step 4's numbers are item 5 of m8-submission.md. Step 5 is habits 4 and 5 from part 1: start with "Don't change anything", ask for file and line, then open the file.

---

**Part 6 · Your M8 work**

## A first request: one change, and the test it must pass

```java
Add engine/Fen.java with public static Game load(String fen), and
engine/Perft.java with public static long count(Game game, int depth).
count plays every legal move, counts from there, and undoes the move;
it must leave the game exactly as it found it.

Read the castling and en passant fields from the FEN, but don't add
castling or en passant moves yet.

The start-position rows of PerftTest must pass. Do not change or
delete any test. Run ./mvnw test and show me the result.
```

> Same shape as Monday's prompt: what to build, what must pass, what it may not touch, and run the tests. Castling comes in its own request after this one, so each diff stays small enough to read. Before you send it, decide where your engine will keep the castling and en passant fields, or ask the agent for options and choose.

---

**Part 6 · Your M8 work**

## Where you should be at the end of class
| Test | Expected |
|---|---|
| Your 83 existing tests | Pass |
| Perft, start position, depths 1–4 | Pass |
| Perft, Kiwipete and position 3 | Fail: castling and en passant aren't in yet |

A red test you can trust. Castling and en passant come next.

> If Kiwipete passes already, check that the test really loads Kiwipete. If the start position fails, perft has found a bug in your M7 engine: divide by first move, as the handout shows.

---

**Before the announcements**

## Three things to take from today
| **Software engineering** | Changing existing software needs a reliable way to check it still works. |
|---|---|
| **Computer science** | Backtracking explores a tree of choices: choose, explore, unchoose. |
| **In practice** | Perft uses backtracking to check your engine on millions of move sequences. |

> If you write down three sentences from today, these are the three. You'll meet backtracking again in CSC 510, and now you have a practical reason it matters.

---

**Part 7 of 7**

# M9 and announcements

> Ten minutes on the end of the course.

---

**Part 7 · Announcements**

## Four changes
- **Dropped score.** Your lowest milestone among M0–M8 is dropped, even a zero.
- **Extra credit.** M9's stretch goal earns up to 20% extra on M9.
- **M9 groups of 2–4,** in one shared repository. Each member owns a part.
- **The defense is on demo day,** not at the final exam.

> If you missed a milestone, that's the one dropped. M9 can't be dropped. On demo day each group has five minutes: a three-minute demo, then I ask each of you one question about the part you own.

---

**Part 7 · Announcements**

## The last three classes
| Date | In class | Due |
|---|---|---|
| Wed Dec 2 | Today: perft test, M9 groups | M9 pitch, Thu Dec 3, 11:59 PM |
| Mon Dec 7 | Review for the final; M8 retrospective | M8, 11:59 PM |
| Wed Dec 9 | Demo day and defenses: 5 minutes per group |  |
| Mon Dec 14 | Final exam, 8–10 AM | M9, 11:59 PM |

> Monday's slide said the defense would be at the final; it's on demo day instead. Pitches get a reply from me by Friday.

---

**Part 7 · Announcements**

## The final exam: Monday Dec 14, 8–10 AM
- The format is still to be decided.
- Bring your computer, with its charger.
- Bring a pencil and an eraser.
- If we use computers, everyone sits in the front rows.

> I'll announce the format before the exam. Bring both, whatever it turns out to be. If we use computers, nobody sits at the back: I want to be able to walk round the room.

---

**Part 7 · M9**

## Some directions, each with a check
| Idea | How you'd know it works |
|---|---|
| A computer opponent | Random: every move it plays is legal. Smarter: it finds mate in one |
| Chess960 | Its published perft counts |
| PGN import: replay a famous game | It ends in the published final position |
| A UCI adapter | A standard chess program plays a game through it |
| A commentator for illegal moves | One test per reason: pinned, in check, blocked |
| Draws: repetition, fifty moves | Known game sequences that end in each |

> These are starting points, not a menu; the handout has more. Every idea needs a check you can run on demo day, the way perft checks M8. If you can't say how you'll know it works, the idea isn't ready to pitch.

---

**Part 7 · M9**

## The pitch: eight parts, one per group
- **Group**, and the part each member owns
- **The idea**, in one sentence
- **Why it's interesting** to you
- **Base goal**: the smallest version you'll demo
- **Stretch goal**: the extra credit
- **How you'll know it works**
- **What it breaks** in your engine
- **Risk**, and what you'll show if it happens

> Part 7 is Monday's question again: what does your engine assume that this idea breaks, and which classes will change? The pitch goes in m9-pitch.md in the group's repository, tagged pitch-m9, by Thursday night.

---

**Part 7 · M9 · Now, 3 minutes**

## Form your group
- Two to four people. No group yet? Tell me now.
- Agree whose engine you start from: the one whose perft is green, if you have a choice.
- Write the pitch together by Thursday, 11:59 PM.

> The M9 handout has a worked example pitch for a computer opponent. One pitch per group, in m9-pitch.md in the group's repository, tagged pitch-m9. I'll reply on Canvas by Friday.

---

## Before you go
- **Tonight:** push your red perft test.
- **Thursday, 11:59 PM:** `m9-pitch.md` in the group's repository, tagged `pitch-m9`.
- **Monday:** M8 due. Review for the final.

> Each member submits the group's repository link on Canvas. Bring questions for the final on Monday.

---

# Next: Monday Dec 7

## Review for the final; M8 retrospective

> M8 is due Monday at 11:59 PM.
