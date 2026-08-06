import json
from pathlib import Path

from default_data import create_default_quizzes
from quiz import Quiz


class StateManager:
    def __init__(self, file_name="state.json"):
        project_directory = Path(__file__).resolve().parent
        self.file_path = project_directory / file_name

    def load(self):
        if not self.file_path.exists():
            return create_default_quizzes(), 0, 0

        with self.file_path.open(
            mode="r",
            encoding="utf-8",
        ) as file:
            data = json.load(file)

        if data["quizzes"]:
            quizzes = [
                Quiz(
                    question=item["question"],
                    choices=item["choices"],
                    answer=item["answer"],
                )
                for item in data["quizzes"]
            ]
        else:
            quizzes = create_default_quizzes()

        return (
            quizzes,
            data.get("best_score", 0),
            data.get("played_count", 0),
        )

    def save(self, quizzes, best_score, played_count):
        data = {
            "quizzes": [
                {
                    "question": quiz.question,
                    "choices": quiz.choices,
                    "answer": quiz.answer,
                }
                for quiz in quizzes
            ],
            "best_score": best_score,
            "played_count": played_count,
        }

        with self.file_path.open(
            mode="w",
            encoding="utf-8",
        ) as file:
            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=2,
            )
