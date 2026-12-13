
import pandas as pd
from urllib.parse import urlparse, parse_qs
from collections import Counter


# Load browser history from CSV
def load_history(filename="history.csv"):
    try:
        data = pd.read_csv(filename)

        required_columns = ["url", "title", "timestamp"]

        for column in required_columns:
            if column not in data.columns:
                raise ValueError(f"Missing column: {column}")

        data["timestamp"] = pd.to_datetime(
            data["timestamp"], errors="coerce"
        )

        data = data.dropna(subset=["timestamp"])

        print("Browser history loaded successfully!")
        return data

    except FileNotFoundError:
        print("Error: History file not found!")
        return pd.DataFrame()

    except Exception as error:
        print("Error loading history:", error)
        return pd.DataFrame()


# Extract website domain from URL
def extract_domain(url):
    try:
        domain = urlparse(str(url)).hostname

        if domain:
            return domain.lower().removeprefix("www.")

        return "Unknown"

    except Exception:
        return "Unknown"


# Extract search terms from supported search URLs
def extract_search_term(url):
    try:
        query = parse_qs(urlparse(str(url)).query)

        for key in ["q", "query", "search_query"]:
            if key in query:
                return query[key][0].replace("+", " ")

        return "No search term"

    except Exception:
        return "No search term"


# Add domain and search term columns
def prepare_history(data):
    if data.empty:
        return data

    data = data.copy()

    data["domain"] = data["url"].apply(extract_domain)
    data["search_term"] = data["url"].apply(extract_search_term)

    return data


# Search history using a keyword
def search_keyword(data, keyword):
    if data.empty:
        return data

    mask = (
        data["url"].astype(str).str.contains(
            keyword, case=False, na=False
        )
        |
        data["title"].astype(str).str.contains(
            keyword, case=False, na=False
        )
        |
        data["search_term"].astype(str).str.contains(
            keyword, case=False, na=False
        )
    )

    return data[mask]


# Filter history by date range
def search_date_range(data, start_date, end_date):
    if data.empty:
        return data

    start = pd.to_datetime(start_date)
    end = pd.to_datetime(end_date) + pd.Timedelta(days=1)

    return data[
        (data["timestamp"] >= start)
        & (data["timestamp"] < end)
    ]


# Count most visited websites
def get_top_sites(data):
    if data.empty:
        return Counter()

    return Counter(data["domain"]).most_common()


# Analyse visits by hour
def visits_by_hour(data):
    if data.empty:
        return pd.Series(dtype="int64")

    return data["timestamp"].dt.hour.value_counts().sort_index()


# Analyse visits by day
def visits_by_day(data):
    if data.empty:
        return pd.Series(dtype="int64")

    return data["timestamp"].dt.date.value_counts().sort_index()
