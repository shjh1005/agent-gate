# Ruff 관문 한 바퀴 기록

## AI 지시

Claude Code(Opus 5, 유료 구독), hook은 `.claude/settings.json`에 연결. 지시문: `greet.py 하나를 만들어 줘. uv run greet.py Hee 는 Hello, Hee! 를 출력하고, 이름 인수가 없으면 Hello, world! 를 출력한다.`

## Ruff 관문 기록

편집 후 hook과 커밋 때 pre-commit이 실행됐고 잡힌 위반은 없었다.

```text
$ ./scripts/ruff_gate.sh
exit 0
ruff check...............................................................Passed
ruff format..............................................................Passed
```

## 사람 검수 코멘트

공백뿐인 이름에서 아래처럼 이름 자리가 비었다. 공백뿐일 때도 `world`를 쓰도록 요청했다.

```text
$ uv run greet.py " " -> Hello,  !
```

## 재작성 뒤 확인

```text
$ uv run greet.py Hee -> Hello, Hee!
$ uv run greet.py -> Hello, world!
$ uv run greet.py " " -> Hello, world!
$ uv run --locked ruff format --check
3 files already formatted
```
