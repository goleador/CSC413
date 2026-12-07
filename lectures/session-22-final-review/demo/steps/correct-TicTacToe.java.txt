import java.util.ArrayList;
import java.util.List;

/**
 * Session 22: session 21's tic-tac-toe, with divide.
 *
 * <p>Squares are numbered 0 to 8, left to right, top to bottom. X moves first.
 * {@code divide(depth)} prints perft(depth - 1) under each legal move, so a
 * wrong total can be traced to one move.
 *
 * <p>Run: {@code java TicTacToe 6} divides from the empty board at depth 6.
 * {@code java TicTacToe 5 4} plays square 4 first, then divides at depth 5.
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

    /** The board, one row per line, with '.' for an empty square. */
    String show() {
        StringBuilder out = new StringBuilder();
        for (int row = 0; row < 3; row++) {
            out.append(new String(squares, row * 3, 3).replace(' ', '.')).append('\n');
        }
        return out.toString();
    }

    public static void main(String[] args) {
        TicTacToe game = new TicTacToe();
        int depth = Integer.parseInt(args[0]);
        for (int i = 1; i < args.length; i++) {
            game.play(Integer.parseInt(args[i]));
        }
        game.divide(depth);
    }
}
