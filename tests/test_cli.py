import pytest

from mysecond.cli import main


def test_no_arguments_shows_help(capsys):
    assert main([]) == 0
    assert "mysecond" in capsys.readouterr().out


def test_version(capsys):
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert "0.1.0" in capsys.readouterr().out
