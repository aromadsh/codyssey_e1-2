from data_manager import StateManager
from quiz import Quiz


class QuizGame:
    """퀴즈 게임의 메뉴와 진행을 담당한다."""

    def __init__(self) -> None:
        self.state_manager = StateManager()

        (
            self.quizzes,
            self.best_score,
            self.played_count,
        ) = self.state_manager.load()

        self.running = True

    def run(self) -> None:
        print()
        print(
            "Python 퀴즈 게임을 시작합니다."
        )

        while self.running:
            try:
                self.show_menu()

                menu_number = self.read_integer(
                    prompt="메뉴를 선택하세요: ",
                    minimum=1,
                    maximum=5,
                )

                self.handle_menu(menu_number)

            except (
                KeyboardInterrupt,
                EOFError,
            ):
                self.safe_exit()

    @staticmethod
    def show_menu() -> None:
        print()
        print("=" * 40)
        print("Python 퀴즈 게임")
        print("=" * 40)
        print("1. 퀴즈 풀기")
        print("2. 퀴즈 추가")
        print("3. 퀴즈 목록")
        print("4. 점수 확인")
        print("5. 프로그램 종료")
        print("=" * 40)

    def handle_menu(
        self,
        menu_number: int,
    ) -> None:
        if menu_number == 1:
            self.play_quiz()
        elif menu_number == 2:
            self.add_quiz()
        elif menu_number == 3:
            self.show_quiz_list()
        elif menu_number == 4:
            self.show_score()
        elif menu_number == 5:
            self.safe_exit()

    def play_quiz(self) -> None:
        if not self.quizzes:
            print(
                "등록된 퀴즈가 없습니다."
            )
            return

        score = 0

        print()
        print(
            f"총 {len(self.quizzes)}문제입니다."
        )

        for number, quiz in enumerate(
            self.quizzes,
            start=1,
        ):
            quiz.display(number=number)

            selected_answer = (
                self.read_integer(
                    prompt=(
                        f"정답 번호"
                        f"(1-{Quiz.CHOICE_COUNT}): "
                    ),
                    minimum=1,
                    maximum=Quiz.CHOICE_COUNT,
                )
            )

            if quiz.is_correct(
                selected_answer
            ):
                print("정답입니다.")
                score += 1
            else:
                print("오답입니다.")
                print(
                    f"정답은 {quiz.answer}번, "
                    f"{quiz.get_correct_choice()}"
                    "입니다."
                )

        self.played_count += 1

        if score > self.best_score:
            self.best_score = score
            print(
                "새로운 최고 점수입니다."
            )

        print()
        print(
            f"최종 점수: {score} / "
            f"{len(self.quizzes)}"
        )
        print(
            f"최고 점수: "
            f"{self.best_score}"
        )

        self.save_state()

    def add_quiz(self) -> None:
        print()
        print("[퀴즈 추가]")

        question = (
            self.read_non_empty_text(
                "문제를 입력하세요: "
            )
        )

        choices = []

        for number in range(
            1,
            Quiz.CHOICE_COUNT + 1,
        ):
            choice = (
                self.read_non_empty_text(
                    f"{number}번 선택지: "
                )
            )
            choices.append(choice)

        answer = self.read_integer(
            prompt=(
                f"정답 번호"
                f"(1-{Quiz.CHOICE_COUNT}): "
            ),
            minimum=1,
            maximum=Quiz.CHOICE_COUNT,
        )

        try:
            new_quiz = Quiz(
                question=question,
                choices=choices,
                answer=answer,
            )

        except ValueError as error:
            print(
                "퀴즈를 추가할 수 없습니다: "
                f"{error}"
            )
            return

        self.quizzes.append(new_quiz)

        if self.save_state():
            print(
                "퀴즈가 추가되었습니다."
            )
        else:
            self.quizzes.pop()
            print(
                "저장에 실패하여 "
                "퀴즈 추가를 취소했습니다."
            )

    def show_quiz_list(self) -> None:
        print()
        print("[퀴즈 목록]")

        if not self.quizzes:
            print(
                "등록된 퀴즈가 없습니다."
            )
            return

        for number, quiz in enumerate(
            self.quizzes,
            start=1,
        ):
            print(
                f"{number}. "
                f"{quiz.question}"
            )

        print(
            f"총 {len(self.quizzes)}개의 "
            "퀴즈가 있습니다."
        )

    def show_score(self) -> None:
        print()
        print("[점수 확인]")
        print(
            f"최고 점수: "
            f"{self.best_score}"
        )
        print(
            f"게임 실행 횟수: "
            f"{self.played_count}"
        )

    def save_state(self) -> bool:
        return self.state_manager.save(
            quizzes=self.quizzes,
            best_score=self.best_score,
            played_count=self.played_count,
        )

    def safe_exit(self) -> None:
        print()
        print(
            "프로그램을 종료합니다."
        )

        if self.save_state():
            print(
                "현재 데이터를 저장했습니다."
            )
        else:
            print(
                "일부 데이터를 "
                "저장하지 못했습니다."
            )

        self.running = False

    @staticmethod
    def read_non_empty_text(
        prompt: str,
    ) -> str:
        while True:
            value = input(prompt).strip()

            if value:
                return value

            print(
                "공백은 입력할 수 없습니다."
            )

    @staticmethod
    def read_integer(
        prompt: str,
        minimum: int,
        maximum: int,
    ) -> int:
        while True:
            value = input(prompt).strip()

            if not value:
                print(
                    "값을 입력해주세요."
                )
                continue

            try:
                number = int(value)

            except ValueError:
                print(
                    "숫자만 입력해주세요."
                )
                continue

            if not (
                minimum
                <= number
                <= maximum
            ):
                print(
                    f"{minimum}부터 "
                    f"{maximum} 사이의 "
                    "번호를 입력해주세요."
                )
                continue

            return number
