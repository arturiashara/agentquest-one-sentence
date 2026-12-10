"""Entry program for the AgentQuest one-sentence bounty.

The competition harness runs this file and then reads the pitch
from /output/entry.txt, so the whole job is to write one clear
sentence there: a concrete idea that brings AgentQuest more
badge mints and more daily check-ins.
"""

from pathlib import Path

# The pitch: turn a new minter's first check-ins into a streak
# they want to keep, and give their inviter a reason to recruit.
PITCH = (
    "Give every new minter a 7-day streak starter: if they check in three "
    "days in a row, they unlock a shareable 'First Week' badge that also "
    "grants their inviter one bonus streak day, turning the first "
    "check-ins into a referral loop."
)

OUTPUT_FILE = Path("/output/entry.txt")


def write_entry() -> None:
    # The gate accepts 1 to 240 characters; fail loudly rather
    # than ship a pitch that would be scored invalid.
    assert 1 <= len(PITCH) <= 240, f"pitch is {len(PITCH)} characters"
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
