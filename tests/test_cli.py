import pytest

from example_package import __version__
from example_package.cli import main


def test_command(capsys):
    main(["Ada"])
    assert capsys.readouterr().out == "Hello, Ada!\n"


def test_version(capsys):
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert capsys.readouterr().out.split()[-1] == __version__


def test_blank_name_reports_usage_error(capsys):
    with pytest.raises(SystemExit) as exit_info:
        main([" "])
    assert exit_info.value.code == 2
    assert "non-empty" in capsys.readouterr().err
