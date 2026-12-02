import java.util.ArrayList;
import java.util.List;

/**
 * Session 21: every ordering of A, B and C, by backtracking.
 *
 * <p>Choose a letter, explore every ordering that starts that way, then
 * unchoose it and try the next letter.
 */
public final class Orderings {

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

    public static void main(String[] args) {
        orderings(new ArrayList<>());
    }
}
