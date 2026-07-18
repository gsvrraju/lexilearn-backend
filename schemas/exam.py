from pydantic import BaseModel


class Answer(BaseModel):
    question_id: str
    selected_answer: str


class SubmitExamRequest(BaseModel):
    user_id: str
    level_id: str
    answers: list[Answer]