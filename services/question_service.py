from repositories.question_repository import QuestionRepository
from services.progress_service import ProgressService


class QuestionService:

    def __init__(self):

        self.question_repository = QuestionRepository()
        self.progress_service = ProgressService()

    # ==========================================
    # Get Questions By Level
    # ==========================================

    def get_questions_by_level(self, level_id):

        questions = self.question_repository.get_questions_by_level(
            level_id
        )

        if not questions:

            return {
                "success": False,
                "message": "Questions not found."
            }

        # Never send answers to frontend
        exam_questions = []

        for question in questions:

            exam_questions.append({
                "question_id": question["question_id"],
                "question": question["question"],
                "options": question["options"]
            })

        return {
            "success": True,
            "data": exam_questions
        }

    # ==========================================
    # Submit Exam
    # ==========================================

    def submit_exam(
        self,
        user_id,
        level_id,
        answers
    ):

        questions = self.question_repository.get_questions_by_level(
            level_id
        )

        if not questions:

            return {
                "success": False,
                "message": "Questions not found."
            }

        # Create Answer Dictionary
        answer_map = {}

        for answer in answers:

            answer_map[
                answer["question_id"]
            ] = answer["selected_answer"]

        # Calculate Score
        score = 0

        for question in questions:

            question_id = question["question_id"]

            if question_id not in answer_map:
                continue

            if answer_map[question_id] == question["answer"]:
                score += 1

        total = len(questions)

        percentage = round(
            (score / total) * 100,
            2
        )

        passed = percentage >= 80

        # Save Progress
        self.progress_service.submit_exam(
            user_id=user_id,
            level_id=level_id,
            score=score,
            total=total,
            percentage=percentage,
            passed=passed
        )

        return {
            "success": True,
            "score": score,
            "total": total,
            "percentage": percentage,
            "passed": passed
        }