import os
import zipfile

# 1. Crear carpeta temporal
folder = "tests"
os.makedirs(folder, exist_ok=True)

# --- Contenido de los archivos de prueba ---
question_test = """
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
"""

quizlevel_test = """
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
"""

quizengine_test = """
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
"""

# 2. Crear archivos .java dentro de la carpeta
files = {
    "QuestionTest.java": question_test,
    "QuizLevelTest.java": quizlevel_test,
    "QuizEngineTest.java": quizengine_test
}

for filename, content in files.items():
    with open(os.path.join(folder, filename), "w") as f:
        f.write(content)

# 3. Crear el ZIP
zip_filename = "tests_unitarios_quiz.zip"
with zipfile.ZipFile(zip_filename, "w", zipfile.ZIP_DEFLATED) as zipf:
    for filename in files.keys():
        zipf.write(os.path.join(folder, filename))

zip_filename
