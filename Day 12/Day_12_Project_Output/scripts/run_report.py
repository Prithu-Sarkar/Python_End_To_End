import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.pipeline import report_from_file

print(report_from_file(Path(sys.argv[1])))
