from unittest.mock import Mock

import pytest

from doi2citation import cli, doi2citation, main


def test_explicit_doi(monkeypatch, capsys):
    get_text = Mock(return_value="Citation")
    monkeypatch.setattr(doi2citation, "get_citation", get_text)

    result = main("10.1234/example")

    get_text.assert_called_once_with("10.1234/example")
    assert result == "Citation"
    assert capsys.readouterr().out == "Citation\n"


def test_command_line_doi(monkeypatch, capsys):
    get_text = Mock(return_value="Citation")
    monkeypatch.setattr(doi2citation, "get_citation", get_text)
    monkeypatch.setattr("sys.argv", ["doi2citation", "https://doi.org/10.1234/example"])

    main()

    get_text.assert_called_once_with("https://doi.org/10.1234/example")
    assert capsys.readouterr().out == "Citation\n"


def test_console_entry_point_does_not_return_citation(monkeypatch, capsys):
    monkeypatch.setattr(doi2citation, "get_citation", Mock(return_value="Citation"))
    monkeypatch.setattr("sys.argv", ["doi2citation", "10.1234/example"])

    assert cli() is None
    assert capsys.readouterr().out == "Citation\n"


def test_command_line_requires_doi(monkeypatch):
    monkeypatch.setattr("sys.argv", ["doi2citation"])

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 2


def test_retrieval_error_is_returned_and_printed(monkeypatch, capsys):
    retrieval = Mock(side_effect=RuntimeError("service unavailable"))
    monkeypatch.setattr(doi2citation.retrieval, "get_publication_as_json", retrieval)

    result = main("10.1234/example")

    assert result == "Error retrieving DOI 10.1234/example: service unavailable"
    assert capsys.readouterr().out == result + "\n"
