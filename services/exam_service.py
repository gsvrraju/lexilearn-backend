from repositories.question_repository import QuestionRepository
from repositories.progress_repository import ProgressRepository
from repositories.learning_repository import LearningRepository


class ExamService:

    def __init__(self):
        self.question_repository = QuestionRepository()
        self.progress_repository = ProgressRepository()
        self.learning_repository = LearningRepository()

    # ==========================================
    # Submit Exam
    # ==========================================

    def submit_exam(self, request):

        questions = self.question_repository.get_questions_by_level(
            request.level_id
        )

        if not questions:
            return {
                "success": False,
                "message": "No questions found."
            }

        # Create lookup dictionary
        correct_answers = {}

        for question in questions:
            correct_answers[
                question["question_id"]
            ] = question["answer"]

        score = 0

        for answer in request.answers:

            if (
                answer.question_id in correct_answers
                and answer.selected_answer
                == correct_answers[answer.question_id]
            ):
                score += 1

        total_questions = len(questions)

        percentage = round(
            (score / total_questions) * 100,
            2
        )

        passed = percentage >= 80

        # Save Exam Result
        self.progress_repository.save_exam_result(
            request.user_id,
            request.level_id,
            score,
            percentage,
            passed
        )

        # Unlock next level
        if passed:

            # ✅ 1. mark current level completed
            self.progress_repository.complete_level(
                request.user_id,
                request.level_id
            )

            next_level = self.learning_repository.get_next_level(
                request.level_id
            )

            if next_level:

                next_level_id = next_level["level_id"]

                # ✅ 2. unlock next level
                self.progress_repository.unlock_level(
                    request.user_id,
                    next_level_id
                )

                # 🔥 3. UPDATE CURRENT LEVEL (THIS FIXES YOUR BUG)
                self.progress_repository.update_current_level(
                    request.user_id,
                    next_level_id
                )

                # ✅ 4. unlock first class
                first_class = self.learning_repository.get_first_class(
                    next_level_id
                )

                if first_class:

                    self.progress_repository.unlock_class(
                        request.user_id,
                        first_class["class_id"]
                    )

        return {
            "success": True,
            "message": (
                "Congratulations! You passed the exam."
                if passed
                else "You failed. Please try again."
            ),
            "score": score,
            "total_questions": total_questions,
            "percentage": percentage,
            "passed": passed
        }