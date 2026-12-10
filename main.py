from pathlib import Path

# SPDX-License-Identifier: MIT
# ponytail: one fixed line, graded exactly as written; no generator needed.
# Revised: kept the Slack presence-dot pivot, tightened the setup wording.
LINE = "Slack showed me active all night, my manager promoted my dot."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
