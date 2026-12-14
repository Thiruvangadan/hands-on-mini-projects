"""Print a summary of the current release data."""

from pathlib import Path


DATA = Path("current/data.txt")


def main() -> int:
    if not DATA.exists():
        print("current/data.txt not found")
        print("create the link first: ln -s releases/v1 current")
        return 1

    values = [float(line) for line in DATA.read_text().splitlines() if line.strip()]
    print("release:", DATA.resolve().parent.name)
    print("rows:", len(values))
    print("sum:", round(sum(values), 2))
    print("average:", round(sum(values) / len(values), 2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
