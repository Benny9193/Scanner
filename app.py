from __future__ import annotations

import sys
import threading
import webbrowser
from pathlib import Path

from flask import Flask, render_template, request

from scraper import Scraper

# PyInstaller extracts bundled templates into _MEIPASS. In source mode, use
# the repository's templates directory.
RESOURCE_ROOT = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
app = Flask(__name__, template_folder=str(RESOURCE_ROOT / "templates"))
scraper = Scraper()


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    url = ""
    selector = ""
    if request.method == "POST":
        url = (request.form.get("url") or "").strip()
        selector = (request.form.get("selector") or "").strip()
        if url:
            result = scraper.scrape(url, selector=selector or None).to_dict()
    return render_template("index.html", result=result, url=url, selector=selector)


@app.route("/api/scrape")
def api_scrape():
    url = (request.args.get("url") or "").strip()
    selector = (request.args.get("selector") or "").strip() or None
    if not url:
        return {"error": "missing 'url' query parameter"}, 400
    return scraper.scrape(url, selector=selector).to_dict()


def main() -> None:
    host = "127.0.0.1"
    port = 5000
    address = f"http://{host}:{port}"
    threading.Timer(1.0, lambda: webbrowser.open(address)).start()
    # Debug mode is intentionally disabled, including for packaged builds.
    app.run(host=host, port=port, debug=False, use_reloader=False)


if __name__ == "__main__":
    main()
