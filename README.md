# 🏦 Global Banks Market Cap — ETL Pipeline & Dashboard

An end-to-end **Extract → Transform → Load** project that scrapes, converts, stores, and visualises the market capitalisation of the world's 10 largest banks.

---

## Project Structure

```
banks_project/
├── etl.py               # Core ETL pipeline (extract, transform, load, query)
├── app.py               # Streamlit dashboard UI
├── requirements.txt     # Python dependencies
├── exchange_rate.csv    # Currency conversion rates (you provide this)
├── Largest_banks_data.csv   # Output CSV  (auto-generated)
├── Banks.db             # SQLite database (auto-generated)
└── etl.log              # Timestamped run log (auto-generated)
```

---

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Prepare the exchange rate file

Create `exchange_rate.csv` in the project root:

```csv
Currency,Rate
GBP,0.7928
EUR,0.9302
INR,82.95
```

### 3. Run the ETL pipeline (CLI)

```bash
python etl.py
```

This will:
- Scrape the largest-banks table from Wikipedia (via the Wayback Machine)
- Convert market caps to GBP, EUR, and INR
- Save `Largest_banks_data.csv` and `Banks.db`
- Print sample query results to the terminal

### 4. Launch the Streamlit dashboard

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## Features

| Feature | Where |
|---|---|
| Full ETL pipeline | `etl.py` → `run_pipeline()` |
| Step-by-step ETL controls | Sidebar in `app.py` |
| Interactive data table with search & filter | Dashboard main panel |
| Bar chart, Treemap, multi-currency comparison | Chart tabs |
| Custom SQL explorer | Dashboard bottom panel |
| CSV download | Dashboard bottom panel |
| Timestamped logging | `etl.log` |

---

## API Reference (`etl.py`)

```python
from etl import extract, transform, load_to_csv, load_to_db, run_query, run_pipeline

df = extract()                    # Scrape the web page
df = transform(df)                # Add currency columns
load_to_csv(df, "output.csv")     # Save to CSV
load_to_db(df, "Banks.db")        # Save to SQLite
results = run_query("SELECT * FROM Largest_banks LIMIT 3")
df = run_pipeline()               # Run all steps at once
```

---

## Data Insights

See `report.md` for a full analysis of the dataset, including:
- Top 5 banks by market cap
- Average market cap across currencies
- Concentration and distribution observations

---

## License

MIT
