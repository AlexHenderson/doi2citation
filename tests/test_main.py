from unittest.mock import Mock

import pytest

from doi2citation import doi2citation, main


def test_explicit_doi(monkeypatch, capsys):
    get_text = Mock(return_value="Citation")
    monkeypatch.setattr(doi2citation, "get_citation", get_text)

    main("10.1234/example")

    get_text.assert_called_once_with("10.1234/example")
    assert capsys.readouterr().out == "Citation\n"


def test_command_line_doi(monkeypatch, capsys):
    get_text = Mock(return_value="Citation")
    monkeypatch.setattr(doi2citation, "get_citation", get_text)
    monkeypatch.setattr("sys.argv", ["doi2citation", "https://doi.org/10.1234/example"])

    main()

    get_text.assert_called_once_with("https://doi.org/10.1234/example")
    assert capsys.readouterr().out == "Citation\n"


def test_command_line_requires_doi(monkeypatch):
    monkeypatch.setattr("sys.argv", ["doi2citation"])

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 2
