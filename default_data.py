from quiz import Quiz


def create_default_quizzes():
    return [
        Quiz(
            question="Python을 만든 사람은 누구일까요?",
            choices=[
                "Guido van Rossum",
                "Linus Torvalds",
                "James Gosling",
                "Dennis Ritchie",
            ],
            answer=1,
        ),
        Quiz(
            question="Python에서 함수를 정의할 때 사용하는 키워드는 무엇일까요?",
            choices=[
                "func",
                "def",
                "function",
                "method",
            ],
            answer=2,
        ),
        Quiz(
            question="Python의 리스트를 나타내는 기호는 무엇일까요?",
            choices=[
                "( )",
                "{ }",
                "[ ]",
                "< >",
            ],
            answer=3,
        ),
        Quiz(
            question="Python에서 화면에 값을 출력하는 함수는 무엇일까요?",
            choices=[
                "input()",
                "print()",
                "output()",
                "write()",
            ],
            answer=2,
        ),
        Quiz(
            question="Python에서 조건문에 사용하는 키워드는 무엇일까요?",
            choices=[
                "if",
                "for",
                "def",
                "class",
            ],
            answer=1,
        ),
    ]
