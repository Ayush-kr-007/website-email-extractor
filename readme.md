# Email Scraper from Website Dataset

## Overview

This project extracts publicly available email addresses from a list of company websites.

The scraper:

* Reads company data from an Excel file (`.xlsx`)
* Visits each website
* Searches the homepage for email addresses
* Crawls common pages such as:

  * Contact
  * About
  * Team
  * Careers
* Extracts email addresses using pattern matching
* Removes obvious false positives
* Exports results into a clean CSV file

---

## Input Format

The input file must be an Excel (`.xlsx`) file containing the following columns:

| Column Name | Required |
| ----------- | -------- |
| name        | Yes      |
| address     | Yes      |
| phone no    | Yes      |
| website     | Yes      |

Example:

| name            | address   | phone no   | website             |
| --------------- | --------- | ---------- | ------------------- |
| Example Company | Hyderabad | 9876543210 | https://example.com |

Column names are case-sensitive and must match exactly.

---

## Installation

Create and activate a Python virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install pandas requests beautifulsoup4 tqdm openpyxl
```

---

## Usage

Place the input Excel file in the project directory.

Update the filename in:

```python
pd.read_excel("your_file.xlsx")
```

Run the scraper:

```bash
python main.py
```

---

## Output

The scraper generates:

### backup.csv

Temporary progress file saved periodically during execution.

### cleaned_hospitals.csv

Final cleaned dataset containing:

| name | address | phone no | website | email |
| ---- | ------- | -------- | ------- | ----- |

Example:

| name            | website             | email                                       |
| --------------- | ------------------- | ------------------------------------------- |
| Example Company | https://example.com | [info@example.com](mailto:info@example.com) |

---

## Features

* Progress tracking with tqdm
* Automatic duplicate removal
* Invalid URL filtering
* Contact/About/Careers page discovery
* Backup generation during scraping
* Email deduplication
* Basic false-positive filtering

---

## Known Limitations

Some websites may not expose email addresses publicly.

The scraper may fail to extract emails when:

* Emails are hidden behind contact forms
* Content is rendered entirely with JavaScript
* Websites use anti-bot protections
* Emails are obfuscated intentionally

In such cases, browser-based scraping tools (e.g. Playwright) may provide better results.

---

## Disclaimer

This tool only extracts information that is publicly available on websites. Users are responsible for ensuring that any use of collected data complies with applicable laws, website terms, and privacy requirements.
