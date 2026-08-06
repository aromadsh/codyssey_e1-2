import json
from datetime import datetime
from pathlib import Path
from typing import Any

from default_data import create_default_quizzes
from quiz import Quiz


class StateManager:
    """state.json의 저장, 불러오기, 복구를 담당한다."""

    def __init__(
        self,
        file_name: str = "state.json",
    ) -> None:
        project_directory = (
            Path(__file__).resolve().parent
        )
        self.file_path = (
            project_directory / file_name
        )

    def load(
        self,
    ) -> tuple[list[Quiz], int, int]:
        if not self.file_path.exists():
            print(
                "state.json이 없어 "
                "기본 데이터를 생성합니다."
            )
            return self.restore_default_state()

        try:
            with self.file_path.open(
                mode="r",
                encoding="utf-8",
            ) as file:
                data = json.load(file)

            self.validate_state_data(data)

            quizzes = [
                Quiz.from_dict(quiz_data)
                for quiz_data in data["quizzes"]
            ]

            return (
                quizzes,
                data["best_score"],
                data["played_count"],
            )

        except (
            OSError,
            UnicodeError,
            json.JSONDecodeError,
            ValueError,
            TypeError,
        ) as error:
            print()
            print(
                "state.json을 정상적으로 "
                "불러올 수 없습니다."
            )
            print(f"오류 내용: {error}")

            self.backup_corrupted_file()

            print(
                "기본 퀴즈 데이터로 복구합니다."
            )

            return self.restore_default_state()

    def save(
        self,
        quizzes: list[Quiz],
        best_score: int,
        played_count: int,
    ) -> bool:
        data = {
            "quizzes": [
                quiz.to_dict()
                for quiz in quizzes
            ],
            "best_score": best_score,
            "played_count": played_count,
        }

        temporary_path = (
            self.file_path.with_suffix(
                ".json.tmp"
            )
        )

        try:
            with temporary_path.open(
                mode="w",
                encoding="utf-8",
            ) as file:
                json.dump(
                    data,
                    file,
                    ensure_ascii=False,
                    indent=2,
                )

            temporary_path.replace(
                self.file_path
            )

            return True

        except (OSError, TypeError) as error:
            print(
                f"데이터 저장에 실패했습니다: "
                f"{error}"
            )

            try:
                if temporary_path.exists():
                    temporary_path.unlink()
            except OSError:
                pass

            return False

    def restore_default_state(
        self,
    ) -> tuple[list[Quiz], int, int]:
        quizzes = create_default_quizzes()
        best_score = 0
        played_count = 0

        saved = self.save(
            quizzes=quizzes,
            best_score=best_score,
            played_count=played_count,
        )

        if saved:
            print(
                "기본 데이터를 "
                "state.json에 저장했습니다."
            )
        else:
            print(
                "기본 데이터로 실행하지만 "
                "파일 저장에는 실패했습니다."
            )

        return (
            quizzes,
            best_score,
            played_count,
        )

    def validate_state_data(
        self,
        data: Any,
    ) -> None:
        if not isinstance(data, dict):
            raise ValueError(
                "state.json의 최상위 데이터는 "
                "객체여야 합니다."
            )

        required_fields = {
            "quizzes",
            "best_score",
            "played_count",
        }

        missing_fields = required_fields - data.keys()

        if missing_fields:
            fields = ", ".join(
                sorted(missing_fields)
            )
            raise ValueError(
                f"state.json의 필수 필드가 "
                f"없습니다: {fields}"
            )

        if not isinstance(
            data["quizzes"],
            list,
        ):
            raise ValueError(
                "quizzes는 목록 형태여야 합니다."
            )

        if not data["quizzes"]:
            raise ValueError(
                "퀴즈 데이터가 한 개 이상 필요합니다."
            )

        self.validate_non_negative_integer(
            "best_score",
            data["best_score"],
        )

        self.validate_non_negative_integer(
            "played_count",
            data["played_count"],
        )

    @staticmethod
    def validate_non_negative_integer(
        field_name: str,
        value: Any,
    ) -> None:
        if (
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 0
        ):
            raise ValueError(
                f"{field_name}는 "
                "0 이상의 정수여야 합니다."
            )

    def backup_corrupted_file(self) -> None:
        if not self.file_path.exists():
            return

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        backup_name = (
            f"state_corrupted_"
            f"{timestamp}.json"
        )

        backup_path = (
            self.file_path.parent / backup_name
        )

        try:
            self.file_path.replace(
                backup_path
            )
            print(
                "손상된 파일을 백업했습니다: "
                f"{backup_name}"
            )

        except OSError as error:
            print(
                "손상 파일 백업에 실패했습니다: "
                f"{error}"
            )
