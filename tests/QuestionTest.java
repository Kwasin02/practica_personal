
import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.Test;

public class QuestionTest {

    @Test
    public void testCorrectAnswer() {
        Question q = new Question("Test?", "blue");
        assertTrue(q.checkAnswer("blue"));
    }

    @Test
    public void testCaseInsensitiveAnswer() {
        Question q = new Question("Test?", "blue");
        assertTrue(q.checkAnswer("Blue"));
    }

    @Test
    public void testIncorrectAnswer() {
        Question q = new Question("Test?", "blue");
        assertFalse(q.checkAnswer("red"));
    }
}
