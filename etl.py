"""
etl.py — Banks Market Cap ETL Pipeline
Extracts, transforms, and loads data about the world's largest banks.
"""

import logging
import sqlite3
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from bs4 import BeautifulSoup

# ─────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────

URL = (
    "https://web.archive.org/web/20230908091635"
    "/https://en.wikipedia.org/wiki/List_of_largest_banks"
)
CSV_PATH = Path("exchange_rate.csv")
OUTPUT_CSV = Path("Largest_banks_data.csv")
DB_PATH = Path("Banks.db")
TABLE_NAME = "Largest_banks"
LOG_FILE = Path("etl.log")

# ─────────────────────────────────────────────
# Logging
# ─────────────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────
# Extract
# ─────────────────────────────────────────────

def extract(url: str = URL) -> pd.DataFrame:
    logger.info("Extracting data from: %s", url)

    tables = pd.read_html(url)

    # find correct table
    for t in tables:
        cols = [str(c).lower() for c in t.columns]
        if any("bank" in c for c in cols) and t.shape[1] >= 3:
            df = t.copy()
            break
    else:
        raise ValueError("Target banks table not found")

    df = df.iloc[:, :3]
    df.columns = ["Rank", "Bank name", "MC_USD_Billion"]

    df["MC_USD_Billion"] = (
        df["MC_USD_Billion"]
        .astype(str)
        .str.replace(r"[^\d.]", "", regex=True)
        .replace("", np.nan)
        .astype(float)
    )

    df.dropna(subset=["MC_USD_Billion"], inplace=True)
    df["Rank"] = range(1, len(df) + 1)

    logger.info("Extracted %d rows.", len(df))
    return df
# ─────────────────────────────────────────────
# Transform
# ─────────────────────────────────────────────

def transform(df: pd.DataFrame, csv_path: Path = CSV_PATH) -> pd.DataFrame:
    """
    Add GBP / EUR / INR market-cap columns using exchange rates from a CSV.

    Expected CSV columns: Currency, Rate
    """
    logger.info("Loading exchange rates from: %s", csv_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"Exchange rate file not found: {csv_path}")

    rates_df = pd.read_csv(csv_path)

    required_currencies = {"GBP", "EUR", "INR"}
    available = set(rates_df["Currency"].tolist())
    missing = required_currencies - available
    if missing:
        raise ValueError(f"Missing exchange rates for: {missing}")

    rates = dict(zip(rates_df["Currency"], rates_df["Rate"].astype(float)))

    for currency in ["GBP", "EUR", "INR"]:
        col = f"MC_{currency}_Billion"
        df[col] = np.round(df["MC_USD_Billion"] * rates[currency], 2)

    logger.info("Transformation complete. Columns: %s", list(df.columns))
    return df


# ─────────────────────────────────────────────
# Load
# ─────────────────────────────────────────────

def load_to_csv(df: pd.DataFrame, output_path: Path = OUTPUT_CSV) -> None:
    """Save the DataFrame to a CSV file."""
    df.to_csv(output_path, index=False)
    logger.info("Data saved to CSV: %s", output_path)


def load_to_db(
    df: pd.DataFrame,
    db_path: Path = DB_PATH,
    table_name: str = TABLE_NAME,
) -> None:
    """Persist the DataFrame to a SQLite database table."""
    with sqlite3.connect(db_path) as conn:
        df.to_sql(table_name, conn, if_exists="replace", index=False)
    logger.info("Data loaded to DB '%s', table '%s'.", db_path, table_name)


# ─────────────────────────────────────────────
# Query helpers
# ─────────────────────────────────────────────

def run_query(query: str, db_path: Path = DB_PATH) -> pd.DataFrame:
    """Execute a SELECT query and return results as a DataFrame."""
    with sqlite3.connect(db_path) as conn:
        return pd.read_sql_query(query, conn)


def sample_queries(db_path: Path = DB_PATH) -> None:
    """Run a set of illustrative queries and log the results."""
    queries = {
        "All banks": f"SELECT * FROM {TABLE_NAME}",
        "Average GBP market cap": f"SELECT ROUND(AVG(MC_GBP_Billion), 2) AS avg_gbp FROM {TABLE_NAME}",
        "Top 5 banks by USD cap": (
            f"SELECT \"Bank name\", MC_USD_Billion FROM {TABLE_NAME} ORDER BY MC_USD_Billion DESC LIMIT 5"
        ),
    }
    for label, sql in queries.items():
        result = run_query(sql, db_path)
        logger.info("\n--- %s ---\n%s", label, result.to_string(index=False))


# ─────────────────────────────────────────────
# Pipeline entry point
# ─────────────────────────────────────────────

def run_pipeline(
    url: str = URL,
    csv_path: Path = CSV_PATH,
    output_csv: Path = OUTPUT_CSV,
    db_path: Path = DB_PATH,
) -> pd.DataFrame:
    """
    Execute the full ETL pipeline and return the final DataFrame.
    Safe to call from both scripts and the Streamlit UI.
    """
    logger.info("═" * 50)
    logger.info("ETL pipeline started at %s", datetime.now().isoformat())

    df = extract(url)
    df = transform(df, csv_path)
    load_to_csv(df, output_csv)
    load_to_db(df, db_path)
    sample_queries(db_path)

    logger.info("ETL pipeline finished at %s", datetime.now().isoformat())
    logger.info("═" * 50)
    return df


# ─────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────

if __name__ == "__main__":
    run_pipeline()
