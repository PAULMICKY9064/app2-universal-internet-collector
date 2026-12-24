"""
APP 2 Unified Launcher
Simple local web dashboard that links to the collector tools
and helps organize the Collections folder.
"""
from flask import Flask, render_template_string, request, redirect, url_for
import os
from pathlib import Path
from datetime import datetime

app = Flask(__name__)

# Default collection root (user should edit this)
COLLECTION_ROOT = Path(os.environ.get("COLLECTION_ROOT", r"C:\Users\YourName\Documents\Collections"))

TOOLS = [
    {"name": "SearXNG Search", "url": "http://127.0.0.1:8080", "desc": "Private metasearch (web, images, videos, news, files)"},
    {"name": "Maxun", "url": "http://localhost:5173", "desc": "Visual scraper & structured extraction"},
    {"name": "changedetection.io", "url": "http://127.0.0.1:5000", "desc": "Watch pages for changes"},
    {"name": "WinHTTrack", "url": "#", "desc": "Full offline site mirror (launch from Start menu)"},
    {"name": "WebScrapBook", "url": "#", "desc": "Browser extension for selective page capture"},
]

HTML = """
<!DOCTYPE html>
<html>
<head>
  <title>APP 2 – Internet Collector</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; }
    h1 { color: #1a365d; }
    .card { border: 1px solid #e2e8f0; border-radius: 8px; padding: 1rem; margin: 1rem 0; background: #f8fafc; }
    a.btn { display: inline-block; background: #2563eb; color: white; padding: 0.5rem 1rem; text-decoration: none; border-radius: 4px; margin-top: 0.5rem; }
    form { margin-top: 1rem; }
    input, button { padding: 0.4rem; margin: 0.2rem; }
  </style>
</head>
<body>
  <h1>APP 2: Universal Internet Collector</h1>
  <p>Local-first search, crawl, download, organize, and monitor.</p>

  <h2>Tools</h2>
  {% for t in tools %}
  <div class="card">
    <strong>{{ t.name }}</strong><br>
    {{ t.desc }}<br>
    {% if t.url != "#" %}
      <a class="btn" href="{{ t.url }}" target="_blank">Open</a>
    {% else %}
      <em>Launch from Windows Start menu / browser extension</em>
    {% endif %}
  </div>
  {% endfor %}

  <h2>Create Topic Folder</h2>
  <form method="post" action="/create">
    <input name="topic" placeholder="Topic name" required>
    <button type="submit">Create today's folder structure</button>
  </form>
  {% if message %}<p style="color:green">{{ message }}</p>{% endif %}

  <h2>Collection Root</h2>
  <p><code>{{ root }}</code></p>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, tools=TOOLS, root=str(COLLECTION_ROOT), message=request.args.get("msg"))

@app.route("/create", methods=["POST"])
def create_folder():
    topic = request.form.get("topic", "").strip()
    if not topic:
        return redirect(url_for("index", msg="Topic name required"))

    date_str = datetime.now().strftime("%Y-%m-%d")
    base = COLLECTION_ROOT / "Topics" / topic / date_str
    for sub in ["web", "pdfs", "images", "videos", "data", "notes"]:
        (base / sub).mkdir(parents=True, exist_ok=True)

    return redirect(url_for("index", msg=f"Created {base}"))

if __name__ == "__main__":
    COLLECTION_ROOT.mkdir(parents=True, exist_ok=True)
    print(f"Collection root: {COLLECTION_ROOT}")
    print("Launcher running at http://127.0.0.1:5001")
    app.run(host="127.0.0.1", port=5001, debug=True)
