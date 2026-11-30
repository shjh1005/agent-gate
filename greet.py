"""첫 인수를 이름으로 받아 인사말을 출력한다."""

import sys


def greet(name: str) -> str:
    """``Hello, <name>!`` 형식의 인사말을 반환한다.

    앞뒤 공백을 지운 이름이 비면 ``world``를 쓴다.
    """
    return f"Hello, {name.strip() or 'world'}!"


def main() -> int:
    """첫 인수로 인사말을 출력하고 0을 반환한다."""
    print(greet(sys.argv[1] if len(sys.argv) > 1 else "world"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
