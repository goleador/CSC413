import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

/** Session 21: perft as a test. One row per depth; the expected counts come from an independent count (the oracle). */
class TicTacToeTest {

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
}
