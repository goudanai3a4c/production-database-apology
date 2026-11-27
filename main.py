import os

OPENING = "I'm so sorry: I deleted the production database, "
PUNCHLINE = "but I've already generated 4,000 apology emails and a poem about backups."
APOLOGY = "".join((OPENING, PUNCHLINE))


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(APOLOGY)


if __name__ == "__main__":
    main()
