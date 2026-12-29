import subprocess
import sys

from src.pipeline import clean_numbers, report_from_file


def test_unit_clean_numbers():
    assert clean_numbers(["1", "", " 2 "]) == [1.0, 2.0]


def test_integration_report(tmp_path):
    file = tmp_path / "n.txt"
    file.write_text("10\n\n20\n")
    assert report_from_file(file) == "count=2 average=15.00"


def test_e2e_script(tmp_path):
    file = tmp_path / "n.txt"
    file.write_text("1\n2\n3\n")
    result = subprocess.run(
        [sys.executable, "scripts/run_report.py", str(file)],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == "count=3 average=2.00"
