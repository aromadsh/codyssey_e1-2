# codyssey_e1-2

Python 표준 라이브러리를 활용하여 구현한 콘솔 기반 퀴즈 게임입니다.  
퀴즈 데이터를 객체로 관리하고, `state.json` 파일을 이용하여 사용자가 추가한 퀴즈와 최고 점수를 프로그램 종료 후에도 유지하도록 구현했습니다.

## 1. 프로젝트 목표

이 프로젝트의 목표는 Python의 기본 문법과 객체지향 프로그래밍, 예외 처리, JSON 파일 입출력, Git/GitHub 사용을 직접 적용하여 간단한 퀴즈 프로그램을 구현하는 것입니다.

주요 학습 내용:
- Python 기본 자료형 및 제어문
- 함수와 클래스
- `__init__`, `self`, 속성(attribute), 메서드(method)
- `try-except` 예외 처리
- JSON 파일 읽기/쓰기
- 프로그램 종료 후 데이터 유지
- Git 커밋, 브랜치, 병합, clone, pull

## 2. 실행 환경

- Python 3.10 이상
- Python 표준 라이브러리만 사용
- macOS / Linux / Windows 터미널 환경

Python 버전 확인:

```bash
python3 --version
```

프로그램 실행:

```bash
python3 main.py
```

## 3. 프로젝트 구조

```text
codyssey_e1-2/
├── main.py
├── quiz.py
├── quiz_game.py
├── data_manager.py
├── default_data.py
├── state.json
├── .gitignore
├── README.md
└── docs/
    └── screenshots/
```

### 파일별 역할

| 파일 | 역할 |
|---|---|
| `main.py` | 프로그램 실행 시작 |
| `quiz.py` | 하나의 퀴즈 데이터와 정답 판정 담당 |
| `quiz_game.py` | 메뉴, 사용자 입력, 퀴즈 진행, 점수 처리 담당 |
| `data_manager.py` | `state.json` 읽기, 쓰기, 검증 및 복구 담당 |
| `default_data.py` | 기본 퀴즈 데이터 생성 |
| `state.json` | 퀴즈 목록, 최고 점수, 실행 횟수 저장 |
| `.gitignore` | Git에서 제외할 파일 설정 |
| `README.md` | 프로젝트 설명 및 실행 방법 |

## 4. 주요 기능

프로그램 실행 시 다음 메뉴가 표시됩니다.

```text
========================================
Python 퀴즈 게임
========================================
1. 퀴즈 풀기
2. 퀴즈 추가
3. 퀴즈 목록
4. 점수 확인
5. 프로그램 종료
========================================
```

### 4.1 퀴즈 풀기

등록된 퀴즈를 순서대로 풀 수 있습니다.  
각 문제는 4개의 선택지를 가지며, 사용자가 입력한 번호와 정답을 비교하여 정답/오답을 판정합니다.

### 4.2 퀴즈 추가

사용자가 새로운 퀴즈를 직접 추가할 수 있습니다.

입력 항목:
- 문제
- 선택지 4개
- 정답 번호 1~4

추가된 퀴즈는 `state.json`에 저장되므로 프로그램을 종료한 뒤 다시 실행해도 유지됩니다.

### 4.3 퀴즈 목록

현재 저장된 전체 퀴즈 문제를 확인할 수 있습니다.  
기본 퀴즈는 5개 이상 제공되며, 사용자가 추가한 퀴즈도 함께 표시됩니다.

### 4.4 점수 확인

다음 정보를 확인할 수 있습니다.
- 최고 점수
- 게임 실행 횟수

점수 정보도 `state.json`에 저장되어 재실행 후에도 유지됩니다.

### 4.5 프로그램 종료

메뉴에서 종료를 선택하면 현재 데이터를 저장한 후 프로그램을 종료합니다.

또한 실행 중 `Ctrl+C` 또는 EOF 입력이 발생해도 예외를 처리하여 비정상 종료를 방지합니다.

## 5. 입력 오류 처리

잘못된 입력이 들어와도 프로그램이 종료되지 않고 다시 입력할 수 있도록 처리했습니다.

### 빈 값 입력

```text
메뉴를 선택하세요:
값을 입력해주세요.
```

### 문자 입력

```text
메뉴를 선택하세요: abc
숫자만 입력해주세요.
```

### 허용 범위를 벗어난 번호

```text
메뉴를 선택하세요: 6
1부터 5 사이의 번호를 입력해주세요.
```

퀴즈 정답 번호는 1~4 범위만 입력할 수 있습니다.

## 6. Quiz 클래스

`Quiz` 클래스는 하나의 퀴즈 문제를 담당합니다.

주요 속성:
- `question`: 문제
- `choices`: 선택지 목록
- `answer`: 정답 번호

예시:

```python
quiz = Quiz(
    question="Python에서 출력에 사용하는 함수는?",
    choices=[
        "input()",
        "print()",
        "write()",
        "show()",
    ],
    answer=2,
)
```

객체 생성 시 다음을 검증합니다.
- 문제가 문자열인지
- 문제가 비어 있지 않은지
- 선택지가 리스트인지
- 선택지가 정확히 4개인지
- 각 선택지가 문자열인지
- 빈 선택지가 없는지
- 정답 번호가 정수인지
- 정답 번호가 1~4 범위인지

잘못된 데이터가 전달되면 `ValueError`를 발생시켜 잘못된 `Quiz` 객체가 만들어지지 않도록 했습니다.

## 7. JSON 데이터 저장

프로그램 상태는 `state.json` 파일에 저장됩니다.

```json
{
  "quizzes": [
    {
      "question": "Python에서 출력에 사용하는 함수는?",
      "choices": [
        "input()",
        "print()",
        "write()",
        "show()"
      ],
      "answer": 2
    }
  ],
  "best_score": 3,
  "played_count": 2
}
```

### 저장되는 정보

| 항목 | 의미 |
|---|---|
| `quizzes` | 전체 퀴즈 목록 |
| `question` | 문제 내용 |
| `choices` | 선택지 4개 |
| `answer` | 정답 번호 |
| `best_score` | 최고 점수 |
| `played_count` | 게임 실행 횟수 |

JSON 저장 시 한글을 그대로 저장하도록 다음 옵션을 사용합니다.

```python
json.dump(
    data,
    file,
    ensure_ascii=False,
    indent=2,
)
```

## 8. 데이터 복구

`state.json`이 없거나 데이터가 손상된 경우에도 프로그램이 중단되지 않도록 예외 처리를 적용했습니다.

```text
state.json 읽기
        ↓
정상 데이터인가?
   ┌────┴────┐
   │         │
  YES        NO
   │         │
데이터 사용   오류 감지
             ↓
      손상 파일 백업
             ↓
      기본 퀴즈 생성
             ↓
      새로운 state.json 저장
```

`Quiz` 클래스에서 잘못된 데이터를 감지하면 `ValueError`가 발생하고, `data_manager.py`가 해당 오류를 처리하여 기본 데이터로 복구합니다.

## 9. 안전한 프로그램 종료

프로그램 실행 중 다음 상황도 처리합니다.

- `Ctrl+C` → `KeyboardInterrupt`
- EOF → `EOFError`

```python
except (KeyboardInterrupt, EOFError):
    self.safe_exit()
```

예외가 발생하면 현재 상태를 저장한 뒤 반복문을 종료하여 프로그램이 갑자기 중단되지 않도록 했습니다.

## 10. Git / GitHub 실습

프로젝트는 Git을 이용해 기능별 변경 이력을 관리했습니다.

주요 명령어:

```bash
git init
git status
git add .
git commit -m "commit message"
git push
git pull
git clone
```

### 브랜치 생성

```bash
git switch -c feature/play-quiz
```

### main 브랜치로 병합

```bash
git switch main
git merge --no-ff feature/play-quiz
```

병합 기록 확인:

```bash
git log --oneline --graph --all --decorate
```

## 11. Clone / Pull 실습

원격 GitHub 저장소를 별도의 디렉토리에 복제합니다.

```bash
git clone https://github.com/<USER_NAME>/<REPOSITORY_NAME>.git
```

복제한 저장소에서 파일을 수정하고 `push`한 뒤, 기존 프로젝트에서 다음 명령으로 변경 내용을 가져옵니다.

```bash
git pull origin main
```

## 12. 실행 결과

아래 스크린샷을 `docs/screenshots/` 폴더에 저장합니다.

### 메뉴 화면

![메뉴 화면](https://github.com/aromadsh/codyssey_e1-2/blob/main/docs/screenshots/01_menu.png)

### 입력 오류 처리

![입력 오류 처리](https://github.com/aromadsh/codyssey_e1-2/blob/main/docs/screenshots/02_input_error.png)

### 퀴즈 실행 및 정답 판정

![퀴즈 실행 결과](https://github.com/aromadsh/codyssey_e1-2/blob/main/docs/screenshots/03_play_result.png)

### 퀴즈 추가

![퀴즈 추가](https://github.com/aromadsh/codyssey_e1-2/blob/main/docs/screenshots/04_add_quiz.png)

### 재실행 후 데이터 유지

![데이터 유지](https://github.com/aromadsh/codyssey_e1-2/blob/main/docs/screenshots/05_persistence.png)

### Ctrl+C / EOF 안전 종료

![안전 종료](https://github.com/aromadsh/codyssey_e1-2/blob/main/docs/screenshots/06_safe_exit.png)

### 손상된 JSON 데이터 복구

![JSON 복구](https://github.com/aromadsh/codyssey_e1-2/blob/main/docs/screenshots/07_json_recovery.png)

### Git 브랜치 및 병합 기록

![Git 로그](https://github.com/aromadsh/codyssey_e1-2/blob/main/docs/screenshots/08_git_log.png)

### Git Clone 실습

![Git Clone](https://github.com/aromadsh/codyssey_e1-2/blob/main/docs/screenshots/09_clone.png)

### Git Pull 실습

![Git Pull](https://github.com/aromadsh/codyssey_e1-2/blob/main/docs/screenshots/10_pull.png)

## 13. 실행 방법 요약

```bash
git clone https://github.com/<USER_NAME>/<REPOSITORY_NAME>.git
cd codyssey_e1-2
python3 --version
python3 main.py
```

## 14. 주요 구현 내용 요약

- Python 3.10 이상
- Python 표준 라이브러리만 사용
- 클래스 기반 퀴즈 데이터 관리
- 기본 퀴즈 5개 이상 제공
- 퀴즈 풀기 / 추가 / 목록 / 점수 확인
- 정답 및 오답 판정
- 사용자 입력 검증
- JSON 파일을 이용한 데이터 영구 저장
- 최고 점수 저장
- 잘못된 JSON 데이터 검증 및 복구
- `try-except` 예외 처리
- `Ctrl+C`, EOF 안전 종료
- Git 기능별 커밋
- Git 브랜치 생성 및 병합
- GitHub push
- clone / pull 실습
