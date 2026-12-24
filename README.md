# APP 2: Universal Internet Search, Crawler & Content Collector

Local-first, privacy-friendly workspace for searching the web, crawling sites, downloading content, organizing collections, and monitoring changes.

**Core principle**: This is a *collector and organizer*. It does **not** use AI to interpret, summarize, or explain results. AI is only used (if at all) to help set up the system.

## Architecture

```
User → Unified Launcher (this repo)
     → SearXNG          (private metasearch: web / images / videos / news / files)
     → Maxun            (visual no-code scraper & structured extraction)
     → WinHTTrack       (full offline site mirrors)
     → WebScrapBook     (browser extension for selective page capture)
     → changedetection.io (page change monitoring)
          ↓
   Local Collections folder
   (organized by topic / date / content type)
          ↓
   Everything + DocFetcher (or UFDAIE) for local search
```

All collected material lives under a single root you control (default: `C:\Users\YourName\Documents\Collections`).

## Recommended Stack

| Component          | Role                          | Type          | Notes |
|--------------------|-------------------------------|---------------|-------|
| SearXNG            | Private search                | Docker        | Categories: general, images, videos, news, files |
| Maxun              | Visual scrape / extract       | Docker        | Point-and-click robots; avoid AI mode |
| WinHTTrack         | Full site download            | Native GUI    | Respect robots.txt |
| WebScrapBook       | Selective page capture        | Browser ext.  | Chrome / Edge |
| changedetection.io | Change monitoring             | Docker        | Notifications |
| Everything         | Instant filename search       | Native        | |
| DocFetcher         | Full-text content search      | Native        | Index the Collections folder |

## Quick Start

### Prerequisites
- Windows 11 (or 10) with Docker Desktop running
- Python 3.10+
- 16+ GB RAM recommended (Maxun is the heaviest)

### 1. Clone and set up the launcher
```bash
git clone https://github.com/PAULMICKY9064/app2-universal-internet-collector.git
cd app2-universal-internet-collector
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Start the supporting services (SearXNG + changedetection)
```bash
docker compose up -d
```
- SearXNG: http://127.0.0.1:8080
- changedetection.io: http://127.0.0.1:5000

### 3. Run the unified launcher
```bash
python app/launcher.py
```
Open http://127.0.0.1:5001

### 4. Install the remaining tools
- **WinHTTrack**: https://www.httrack.com/
- **WebScrapBook**: Chrome/Edge Web Store
- **Maxun**: Follow https://docs.maxun.dev/installation/docker (use a different backend port if 8080 is taken)
- **Everything**: https://www.voidtools.com/
- **DocFetcher**: https://docfetcher.sourceforge.io/

## Folder Structure (recommended)

```
C:\Users\YourName\Documents\Collections\
├── 00-Inbox\
├── Topics\
│   └── TopicName\
│       └── YYYY-MM-DD\
│           ├── web\
│           ├── pdfs\
│           ├── images\
│           ├── videos\
│           └── data\
├── Monitors\
└── Exports\
```

Use the helper script:
```powershell
.\scripts\create_folders.ps1 -Root "C:\Users\YourName\Documents\Collections" -Topic "ExampleTopic"
```

## Legal & Ethical Notes
- Respect robots.txt, site terms of service, copyright, and rate limits.
- Do not bypass logins, paywalls, or access private/restricted content.
- This is a personal research and collection tool.

## Next Steps
1. Point DocFetcher / Everything at your Collections folder.
2. Build your first Maxun robot for a structured extraction task.
3. Add webhook integration from changedetection.io to the launcher.
4. Connect the Collections folder to UFDAIE (APP 3) for deeper asset intelligence.

## License
MIT (see LICENSE)
