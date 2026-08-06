from typing import Any


class Quiz:
    """퀴즈 한 문제의 데이터와 정답 판정을 담당한다."""

    CHOICE_COUNT = 4

    def __init__(
        self,
        question: str,
        choices: list[str],
        answer: int,
    ) -> None:
        if not isinstance(question, str):
            raise ValueError("문제는 문자열이어야 합니다.")

        if not isinstance(choices, list):
            raise ValueError("선택지는 목록이어야 합니다.")

        if any(
            not isinstance(choice, str)
            for choice in choices
        ):
            raise ValueError(
                "각 선택지는 문자열이어야 합니다."
            )

        cleaned_question = question.strip()
        cleaned_choices = [
            choice.strip()
            for choice in choices
        ]

        if not cleaned_question:
            raise ValueError(
                "문제는 비어 있을 수 없습니다."
            )

        if len(cleaned_choices) != self.CHOICE_COUNT:
            raise ValueError(
                f"선택지는 정확히 "
                f"{self.CHOICE_COUNT}개여야 합니다."
            )

        if any(
            not choice
            for choice in cleaned_choices
        ):
            raise ValueError(
                "선택지는 비어 있을 수 없습니다."
            )

        if (
            not isinstance(answer, int)
            or isinstance(answer, bool)
        ):
            raise ValueError(
                "정답 번호는 정수여야 합니다."
            )

        if not 1 <= answer <= self.CHOICE_COUNT:
            raise ValueError(
                f"정답 번호는 1~"
                f"{self.CHOICE_COUNT} 사이여야 합니다."
            )

        self.question = cleaned_question
        self.choices = cleaned_choices
        self.answer = answer

    def display(
        self,
        number: int | None = None,
    ) -> None:
        if number is not None:
            print(f"\n[문제 {number}]")
        else:
            print("\n[문제]")

        print(self.question)

        for index, choice in enumerate(
            self.choices,
            start=1,
        ):
            print(f"{index}. {choice}")

    def is_correct(
        self,
        selected_answer: int,
    ) -> bool:
        return selected_answer == self.answer

    def get_correct_choice(self) -> str:
        return self.choices[self.answer - 1]

    def to_dict(self) -> dict[str, Any]:
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }

    @classmethod
    def from_dict(
        cls,
        data: dict[str, Any],
    ) -> "Quiz":
        if not isinstance(data, dict):
            raise ValueError(
                "퀴즈 데이터는 객체 형태여야 합니다."
            )

        required_fields = {
            "question",
            "choices",
            "answer",
        }

        missing_fields = required_fields - data.keys()

        if missing_fields:
            fields = ", ".join(
                sorted(missing_fields)
            )
            raise ValueError(
                f"퀴즈의 필수 필드가 없습니다: {fields}"
            )

        return cls(
            question=data["question"],
            choices=data["choices"],
            answer=data["answer"],
        )
