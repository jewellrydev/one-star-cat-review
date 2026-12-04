import os

LINE = "One star: eight Zoom calls, zero treats; he moved my cardboard box for a ring light. The box was load-bearing."


def main():
    # One line only, at most 130 characters, written exactly as-is.
    assert 1 <= len(LINE) <= 130
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
