"""The Monday morning commit message: why production broke."""

import os

PREFIX = "fix:"
BODY = (
    "Monday merged itself into production before the tests woke up; "
    "rolling back Monday requires a calendar change"
)


def commit_message():
    # reads like a real commit: scope, cause, and why it cannot be reverted
    return PREFIX + " " + BODY


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(commit_message() + "\n")


if __name__ == "__main__":
    main()
