import java.util.ArrayList;
import java.util.List;

/**
 * Session 21: tic-tac-toe, small enough to count every game.
 *
 * <p>Squares are numbered 0 to 8, left to right, top to bottom. X moves first.
 * {@code perft(depth)} counts the move sequences of exactly depth moves: it
 * tries every move, counts from there, and takes the move back (backtracking).
 */
public final class TicTacToe {

    private static final int[][] LINES = {
        {0, 1, 2}, {3, 4, 5}, {6, 7, 8},   // rows
        {0, 3, 6}, {1, 4, 7}, {2, 5, 8},   // columns
        {0, 4, 8}, {2, 4, 6},              // diagonals
    };

    private final char[] squares = "         ".toCharArray();
    private char toMove = 'X';

    /** The empty squares, or none once someone has won. */
    List<Integer> legalMoves() {
        List<Integer> moves = new ArrayList<>();
        if (isWon()) {
            return moves;
        }
        for (int square = 0; square < 9; square++) {
            if (squares[square] == ' ') {
                moves.add(square);
            }
        }
        return moves;
    }

    void play(int square) {
        squares[square] = toMove;
        toMove = toMove == 'X' ? 'O' : 'X';
    }

    /** Takes back a move on this square: everything play changed. */
    void undo(int square) {
        squares[square] = ' ';
        toMove = toMove == 'X' ? 'O' : 'X';
    }

    boolean isWon() {
        for (int[] line : LINES) {
            char c = squares[line[0]];
            if (c != ' ' && c == squares[line[1]] && c == squares[line[2]]) {
                return true;
            }
        }
        return false;
    }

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

    public static void main(String[] args) {
        for (int depth = 1; depth <= 6; depth++) {
            System.out.printf("depth %d: %,d%n", depth, new TicTacToe().perft(depth));
        }
    }
}
