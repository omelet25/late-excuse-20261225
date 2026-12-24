"""Write one one-line excuse for being late to work to /output/entry.txt."""

EXCUSE = (
    "Sorry I'm late — an office chair race I never entered drafted me as "
    "finish-line judge, and the loser demanded a recount."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
