# YouTube Comment Analyzer

This project provides a Python script to download and analyze comments from YouTube videos using the YouTube Data API v3.

## Features
- Downloads all top-level comments from a YouTube video.
- Saves results to Excel (`comentarios.xlsx`).
- Exports author names and their comments.
- Easy to extend with filtering or text analysis.

## Requirements
- Python 3.10+
- Libraries:
  - google-api-python-client
  - pandas
  - openpyxl

Install them via:
```bash
pip install google-api-python-client pandas openpyxl
Usage
Get a YouTube API key from Google Cloud Console.

Edit the script comentarios.py and add your API_KEY and VIDEO_ID.

Run:

bash
Code kopieren
python comentarios.py
The results will be saved into comentarios.xlsx.

yaml
Code kopieren

---
