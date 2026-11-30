# Session 20 — Software maintenance: changing code that already works

Most of the work on a program happens after it first works: someone asks for
a feature, and the code has to change. This session is about making that
change safely, whether you write it or an agent does.

The idea in one line: **before you change code that works, find what it
assumes.** If a new feature needs to know something the code doesn't store,
the change is bigger than one method, and you want to know that before
anyone writes a line.

We learn it on the `Playlist` from sessions 18 and 19, then apply it to your
engine. Castling and en passant break the same kind of assumption, and M8 asks
you to handle them.

## 1. Recap: Playlist and its tests

In session 18 we used the debugger and logging to find four bugs in a small
class, `Playlist`. In session 19 we fixed them and wrote JUnit tests so they
could not come back. The code is in `demo/` in this session's folder.

### What Playlist does

```java
Playlist playlist = new Playlist();
playlist.load(List.of("One, 1:00", "Two, 2:00", "Three, 3:30"));

playlist.nowPlaying()   // "nothing yet"
playlist.next()         // One
playlist.next()         // Two
playlist.next()         // Three
playlist.next()         // One again
```

- `load` adds one song for each line: a title and a length.
- `next` plays the next song in list order, and goes back to the first song
  after the last.
- `nowPlaying` is the title of the last song played, or `"nothing yet"`.

### How `next()` works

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

`current` is the index of the song playing. It starts at -1, meaning nothing
has played yet. Each call adds one, and past the end it goes back to 0:

| Call | `current` | Returns |
|---|---|---|
| start | -1 | |
| `next()` | 0 | One |
| `next()` | 1 | Two |
| `next()` | 2 | Three |
| `next()` | 0 | One |

The `>=` was session 18's first bug: it used to be `>`, and playing past the
last song crashed.

### The tests

Session 19 left three tests on `next()`, each starting from the same three
songs:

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

The other two are `startsWithTheFirstSong` and
`saysNothingIsPlayingBeforeTheFirstSong`. All pass. In session 19 their job
was to catch bugs. Today they have a second job: when we change `next()`,
they show that normal play still works.

## 2. A new feature: shuffle

The request:

> When shuffle is on, play every song once, in a random order, before any
> song plays again.

That is shuffle on a music app: you hear the whole playlist, mixed up, with
no repeats until every song has played.

### The obvious fix

Most people's first attempt, and most agents', is to pick a random song in
`next()`:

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

It compiles, pressing next gives random songs, and session 19's tests still
pass. None of them turns shuffle on, so they can't see a problem with it.

`shuffle()` takes a `Random` instead of making its own so that a test can pass
one with a fixed **seed**. `new Random(42)` produces the same numbers every
time, on every machine, so a test of random behaviour gives the same result
on every run.

### Write the request as a test

Turn the request into something that can fail: with three songs, three
presses of next must give three different titles.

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

A `HashSet` keeps one copy of each title, so its size is the number of
different songs heard. Run it:

```
shufflePlaysEverySongBeforeRepeating()
    heard [Three, One, One] ==> expected: <3> but was: <2>
```

"One" played twice and "Two" never played. Each call to `nextInt` is a fresh
random pick from all three songs, like rolling a die three times, and nothing
stops the same number coming up twice.

Without the fixed seed this test would be unreliable. Three picks from three
songs give 3 × 3 × 3 = 27 equally likely results, and only 6 of them have
three different songs. So the broken code passes about one run in five. One
green run of a test on random behaviour proves very little.

## 3. Why it fails

To pass the test, `next()` has to pick a song that hasn't played yet this
round. So it needs to know which songs have already played. Look at what
`Playlist` stores:

```java
private final List<Song> songs = new ArrayList<>();
private int current = -1;
private Song lastPlayed;
private Random random;
```

A position, the last song, and the random generator. Nothing about the past.

**Playlist remembers where it is, not where it has been.** No line inside
`next()` can fix that, because the information isn't anywhere in the object.
The class needs a new field.

The original design made an assumption nobody wrote down: *the next song
depends only on the current position.* That was true when songs played in
order. Shuffle breaks it.

### Finding the assumption before you change code

A method can use only two things: its object's fields and its own parameters.
So before changing code, ask three questions:

| Ask | For shuffle |
|---|---|
| What must the new feature know? | Which songs have played this round |
| What does the object remember? (its fields) | One position and one song |
| What is each method given? (its parameters) | `next()` is given nothing |

If the feature needs something that isn't in the fields or the parameters,
the change is bigger than one method. You found that out without writing any
code.

## 4. Change it safely

Now the change can be made, by you or by an agent. The order matters:

1. **Keep the old tests.** Session 19's tests show normal play still works
   after the change.
2. **Write the new test first, and watch it fail.** That is
   `shufflePlaysEverySongBeforeRepeating`. A test you have never seen fail
   may not test anything (session 19).
3. **Say what the gap is.** Tell the agent that Playlist must remember which
   songs have played this round. Without that, an agent may patch `next()` in
   a way that passes this one test and nothing more.
4. **Run every test.** All must pass, and no old test may have been edited.
5. **Read the diff.** Did the change add memory, or a trick? Would you be
   able to change this code next month without the agent?

In class we gave the change to an agent with this prompt:

```
The test shufflePlaysEverySongBeforeRepeating in PlaylistTest.java fails.
Make it pass by changing Playlist.java.

When shuffle is on, every song must play once, in a random order, before any
song plays again. Playlist will need to remember which songs have already
played this round.

Do not change PlaylistTest.java. Run ./run-tests.sh and show me the result.
```

### A fix that adds memory

One correct version keeps a list of the songs still to play this round:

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

When `toPlay` is empty, a round starts: every song goes in, in a shuffled
order. Each `next()` takes the first one out, so no song repeats until the
round is over. All 13 tests pass, the new one and the old ones.

The fix is a new field, which is what section 3 predicted. Other correct
versions exist, such as keeping a set of songs already played. Each of them
stores the past somewhere.

## 5. Your engine: castling and en passant

M8 adds the two chess rules your engine doesn't have yet. Here they are
exactly, because "roughly right" fails perft.

The boards use the squares your engine uses: files a–h from left to right,
ranks 1–8 from White's side. Yellow marks where a piece started, and orange
where it ended.

### Castling

Castling is one move in which the king and a rook move together. The king
moves two squares toward the rook, and the rook jumps to the square the king
crossed.

| | | |
|---|---|---|
| ![Before castling: white king on e1, rooks on a1 and h1, pawns on rank 2.](diagrams/svg/castle-before.svg) | ![After castling kingside: king on g1, rook on f1.](diagrams/svg/castle-kingside.svg) | ![After castling queenside: king on c1, rook on d1.](diagrams/svg/castle-queenside.svg) |
| **Before.** King e1, rooks a1 and h1. | **Kingside.** King e1 to g1, rook h1 to f1. | **Queenside.** King e1 to c1, rook a1 to d1. |

Black castles the same way on rank 8: king e8 to g8 with rook h8 to f8, or
king e8 to c8 with rook a8 to d8. It is the only move in chess that moves two
pieces.

Castling is allowed only if all four of these hold:

1. The king has never moved this game, and neither has that rook.
2. Every square between them is empty.
3. The king is not in check.
4. The king does not cross or land on a square an enemy piece attacks.

![Black bishop on c4 attacking d3, e2 and f1. White king on e1, rooks on a1 and h1.](diagrams/svg/castle-attacked.svg)

Here White is not in check, and g1 is safe, but the black bishop on c4
attacks f1. The king would cross f1, so White can't castle kingside.
Queenside is allowed: b1, c1 and d1 are empty, and the king only crosses d1
and lands on c1, neither of them attacked. The rook crosses b1, but only the
king's squares have to be safe.

Rule 1 is about the whole game, not the current position. A king that moved
away and came back to e1 looks exactly like one that never moved, and it can
never castle again.

### En passant

A pawn may move two squares on its first move. En passant ("in passing")
stops that jump from slipping past an enemy pawn.

| | | |
|---|---|---|
| ![White pawn on e5, black pawn on d7.](diagrams/svg/ep-1.svg) | ![Black pawn moved from d7 to d5, beside the white pawn on e5.](diagrams/svg/ep-2.svg) | ![White pawn moved from e5 to d6; the black pawn on d5 is removed.](diagrams/svg/ep-3.svg) |
| **1.** A white pawn on e5. A black pawn on d7 hasn't moved. | **2.** Black moves d7 to d5, two squares, landing beside the white pawn. | **3.** White captures as if Black had moved one square: e5 to d6. The pawn on d5 is removed. |

En passant is allowed only if all three of these hold:

1. An enemy pawn has just moved two squares from its starting square.
2. Your pawn stands right beside the square where it landed.
3. You capture on the very next move. If you play anything else first, the
   chance is gone.

![White pawn on e5 beside a black pawn on d5.](diagrams/svg/ep-question.svg)

In this position White may take en passant only if Black's last move was d7
to d5. If the black pawn got to d5 earlier, or one square at a time, White
can't. The same board can allow en passant or not, depending on the last
move.

Notice also where the captured pawn is. In every other capture, the piece
taken is on the square you move to. In en passant it is beside that square.

### Your board remembers where the pieces are, not what happened

Ask section 3's questions about the new rules:

| Rule | What it needs to know |
|---|---|
| En passant | Did the enemy pawn move two squares on the very last move? |
| Castling | Has this king, or this rook, ever moved? |

Both need the past. Your board stores where the pieces are now. Two positions
can have every piece on the same square and still differ in whether castling
or en passant is legal. That is the Playlist problem again: the rule needs
history, and the code only stores the present.

### Exercise: find the gap in your own engine

Open your engine and answer, with the file and line for each:

1. **Fields:** what do `Board`, `Move`, and `Game` remember? Is any of it
   about the past?
2. **Parameters:** what is `legalMoves` given? Could it know what the last
   move was?
3. **Two more assumptions** these rules break. Where does your code assume
   that a move moves exactly one piece? Where does it assume that the captured
   piece is on the square the move lands on?

Compare your answers with your group. How your engine will remember history
is your first entry in `DECISIONS.md` for M8.

## 6. M8 and the last three weeks

M8 is the same recipe as sections 1 to 4, on your engine:

| Playlist | M8 |
|---|---|
| Old tests stay | Your M1–M7 tests stay green |
| Find the gap | What your engine must start remembering |
| New test, red | Perft: a JUnit test with known move counts |
| Agent changes it | Castling, en passant, and loading a position from FEN. Agents may write all of it. |
| Read the diff | `DECISIONS.md`: how you chose to store history. `m8-submission.md`, in your own words. |

### Perft is the new test

Session 19 ended with perft: count every position reachable in exactly *n*
moves and compare with counts that many people have checked. For shuffle, one
hand-written test captured the request. Castling and en passant have too many
cases to list by hand, so the counts are the test. Any mistake in a rule
shows up as a wrong number.

| Position | Depths | Correct counts |
|---|---|---|
| Start | 1–4 | 20 · 400 · 8,902 · 197,281 |
| Kiwipete | 1–3 | 48 · 2,039 · 97,862 |
| Position 3 | 1–4 | 14 · 191 · 2,812 · 43,238 |

Kiwipete and position 3 are standard test positions full of castling, en
passant and pins. The start position reaches neither rule by depth 4, which
is why M8 also asks you to load a position from FEN, a one-line text format
for a position. The M8 handout has the details.

### How the work runs from M8 on

- **Groups, as in M7.** Groups of 1–3 compare code and borrow ideas, with a
  citation. Each of you builds in your own repository and submits your own
  work. Giving a groupmate's code to an agent is not allowed.
- **AI encouraged.** Agents may write any code, the rules of chess included.
  You own the specification, the test, the review, and the decisions.
- **Your own words.** An agent may check your facts, not write your
  sentences. Write-ups are graded on what only you know: what you asked for,
  what came back wrong, and how you found out.

Be ambitious. A bold attempt with an honest record can score as well as a
safe one.

| Date | In class | Due |
|---|---|---|
| Wed Dec 2 | Studio: start your perft test; pitch your M9 idea | M9 pitch, Thu Dec 3 |
| Mon Dec 7 | Review for the final; M8 retrospective | M8 |
| Wed Dec 9 | Demo day: every group shows its M9 work | |
| Mon Dec 14 | Final exam (8–10) and individual defenses | M9 |

M9 is your own extension of the engine. The course ends there.

## Exercises

1. Run `demo/run-tests.sh` (or `PlaylistTest` in IntelliJ) with the obvious
   fix and seed 7. Does the test pass? What does that tell you about a single
   green run?
2. Write a second shuffle test: after six presses with three songs, each song
   has played exactly twice. Does the `toPlay` version pass it?
3. Add `previous()`, which goes back to the song played before the current
   one. Which questions from section 3 do you ask first, and what new field
   does it need?
4. A to-do app stores each task with one due date. The team adds "repeat
   every week." What does the app need to know that it doesn't store? Write
   the test you would write before the change.
5. Before Wednesday: for your own engine, write the answers to the exercise
   in section 5 as the first entry of `DECISIONS.md`.
