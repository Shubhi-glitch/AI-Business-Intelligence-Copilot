# AI Business Intelligence Copilot

[![tests](https://github.com/Shubhi-glitch/AI-Business-Intelligence-Copilot/actions/workflows/tests.yml/badge.svg)](https://github.com/Shubhi-glitch/AI-Business-Intelligence-Copilot/actions/workflows/tests.yml)

A Streamlit dashboard that turns four years of retail orders into KPIs, trends and a sales forecast that reports its own error.

**[Open the live demo](https://ai-business-intelligence-copilot-it4srdbbfuhpgm2kgda6pm.streamlit.app/)**. It sleeps when unused: if you see "Zzzz", press the blue button and wait about a minute.

![Dashboard](screenshots/ss1.png)

## What the data says

From the Superstore sample dataset, January 2014 to December 2017:

- **$2.30M** in sales and **$286K** profit, from 5,009 orders and 793 customers
- Technology sells the most ($836K). The West makes the most profit ($108K)
- Central makes the least profit ($40K), well under half of the West

## Forecast

The model is a linear trend plus a seasonal effect for each calendar month. It was checked on the last 6 months, which it did not see during training:

| Method | Error* |
|---|---|
| Straight-line trend (first version) | 32% |
| Repeat the same month last year | 26% |
| **Trend + season (current)** | **18%** |

<sub>*Total absolute error divided by total sales, July to December 2017.</sub>

This is one test period of six months, so read it as a sanity check and not a guarantee.

![Forecast](screenshots/forecast.png)

## Features

- Filter everything by region and category
- KPI cards, monthly trend, top sub-categories
- Keyword-based questions, such as "total profit" or "top region"
- Download the filtered data as CSV

## Run it

```bash
git clone https://github.com/Shubhi-glitch/AI-Business-Intelligence-Copilot.git
cd AI-Business-Intelligence-Copilot
pip install -r requirements.txt
streamlit run frontend/app.py
```

Tests: `pip install -r requirements-dev.txt && python -m pytest`

## Next

- Let an LLM turn free-form questions into queries, in place of keywords
- Test the forecast over several periods
