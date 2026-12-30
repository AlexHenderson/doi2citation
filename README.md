# doi2citation

A Python project for converting DOI identifiers to citation information using CrossRef API.

## Project Setup

This project is managed with **uv** and uses Python 3.11+.

### Dependencies

- **crossref-commons**: For DOI and CrossRef API integration
- **jupyter**: For interactive notebook support (JupyterLab, Jupyter Notebook)
- **ipykernel**: For Jupyter kernel support
- **ipywidgets**: For interactive widgets in notebooks

### Virtual Environment

The virtual environment is located in `.venv/` and is managed by uv.

To activate the virtual environment:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### Running Jupyter

To start the Jupyter notebook server:

```bash
jupyter notebook
```

Or to use JupyterLab:

```bash
jupyter lab
```

### Installing/Managing Packages

To add a new package:

```bash
uv add package_name
```

To install all dependencies:

```bash
uv sync
```

### Project Structure

```
├── src/
│   └── doi2citation/
│       └── __init__.py
├── .venv/              # Virtual environment (managed by uv)
├── pyproject.toml      # Project configuration
├── uv.lock            # Locked dependency versions
└── README.md          # This file
```

## Usage

Launch the desktop GUI with:

```bash
doi2citation-gui
```

Enter a DOI and select **Generate citation**. The result appears in the citation field.
The GUI requires Tkinter, which is included with most Python installations.
Select **About** (or press F1) to view application and license information.

### Standalone Windows executable

On Windows, build a single-file executable with:

```powershell
uv sync
New-Item -ItemType Directory -Force build
uv run pyinstaller --noconfirm --onefile --windowed --name doi2citation-gui --specpath build --copy-metadata doi2citation --add-data "..\LICENSE;." scripts\gui_launcher.py
```

The executable is created at `dist\doi2citation-gui.exe`. It does not require
Python to be installed, but DOI lookups require an internet connection.

### Command line

Pass a DOI or DOI URL on the command line:

```bash
doi2citation "https://doi.org/10.1002/sia.5065"
```

Or call `main` from Python:

```python
from doi2citation import main

main("https://doi.org/10.1002/sia.5065")
```

### Tests

Run the test suite with `uv run pytest`.
