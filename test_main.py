import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent
OUT = Path("/output/entry.txt")

MAX9 = "My expense report still routes to my old manager, he approves it from our competitor."
MAX6 = "I returned from leave to find my desk sublet to a mannequin wearing my badge."


def run_main() -> bytes:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if OUT.exists():
        OUT.unlink()
    result = subprocess.run(
        [sys.executable, str(REPO / "main.py")],
        cwd=REPO,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    return OUT.read_bytes()


def test_gate_exactly_one_sentence():
    raw = run_main()
    text = raw.decode("utf-8")  # strict UTF-8
    assert 1 <= len(text) <= 199, len(text)
    assert len(text) == 61, len(text)  # measured final line length, under the 199 gate
    assert set(raw) <= set(range(128)), "entry must be plain ASCII/UTF-8"
    stripped = text.strip()
    assert stripped, "entry must not be only whitespace"
    assert "\n" not in stripped and "\r" not in stripped
    assert stripped.endswith(".")
    assert len(re.findall(r"[.!?]", stripped)) == 1, stripped
    # Pivot word is last and nothing follows it (except the final period).
    assert stripped.split()[-1] == "dot.", stripped
    assert stripped[:-1].split()[-1] == "dot", stripped
    # Must differ from both prior counting texts.
    assert stripped != MAX9 and stripped != MAX6


def test_deterministic():
    first = run_main()
    second = run_main()
    assert first == second


if __name__ == "__main__":
    test_gate_exactly_one_sentence()
    print("gate ok:", OUT.read_text(encoding="utf-8").strip())
    test_deterministic()
    print("deterministic ok")
