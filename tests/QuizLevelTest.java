
import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.Test;

public class QuizLevelTest {

    @Test
    public void testEasyLevelLoadsQuestions() {
        QuizLevel ql = new QuizLevel(Difficulty.EASY);
        assertEquals(8, ql.getQuestions().size());
    }

    @Test
    public void testIntermediateLevelLoadsQuestions() {
        QuizLevel ql = new QuizLevel(Difficulty.INTERMEDIATE);
        assertEquals(8, ql.getQuestions().size());
    }

    @Test
    public void testAdvancedLevelLoadsQuestions() {
        QuizLevel ql = new QuizLevel(Difficulty.ADVANCED);
        assertEquals(8, ql.getQuestions().size());
    }
}
