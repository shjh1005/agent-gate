# AGENTS.md

- 파일을 편집한 뒤 `uv run ruff check --fix`와 `uv run ruff format`을 실행한다.
- 끝내기 전 `uv run ruff check`와 `uv run ruff format --check`가 모두 통과해야 한다.
- `# noqa`를 붙이거나 Ruff 설정을 바꿔 규칙을 끄지 않는다. 코드를 고쳐서 통과시킨다.
