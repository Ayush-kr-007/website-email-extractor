import pandas as pd
import requests
import re
from bs4 import BeautifulSoup
from tqdm import tqdm
from urllib.parse import urljoin

EMAIL_REGEX = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"


def clean_emails(emails):
    return sorted(
        {
            email.strip()
            for email in emails
            if ".jpg" not in email.lower()
            and ".jpeg" not in email.lower()
            and ".png" not in email.lower()
            and ".svg" not in email.lower()
            and "youtube" not in email.lower()
        }
    )


def find_emails(url):

    if pd.isna(url):
        return ""

    if not isinstance(url, str):
        return ""

    if not url.startswith(("http://", "https://")):
        return ""

    emails = set()

    try:

        print(f"\nFetching: {url}")

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/125.0 Safari/537.36"
            )
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        text = response.text

        emails.update(
            re.findall(EMAIL_REGEX, text)
        )

        soup = BeautifulSoup(
            text,
            "html.parser"
        )

        # Look for contact/about/team pages
        for link in soup.find_all("a", href=True):

            href = link["href"]

            if any(
                keyword in href.lower()
                for keyword in [
                    "contact",
                    "about",
                    "team",
                    "career",
                    "careers"
                ]
            ):

                page_url = urljoin(
                    url,
                    href
                )

                try:

                    page = requests.get(
                        page_url,
                        headers=headers,
                        timeout=10
                    )

                    emails.update(
                        re.findall(
                            EMAIL_REGEX,
                            page.text
                        )
                    )

                except Exception:
                    pass

        emails = clean_emails(emails)

        print(
            f"Found {len(emails)} email(s)"
        )

        return ", ".join(emails)

    except Exception as e:

        print(
            f"Failed: {url}"
        )

        print(e)

        return ""


# ==========================
# LOAD DATA
# ==========================

print("Loading Excel...")

df = pd.read_excel(
    r"Real Estate Agencies (1).xlsx"
)

df.columns = df.columns.str.strip()

print("\nColumns Found:")
print(df.columns.tolist())

required_columns = [
    "name",
    "address",
    "phone no",
    "website"
]

for col in required_columns:
    if col not in df.columns:
        raise Exception(
            f"Column not found: {col}"
        )

# Remove bad rows
df = df.dropna(
    subset=["website"]
)

# Remove duplicate websites
df = df.drop_duplicates(
    subset=["website"]
)

print(
    f"\nTotal websites to scrape: {len(df)}"
)

# ==========================
# SCRAPE EMAILS
# ==========================

emails = []

for idx, website in enumerate(
    tqdm(
        df["website"],
        desc="Scraping Websites"
    )
):

    emails.append(
        find_emails(website)
    )

    # Backup every 20 rows
    if (idx + 1) % 20 == 0:

        temp_df = df.iloc[: len(emails)].copy()

        temp_df["email"] = emails

        temp_df.to_csv(
            "backup.csv",
            index=False
        )

        print(
            f"\nBackup saved at row {idx+1}"
        )

# ==========================
# SAVE RESULTS
# ==========================

df["email"] = emails

df = df[
    [
        "name",
        "address",
        "phone no",
        "website",
        "email"
    ]
]

df.to_csv(
    "cleaned_data.csv",
    index=False
)

print(
    "\nDone!"
)

print(
    "Output saved as cleaned_hospitals.csv"
)