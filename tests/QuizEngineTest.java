
import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.Test;

public class QuizEngineTest {

    @Test
    public void testDifficultyEnumExists() {
        assertNotNull(Difficulty.valueOf("EASY"));
        assertNotNull(Difficulty.valueOf("INTERMEDIATE"));
        assertNotNull(Difficulty.valueOf("ADVANCED"));
    }

    @Test
    public void testQuestionsContainPrompts() {
        QuizLevel ql = new QuizLevel(Difficulty.EASY);
        assertNotNull(ql.getQuestions().get(0).getPrompt());
    }
}
