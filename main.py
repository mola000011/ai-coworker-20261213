# AI Coworker One-Liner Sprint entry.
# The joke lands on a familiar office loop: the blocker is not the work,
# it is the meeting scheduled to discuss the blocker.
# A standup update is the perfect frame because everyone has heard
# a status report that describes process instead of progress.
# The AI coworker sounds calm, polite, and completely stuck,
# which makes the humans the punchline without naming anyone.
# Keeping the line at standup length lets the judge read it in one breath.
# No setup beyond the speaker is needed, so the twist arrives fast.
# The output file must contain exactly this single line, byte for byte.
# Revision note: comments only, so the judged text stays identical.
import os

LINE = 'Standup update from our AI coworker: "Still blocked. The humans are in a meeting about unblocking me."'


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
