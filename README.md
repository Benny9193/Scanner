# Scanner

Scanner is a Python web scraper with a Flask web interface, a command-line tool, and a Python API. It extracts page titles, descriptions, headings, links, images, and a text preview, with optional CSS selector matching.

## Windows app

Download the latest `Scanner-Windows-x64` artifact from the repository's **Actions** tab after the Windows build completes. Extract the ZIP and run `Scanner.exe`. The app opens its local web interface in your browser at `http://127.0.0.1:5000`.

The executable runs locally; it does not install a Windows service. Keep its console hidden/windowed process running while using the interface. Close the app from Task Manager when finished.

## Run from source

Requires Python 3.10 or newer.

```bash
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`. JSON API:

```
GET /api/scrape?url=https://example.com&selector=h1
```

## Build the Windows executable locally

On Windows, run:

```powershell
python -m pip install -r requirements.txt
python -m pip install pyinstaller
pyinstaller --noconfirm --clean --onefile --windowed --name Scanner --add-data "templates;templates" app.py
```

The executable will be at `dist/Scanner.exe`. GitHub Actions also builds this executable on pushes to `main` and can be started manually from the **Actions** tab. It publishes a downloadable artifact named `Scanner-Windows-x64`.

## CLI

```bash
# JSON to stdout
python -m scraper.cli https://example.com

# Target specific elements
python -m scraper.cli https://example.com -s "article h2"

# CSV summary for multiple URLs
python -m scraper.cli https://a.com https://b.com -f csv -o out.csv
```

## Python API

```python
from scraper import Scraper

result = Scraper().scrape("https://example.com", selector="h1")
print(result.title, result.matches)
```

## Project layout

```
app.py                          # Flask web UI and JSON API
scraper/core.py                 # Scraper and result model
scraper/cli.py                  # CLI
templates/index.html            # Web interface
.github/workflows/build-windows.yml
```
