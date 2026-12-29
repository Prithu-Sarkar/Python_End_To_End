from pathlib import Path

import pytest


def save_names(path: Path, names: list[str]) -> None:
    path.write_text("\n".join(names), encoding="utf-8")


def load_names(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


@pytest.mark.parametrize("names", [["Asha", "Ravi"], []])
def test_round_trip(tmp_path, names):
    path = tmp_path / "names.txt"
    save_names(path, names)
    assert load_names(path) == names
