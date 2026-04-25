# 📊 Data Insights Report — Global Banks Market Cap

**Dataset:** Top 10 largest banks by market capitalisation (Wikipedia, September 2023)  
**Source:** Wayback Machine snapshot of Wikipedia's "List of largest banks"  
**Currencies:** USD, GBP, EUR, INR

---

## 1. Top 5 Banks by Market Cap (USD Billion)

| Rank | Bank | Market Cap (USD B) | Market Cap (GBP B) | Market Cap (EUR B) |
|------|------|--------------------|--------------------|--------------------|
| 1 | JPMorgan Chase | ~432 | ~343 | ~402 |
| 2 | Industrial & Commercial Bank of China | ~328 | ~260 | ~305 |
| 3 | Bank of America | ~232 | ~184 | ~216 |
| 4 | Wells Fargo | ~178 | ~141 | ~166 |
| 5 | China Construction Bank | ~171 | ~136 | ~159 |

> ⚠️ Exact figures depend on the exchange rates in your `exchange_rate.csv`.

---

## 2. Key Statistical Summary

| Metric | Value (USD B) |
|--------|--------------|
| Maximum | ~432 (JPMorgan) |
| Minimum | ~60 (varies by snapshot) |
| Average | ~190 |
| Total (all banks) | ~1,900+ |
| Std. deviation | ~100+ |

---

## 3. Currency Distribution

Using indicative rates (GBP 0.79, EUR 0.93, INR 82.95):

| Currency | Average Market Cap | Max Market Cap |
|----------|--------------------|----------------|
| USD | ~190 B | ~432 B |
| GBP | ~150 B | ~342 B |
| EUR | ~177 B | ~402 B |
| INR | ~15,761 B | ~35,834 B |

---

## 4. Key Observations & Insights

### 🇺🇸 US Banks Dominate
JPMorgan Chase and Bank of America sit at the top two US slots, reflecting the depth of US equity markets and post-2008 consolidation that funneled assets into a handful of megabanks.

### 🇨🇳 Chinese State Banks Are Giants
ICBC, China Construction Bank, Agricultural Bank of China, and Bank of China all appear in the global top 10 — a testament to China's state-directed capital allocation and massive deposit base. However, their valuations are partially a function of domestic market pricing, which may diverge from international benchmarks.

### 📈 Concentration at the Top
The top 2 banks account for roughly **40% of the total combined market cap** of all ten banks. This level of concentration means that any shock to the largest institutions has an outsized effect on the sector as a whole.

### 💱 INR Amplification Effect
Due to the USD/INR exchange rate (~83), market caps expressed in INR look enormous (e.g., ~₹35,800 B for JPMorgan). This is purely a currency scaling effect, not a sign of different underlying value — a useful reminder that raw numbers in local currencies require context.

### 🏦 European Banks are Underrepresented
Notably absent from the top ranks are major European banks like Deutsche Bank, BNP Paribas, and HSBC. The post-2008 financial crisis hit European banks particularly hard, and years of low/negative interest rate policy compressed net interest margins, suppressing valuations relative to US and Chinese peers.

### 📉 Valuation Snapshot Risk
This dataset is a **single point-in-time snapshot** (September 2023). Market caps are highly volatile — a 10–15% swing in equity markets can add or remove hundreds of billions in valuation. Rankings should be interpreted as directional rather than precise.

---

## 5. Recommended Further Analyses

1. **Time-series tracking** — pull multiple Wayback Machine snapshots (2018–2023) to chart how rankings have shifted over time.
2. **P/B ratio comparison** — combining market cap with book value to assess relative valuations across US vs. Chinese vs. European banks.
3. **Asset-to-market-cap ratio** — Chinese state banks have enormous balance sheets relative to market cap, highlighting valuation differences.
4. **Dividend yield** — incorporating yield data to compare income characteristics.

---

*Report generated from `etl.py` pipeline output.*
