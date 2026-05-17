# LabEx Project Scraper

A web scraper that collects all project titles from [LabEx](https://labex.io) by category and generates a structured study schedule with a Google Calendar-compatible `.ics` file.

---

## What It Does

- Logs into LabEx automatically using your credentials
- Scrapes all project titles across multiple categories (Python, Data Science, MySQL, Linux)
- Saves each category to its own `.txt` file
- Generates a master list that removes cross-category duplicates
- Produces a day-by-day study schedule as an `.ics` file for Google Calendar or Outlook

---

## Requirements

- Python 3.11+
- Google Chrome installed

---

## Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/labex-scraper.git
cd labex-scraper
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install selenium webdriver-manager beautifulsoup4 python-dotenv
```

4. Create a `.env` file in the project root (see `.env.example`):
```
EMAIL=your_labex_email
PASSWORD=your_labex_password
```

---

## Usage

```bash
python scraper.py
```

A Chrome window will open and log into LabEx automatically. If a bot verification appears, manually check the box within 15 seconds.

### Output Files

| File | Description |
|---|---|
| `python_projects.txt` | All Python project titles |
| `data-science_projects.txt` | All Data Science project titles |
| `mysql_projects.txt` | All MySQL project titles |
| `linux_projects.txt` | All Linux project titles |
| `all_projects.txt` | All projects organized by category with duplicates noted |
| `labex_schedule.ics` | Study schedule importable into Google Calendar or Outlook |

> If a file already exists, the scraper loads from it instead of re-scraping. Delete the file to force a fresh scrape.

---

## Importing the Schedule to Google Calendar

1. Go to [Google Calendar](https://calendar.google.com)
2. Click the gear icon → **Settings**
3. Click **Import & Export** → **Import**
4. Upload `labex_schedule.ics`

Each day will appear as a 4:00 PM event listing that day's projects across all active categories.

---

## Project Structure

```
labex-scraper/
├── scraper.py           # Main scraper script
├── .env                 # Your credentials (never commit this)
├── .env.example         # Template for environment variables
├── .gitignore           # Excludes .env, .venv, output files
└── README.md
```

---

## Notes

- This scraper is for personal use only to organize your own purchased LabEx content
- Linux projects are scraped but excluded from the schedule by default — easy to add back later
- The schedule starts May 17, 2026 and runs for 85 days (one project per category per day)