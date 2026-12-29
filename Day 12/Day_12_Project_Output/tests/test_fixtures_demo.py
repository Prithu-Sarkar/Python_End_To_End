from src.stats_utils import average


def test_average_of_scores(scores):
    assert average(scores) == 80


def test_fixture_is_fresh(scores):
    scores.append(1000)            # changes only this test's copy
    assert len(scores) == 4


def test_tmp_path(tmp_path):
    file = tmp_path / "data.txt"
    file.write_text("10\n20\n")
    numbers = [int(line) for line in file.read_text().splitlines()]
    assert average(numbers) == 15


def test_capsys(capsys):
    print("training done")
    assert capsys.readouterr().out == "training done\n"
