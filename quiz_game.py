from data_manager import StateManager


class QuizGame:
    def __init__(self):
        self.state_manager = StateManager()

        (
            self.quizzes,
            self.best_score,
            self.played_count,
        ) = self.state_manager.load()

    def play_quiz(self):
        score = 0

        print(f"총 {len(self.quizzes)}문제입니다.")

        for number, quiz in enumerate(
            self.quizzes,
            start=1,
        ):
            quiz.display(number)

            selected_answer = int(
                input("정답 번호를 입력하세요: ")
            )

            if quiz.is_correct(selected_answer):
                print("정답입니다.")
                score += 1
            else:
                print("오답입니다.")

        self.played_count += 1

        if score > self.best_score:
            self.best_score = score

        print(f"최종 점수: {score} / {len(self.quizzes)}")

        self.state_manager.save(
            self.quizzes,
            self.best_score,
            self.played_count,
        )
