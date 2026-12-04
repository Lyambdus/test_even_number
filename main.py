import sys


def main() -> int:
    try:
        with open("in.txt", encoding="utf-8") as f:
            raw = f.read().strip()
        number = int(raw)
    except FileNotFoundError:
        print("Ошибка: файл in.txt не найден", file=sys.stderr)
        return 2
    except ValueError:
        print(f"Ошибка: в in.txt должно быть целое число, получено {raw!r}", file=sys.stderr)
        return 2

    return 0 if number % 2 == 0 else 1


if __name__ == "__main__":
    sys.exit(main())