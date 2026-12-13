"""Write the AI coworker one-liner entry for the make.fun bounty."""

import os

TEXT = 'Our AI coworker never sleeps, but at standup it still reports: "Blocked by humans since yesterday."'


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
