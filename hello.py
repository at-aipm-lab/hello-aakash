"""Minimal boilerplate: prints a greeting."""

NAME = "Aakash"


def greeting(name: str = NAME) -> str:
    return f"Hello world\n{name}"


def main() -> None:
    print(greeting())


if __name__ == "__main__":
    main()
