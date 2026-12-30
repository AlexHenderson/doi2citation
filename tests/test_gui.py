import time
import tkinter as tk
from unittest.mock import Mock

import pytest

from doi2citation import gui


@pytest.fixture(scope="module")
def root():
    try:
        root = tk.Tk()
    except tk.TclError as error:
        if "no display name" in str(error) or "couldn't connect to display" in str(error):
            pytest.skip(f"Tk display unavailable: {error}")
        raise
    root.withdraw()
    yield root
    root.destroy()


@pytest.fixture
def app(root):
    yield gui.CitationGUI(root)
    for widget in root.winfo_children():
        widget.destroy()


@pytest.mark.parametrize(
    "result",
    ["A citation\nhttps://doi.org/10.1234/example", "Error retrieving DOI: unavailable"],
)
def test_submit_displays_result(app, monkeypatch, result):
    lookup = Mock(return_value=result)
    monkeypatch.setattr(gui, "main", lookup)
    app.doi.set("  10.1234/example  ")

    app.submit_button.invoke()
    deadline = time.monotonic() + 2
    while app.submit_button.instate(["disabled"]) and time.monotonic() < deadline:
        app.root.update()
        time.sleep(0.01)

    lookup.assert_called_once_with("10.1234/example")
    assert app.response.get("1.0", "end-1c") == lookup.return_value
    assert not app.submit_button.instate(["disabled"])


def test_empty_doi_is_reported_without_lookup(app, monkeypatch):
    lookup = Mock()
    monkeypatch.setattr(gui, "main", lookup)
    app.doi.set("  ")

    app.submit_button.invoke()

    lookup.assert_not_called()
    assert app.response.get("1.0", "end-1c") == "Enter a DOI."
