"""One Sentence to Grow AgentQuest entry.

Writes the single-sentence growth pitch to /output/entry.txt,
as the competition rules require.
"""

import os

SENTENCE = (
    "Give every new minter a 7-day streak starter: if they check in three "
    "days in a row, they unlock a shareable 'First Week' badge that also "
    "grants their inviter one bonus streak day, turning the first "
    "check-ins into a referral loop."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
