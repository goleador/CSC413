**CSC 413 · Week 15 · Monday Nov 30**

# Software maintenance

### Changing code that already works, and why castling and en passant are harder than they look

San Francisco State University

> Welcome back from the break. Today has one idea: when a new feature breaks something your code assumes, find that assumption before you change anything. We learn it on the Playlist from sessions 18 and 19, then use it on your engine for M8.

---

## Here's what we'll cover
- **Recap:** the Playlist program from sessions 18 and 19, and its tests
- **A new feature:** we add shuffle the obvious way, and a test fails
- **Why it fails:** the code assumed something nobody wrote down
- **Change it safely:** tests first, then let an agent make the change
- **Your engine:** the rules of castling and en passant, and the assumption they break
- **M8** and the last three weeks of the course

The skill: before you change code that works, find what it assumes.

> Parts 1 to 4 use a small program, so the idea is clear before we touch chess. Part 5 applies it to your engine, and part 6 is the milestone that asks you to do it. First, the recap: it has been two weeks and a holiday since we looked at this code.

---

**Part 1 of 6**

# Recap: Playlist and its tests

> [Demo: ./slide 3] Nobody is expected to remember this. We go through what the program does, how next() works, and which tests exist.

---

**Part 1 · Recap**

## Sessions 18 and 19 used one small program

### Session 18 · Mon Nov 9 · Debugging

We used the debugger and logging to find four bugs in `Playlist`.

### Session 19 · Wed Nov 18 · Unit testing

With the bugs fixed, we wrote JUnit tests so they could not come back.

Today we change Playlist. First, how it works.

> Playlist is one class, about a hundred lines, not part of the chess engine. We used it because it is small enough to read in one go. Today is the third thing that happens to any program that works: someone asks for a change.

---

**Part 1 · Recap**

## What Playlist does

```java
Playlist playlist = new Playlist();
playlist.load(List.of(
    "One, 1:00",
    "Two, 2:00",
    "Three, 3:30"));

playlist.nowPlaying()   // "nothing yet"
playlist.next()         // One
playlist.next()         // Two
playlist.next()         // Three
playlist.next()         // One again
```
- `load` adds one song per line: a title and a length
- `next` plays the next song in list order, and goes back to the first after the last
- `nowPlaying` is the title of the last song played

> Each line is a song title and its length. next() plays the songs in the order they were loaded, and after the last one it starts again, like repeat-all on a music app. Before the first next(), nowPlaying() says "nothing yet". Today is only about next().

---

**Part 1 · Recap**

## How `next()` works

```java
private final List<Song> songs = new ArrayList<>();
private int current = -1;
private Song lastPlayed;

Song next() {
    current++;
    if (current >= songs.size()) {
        current = 0;
    }
    lastPlayed = songs.get(current);
    return lastPlayed;
}
```
| Call | current | Returns |
|---|---|---|
| start | -1 |  |
| `next()` | 0 | One |
| `next()` | 1 | Two |
| `next()` | 2 | Three |
| `next()` | 0 | One |

> Three fields: the songs, current, which is the index of the song playing and starts at -1 for nothing yet, and lastPlayed. next() adds one to current, goes back to zero past the end, and returns that song. The greater-or-equal was session 18's first bug. Keep these three fields in mind for part 3.

---

**Part 1 · Recap**

## Session 19's tests check `next()`

```java
@BeforeEach
void threeSongs() {
    playlist = new Playlist();
    playlist.load(List.of("One, 1:00", "Two, 2:00", "Three, 3:30"));
}

@Test
void goesBackToTheFirstSongAfterTheLast() {
    playlist.next();
    playlist.next();
    playlist.next();
    assertEquals("One", playlist.next().title());
}
```

Three tests on `next()`:
- `startsWithTheFirstSong`
- `goesBackToTheFirstSongAfterTheLast`
- `saysNothingIsPlayingBeforeTheFirstSong`

All pass. If a change breaks `next()`, one goes red.

> @BeforeEach gives every test a fresh playlist with the same three songs. In session 19 we wrote these tests to catch bugs. Today you see their second job: when we change next() for a new feature, they tell us normal play still works.

---

**Part 2 of 6**

# A new feature: shuffle

> The program works and has tests. Now someone asks for a change.

---

**Part 2 · A new feature**

## Now say we want to add shuffle

> When shuffle is on, play every song once, in a random order, before any song plays again.

That's shuffle on a music app: the whole playlist, mixed up, with no repeats.

*(reveal)* Take a minute: how would you add it to `next()`?

> Read the request aloud and stress the second half: no song plays twice until every song has played. Most people say: pick a random song in next(). That is what we try next.

---

**Part 2 · A new feature**

## The obvious fix: pick a random song

```java
private Random random;   // null: shuffle is off

void shuffle(Random random) { this.random = random; }

Song next() {
    if (random != null) {
        current = random.nextInt(songs.size());
    } else {
        current++;
        if (current >= songs.size()) {
            current = 0;
        }
    }
    lastPlayed = songs.get(current);
    return lastPlayed;
}
```

A new field, a method to turn shuffle on, and an `if` in `next()`. Normal play is unchanged, and session 19's tests still pass.

*(reveal)* Is it done?

> [Demo: ./slide 10] This is the change most people, and most agents, write first. shuffle() takes a Random so a test can give it a fixed seed and get the same numbers every run. Run the old tests: all pass, because none of them turns shuffle on. Is it done? Let the room argue before the next slide.

---

**Part 2 · A new feature**

## Write the request as a test, and run it

```java
@Test
void shufflePlaysEverySongBeforeRepeating() {
    playlist.shuffle(new Random(42));
    List<String> heard = new ArrayList<>();
    for (int i = 0; i < 3; i++) {
        heard.add(playlist.next().title());
    }
    assertEquals(3, new HashSet<>(heard).size(), "heard " + heard);
}
```

*(reveal)*

```
shufflePlaysEverySongBeforeRepeating()
    heard [Three, One, One] ==> expected: <3> but was: <2>
```

*(reveal)* Each pick is random on its own, so nothing stops a song coming up twice.

> [Demo: ./slide 11] The test is the request: three songs, three presses, three different titles. A HashSet keeps one copy of each title, so its size counts the different songs. The seed 42 makes every run the same, on any machine. Without a seed, three independent picks from three songs are all different only 6 times in 27, so the broken code would still pass about one run in five. One green run proves nothing.

---

**Part 3 of 6**

# Why it fails

> The test says something is wrong. It is not a typo in next().

---

**Part 3 · Why it fails**

## What does Playlist remember?

```java
private final List<Song> songs = new ArrayList<>();
private int current = -1;
private Song lastPlayed;
private Random random;
```

To pick a song that hasn't played yet, `next()` must know which songs have played.

*(reveal)* Playlist remembers where it is, not where it has been. No line inside `next()` can fix that: the class needs a new field.

> Ask: to pass the test, what does next() need to know? Which songs have already played this round. Now look at the fields: a position, the last song, and the random generator. Nothing about the past. The design quietly assumed the next song depends only on where you are. That was true for playing in order, and shuffle breaks it.

---

**Part 3 · Why it fails**

## Find the assumption before you change code
| Ask | For shuffle |
|---|---|
| What must the new feature know? | Which songs have played this round |
| What does the object remember? (its fields) | One position and one song |
| What is each method given? (its parameters) | `next()` is given nothing |

*(reveal)* If the feature needs something the fields and parameters don't have, the change is bigger than one method.

> This is the technique to take away; you use it on your own engine in a few minutes. A method can only use its object's fields and its own parameters. List what the feature needs, list what the code has, and look for the gap. You find it before writing any code.

---

**Part 4 of 6**

# Change it safely

> Now we make the change, and let an agent write it.

---

**Part 4 · Change it safely · Live**

## Hand the change to an agent
| Before |  |
|---|---|
| Old tests | Session 19's tests stay. They show normal play still works. |
| New test | `shufflePlaysEverySongBeforeRepeating`, written by you, red |
| The gap | Tell the agent: Playlist must remember which songs have played |
| After |  |
| All green | Old and new tests pass, and no old test was edited |
| Read the diff | Did it add memory, or a trick that passes this one test? |

> [Demo: ./slide 16, then ./slide diff] We do this live in Claude Code on the Playlist project. The prompt says what the test needs, names the gap from part 3, and says not to edit the tests. Then we run every test and read the diff together. If the agent edited an old test, or special-cased three songs, the review catches it.

---

**Part 4 · Change it safely**

## A fix that adds memory

```java
private final List<Song> toPlay = new ArrayList<>();

Song next() {
    if (random != null) {
        if (toPlay.isEmpty()) {
            toPlay.addAll(songs);
            Collections.shuffle(toPlay, random);
        }
        lastPlayed = toPlay.remove(0);
        return lastPlayed;
    }
    ...  // normal play, unchanged
}
```

`toPlay` holds the songs left this round. When it is empty, a new round starts.

*(reveal)* The fix is a new field, which part 3 predicted before anyone wrote code.

> [Demo: ./slide 17 (only if the agent went wrong)] One correct version, to compare with what the agent wrote. next() takes songs from toPlay and refills it when it runs out. All 13 tests pass: the new one, and the old ones that show normal play still works. Whatever the agent wrote, ask: where does it store the past?

---

**Part 5 of 6**

# Your engine: castling and en passant

> First the exact rules, with boards, because M8 needs them exactly. Then the same question as part 3, on your own code.

---

**Part 5 · The rules**

## Castling: the king and a rook move together

![White king on e1, rooks on a1 and h1, pawns on rank 2, nothing between king and rooks.](diagrams/svg/castle-before.svg)

**Before.** King e1, rooks a1 and h1, nothing between them.

![After castling kingside: king on g1, rook on f1.](diagrams/svg/castle-kingside.svg)

**Kingside.** King e1 to g1. Rook h1 to f1, the square the king crossed.

![After castling queenside: king on c1, rook on d1.](diagrams/svg/castle-queenside.svg)

**Queenside.** King e1 to c1. Rook a1 to d1.

Yellow: where a piece started. Orange: where it ended.

> Castling is one move: the king steps two squares toward a rook, and that rook jumps to the square the king passed. Black castles the same way on rank 8. It is the only move in chess that moves two pieces.

---

**Part 5 · The rules**

## Castling is allowed only if all four hold
- The king has never moved this game, and neither has that rook.
- Every square between them is empty.
- The king is not in check.
- The king does not cross or land on an attacked square.

*(reveal)* A king that moved away and came back still can't castle.

![Black bishop on c4 attacks d3, e2 and f1. White king on e1, rooks on a1 and h1.](diagrams/svg/castle-attacked.svg)

The bishop on c4 attacks f1, so White can't castle kingside. Queenside is allowed.

> White is not in check and g1 is safe, but the king would cross f1, which the bishop attacks. Queenside is fine: b1, c1 and d1 are empty, and the king only crosses d1 and lands on c1. Rule 1 is about history: you can't see it on the board.

---

**Part 5 · The rules**

## En passant: capturing a pawn that jumped past

![White pawn on e5. Black pawn on d7.](diagrams/svg/ep-1.svg)

**1.** A white pawn on e5. A black pawn on d7 hasn't moved.

![Black pawn has moved from d7 to d5, beside the white pawn on e5.](diagrams/svg/ep-2.svg)

**2.** Black moves d7 to d5, two squares, landing beside it.

![White pawn has moved from e5 to d6. The black pawn on d5 is removed.](diagrams/svg/ep-3.svg)

**3.** White takes e5 to d6, as if Black had moved one square. The pawn on d5 is removed.

> A pawn may move two squares on its first move. En passant, French for "in passing", stops that jump from slipping past an enemy pawn. White moves diagonally onto d6, the square Black skipped, and removes the pawn on d5. Every other capture removes the piece on the square you move to; this one doesn't.

---

**Part 5 · The rules**

## En passant is allowed only if all three hold
- An enemy pawn has just moved two squares from its starting square.
- Your pawn stands right beside the square where it landed.
- You capture on the very next move. Wait one move and the chance is gone.

![White pawn on e5, black pawn on d5.](diagrams/svg/ep-question.svg)

White may take en passant only if Black's last move was d7 to d5.

*(reveal)* The same board can allow en passant or not. It depends on the last move.

> The third condition catches people: if White plays any other move first, the right is gone, though the pawns are still side by side. If the black pawn reached d5 one square at a time, there is no en passant either. You can't tell from the board.

---

**Part 5 · Your engine**

## Your board remembers where the pieces are, not what happened
| Rule | What it needs to know |
|---|---|
| En passant | Did the enemy pawn move two squares on the very last move? |
| Castling | Has this king, or this rook, ever moved? |

*(reveal)* The same gap as shuffle: the rule needs the past, and the code only stores the present.

> Use part 3's question. What do the rules need? History. What does your engine have? A board with pieces on squares. Two boards can look identical and differ in whether castling is legal. That is the Playlist problem again.

---

**Part 5 · Your engine · Groups · 12 minutes**

## Find the gap in your own engine
- **Fields:** what do `Board`, `Move`, and `Game` remember? Is any of it about the past?
- **Parameters:** what is `legalMoves` given? Could it know the last move?
- **Two more assumptions** these rules break: a move moves one piece; the captured piece is on the square you move to.

Write the file and line for each. Compare with your group.

> Open your own repo; compare with your group. Item 3 is two more assumptions found the same way: castling moves two pieces, and en passant captures a pawn that isn't on the destination square. Don't settle designs here. How you store history is your first decision for M8.

---

**Part 6 of 6**

# M8 and the last three weeks

> M8 is the same recipe as parts 1 to 4, on your engine.

---

**Part 6 · M8 · Due Monday Dec 7**

## M8: the same recipe, on your engine
| Playlist | M8 |
|---|---|
| Old tests stay | Your M1–M7 tests stay green |
| Find the gap | Your hunt: what your engine must start remembering |
| New test, red | Perft: a JUnit test with known move counts |
| Agent changes it | Castling, en passant, and loading a position from FEN. Agents may write all of it. |
| Read the diff | `DECISIONS.md`: how you chose to store history. `m8-submission.md`, in your own words. |

> Read it row by row against the Playlist. Agents may write any of the code. What you own is the gap you found, the test that proves it, and the decision about how history is stored, written in your own words. FEN is a one-line text format for a position; the handout explains it.

---

**Part 6 · M8**

## Remember perft? It is your red test for M8

From session 19: count every position reachable in exactly *n* moves, and compare with counts many people have checked.
| Position | Depths | Correct counts |
|---|---|---|
| Start | 1–4 | 20 · 400 · 8,902 · 197,281 |
| Kiwipete | 1–3 | 48 · 2,039 · 97,862 |
| Position 3 | 1–4 | 14 · 191 · 2,812 · 43,238 |

*(reveal)* Shuffle needed one hand-written test. Chess has too many cases, so you test against verified counts.

> Any mistake in castling or en passant shows up as a wrong number. Kiwipete and position 3 are standard test positions full of castling, en passant and pins. The start position reaches neither by depth 4, so loading a position from FEN is how you set them up. Wednesday's studio starts the perft test in class.

---

**Part 6 · From M8 on**

## How the work runs
- **Groups, as in M7.** Groups of 1–3 compare code and borrow ideas, with a citation. Your own repo, your own submission.
- **AI encouraged.** Agents may write any code, rules included. You own the spec, the test, the review, and the decisions.
- **Your own words.** An agent may check your facts, not write your sentences.

Be ambitious. A bold attempt with an honest record can score as well as a safe one.

> Same group format as M7. Giving a groupmate's code to an agent is still not allowed. The write-up is graded on what only you know: what you asked for, what came back wrong, and how you found out.

---

**Part 6 · What's left**

## The last three weeks
| Date | In class | Due |
|---|---|---|
| Wed Dec 2 | Studio: start your perft test; pitch your M9 idea | M9 pitch, Thu Dec 3 |
| Mon Dec 7 | Review for the final; M8 retrospective | M8 |
| Wed Dec 9 | Demo day: every group shows its M9 work |  |
| Mon Dec 14 | Final exam (8–10) and individual defenses | M9 |

M9 is your own extension of the engine. The course ends there.

> M9 is pitched Wednesday, shown on demo day, and defended individually at the final. The defense format is still being settled; I'll confirm it Wednesday.

---

## Exit question

> A to-do app stores each task with one due date. The team adds "repeat every week." What does the app need to know that it doesn't store? Write one test you would write before the change.

> Two minutes, on paper, hand it in at the door. It is today's question on a new program. For Wednesday: confirm your group and bring one M9 idea each.

---

# Next: Wednesday Dec 2

## Studio: perft and M9 pitches

> Bring your laptop with your engine open.
