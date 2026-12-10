"""Phone Dies at 1%: One-Line Joke Contest.

The joke: modern banking security assumes your phone is always alive,
so the one moment the bank urgently needs to verify you is exactly
when the battery gives up at 1%. The punchline flips the roles — the
account owner ends up looking like a thief robbing himself.
"""

import os

ENTRY = (
    "My bank sent the OTP just as my phone died at 1%, "
    "locking me out of my own money like I'd tried to rob myself."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
