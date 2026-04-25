#  Global Banks Market Capitalization ETL & Analytics Dashboard

##  Overview

This project implements a complete **ETL (Extract, Transform, Load) pipeline** to collect, process, and analyze market capitalization data of the world's largest banks. The processed data is stored in a structured database and visualized through an interactive **Streamlit dashboard**.

While initially framed under *imbalanced data classification*, this project is more accurately positioned as a **Financial Data Processing & Analytics system**, demonstrating real-world data engineering and analytics skills.

###  Why This Matters

Financial data is often:

* Distributed across multiple sources
* Inconsistent in format
* Time-sensitive and currency-dependent

This project solves these challenges by building a reproducible pipeline for **data extraction, transformation, enrichment, and visualization**, which is highly relevant in fintech, risk analysis, and investment analytics.

---

##  Features

*  Web scraping using `pandas.read_html`
*  Full ETL pipeline (Extract → Transform → Load)
*  Currency conversion using external exchange rate data
*  Data storage using SQLite database
*  Interactive dashboard built with Streamlit
*  Advanced visualizations (bar charts, treemaps, comparisons)
*  Data cleaning and preprocessing
*  Efficient and modular Python code structure

---

##  Installation

Follow these simple steps:

1. Download or clone the repository
2. Open the project folder in your IDE (VS Code recommended)
3. Install required libraries using:

   * Open `requirements.txt`
   * Install packages via your Python environment (e.g., VS Code UI or Anaconda)

---

##  Usage

### Step 1: Run the ETL Pipeline

* Execute the ETL script inside `/etl`
* This will:

  * Extract data from the web source
  * Clean and transform it
  * Store it in SQLite

### Step 2: Launch Dashboard

Run:

```
streamlit run app.py
```

### Step 3: Explore

* View top banks by market cap
* Compare across currencies
* Analyze trends visually

---

##  Methods Used

### Data-Level Techniques

* Data cleaning and normalization
* Currency conversion (multi-currency standardization)

### Pipeline Design

* Modular ETL architecture
* Separation of concerns (data extraction, transformation, storage)


---

##  Results

* Successfully built a scalable ETL pipeline
* Unified financial data into a structured database
* Enabled real-time-like analytics through Streamlit

### Key Insights:

* Top global banks dominate market share significantly
* Currency conversion impacts ranking interpretation
* Visualization improves financial decision understanding

---

##  Visualizations

The dashboard includes:

*  Bar charts (Top banks by market cap)
*  Treemaps (Market share distribution)
*  Comparative charts across currencies
*  Interactive filters for exploration
  
  <img width="1881" height="945" alt="Screenshot 2026-04-25 135554" src="https://github.com/user-attachments/assets/364cce2d-a5c8-45d5-a8db-7ebe756b7131" />
  <img width="1433" height="800" alt="Screenshot 2026-04-25 135141" src="https://github.com/user-attachments/assets/14a0dbae-592d-45f6-908f-c3c1df207d4c" />
  <img width="1444" height="737" alt="Screenshot 2026-04-25 135209" src="https://github.com/user-attachments/assets/d79c1c13-b660-46b8-8294-9f3550b69ac8" />
  <img width="1412" height="762" alt="Screenshot 2026-04-25 135222" src="https://github.com/user-attachments/assets/8cf4ff29-c594-4a8d-a5f5-d1ed18b7849d" />
  <img width="1885" height="926" alt="Screenshot 2026-04-25 135658" src="https://github.com/user-attachments/assets/0c30fe3e-29d5-4ec7-b0f5-b648752ee90f" />




 --

##  Use Case

This project can be applied in:

*  Financial analytics platforms
*  Banking sector research
*  Investment decision support systems
*  Fraud detection pipelines (with ML extension)

---

## Future Work

* Integrate real-time financial APIs
* Add predictive modeling (stock trends)
* Deploy dashboard to cloud (Streamlit Cloud / AWS)
* Add automated ETL scheduling (Airflow)
* Extend to classification use case (fraud detection)

---

##  Author

**Shahd Usama**
📧 Email: [shahd.ossamaa24@gmail.com](mailto:your.email@example.com)
🔗 LinkedIn: [your-linkedin-profile](https://www.linkedin.com/in/shahdusama/)

---
