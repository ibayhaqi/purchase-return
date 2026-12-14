import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("main", ROOT / "main.py")
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)

EXPECTED = (
    "I'd return the $3,400 wedding photographer: 612 perfect photos I "
    "can't bear to open, of a marriage that lasted 11 months, and a $142 "
    "monthly installment the bank still takes on schedule — it's now the "
    "only one celebrating our anniversary."
)


def test_exact_text():
    assert main.ENTRY == EXPECTED


def test_gate_1_to_280_chars_including_newline():
    assert 1 <= len(main.ENTRY) <= 280
    assert len(main.ENTRY) + 1 <= 280  # trailing newline written to file
    assert main.ENTRY.strip()


def test_beats_present():
    # Named stake + concrete money flow + systemic consequence.
    for beat in ("$3,400", "612", "11 months", "$142", "bank", "anniversary"):
        assert beat in main.ENTRY


def test_program_writes_entry_txt(tmp_path):
    out = tmp_path / "entry.txt"
    subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py"), str(out)],
        check=True,
    )
    text = out.read_text(encoding="utf-8")
    assert text == EXPECTED + "\n"
    assert 1 <= len(text) <= 280
