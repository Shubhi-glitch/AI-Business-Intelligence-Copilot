"""Monthly sales forecast: a straight-line trend plus a seasonal effect for each calendar month."""
from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

HORIZON = 6
MIN_MONTHS = 30  # two years to learn the seasons, plus six months held back for checking


@dataclass
class Forecast:
    table: pd.DataFrame  # Month, Sales, Series ("Actual" or "Forecast")
    model_error: float  # total absolute error / total sales, on the held-back months
    baseline_error: float  # the same, for repeating the value from 12 months earlier


def _features(months: pd.PeriodIndex, first: pd.Period) -> np.ndarray:
    trend = np.array([(m - first).n for m in months]).reshape(-1, 1)
    season = (months.month.to_numpy()[:, None] == np.arange(2, 13)).astype(float)
    return np.hstack([trend, season])


def _fit_predict(history: pd.Series, months: pd.PeriodIndex) -> np.ndarray:
    first = history.index[0]
    model = LinearRegression().fit(_features(history.index, first), history.to_numpy())
    return model.predict(_features(months, first)).clip(min=0)


def _error(actual: pd.Series, predicted) -> float:
    return float(np.abs(actual.to_numpy() - np.asarray(predicted)).sum() / actual.sum())


def monthly_sales(orders: pd.DataFrame) -> pd.Series:
    sales = orders.groupby(orders["Order Date"].dt.to_period("M"))["Sales"].sum()
    return sales.reindex(pd.period_range(sales.index.min(), sales.index.max(), freq="M"), fill_value=0.0)


def forecast_sales(orders: pd.DataFrame) -> Forecast | None:
    sales = monthly_sales(orders)
    if len(sales) < MIN_MONTHS:
        return None

    train, test = sales[:-HORIZON], sales[-HORIZON:]
    future = pd.period_range(sales.index[-1] + 1, periods=HORIZON, freq="M")
    table = pd.DataFrame({
        "Month": [*sales.index.astype(str), *future.astype(str)],
        "Sales": [*sales, *_fit_predict(sales, future)],
        "Series": ["Actual"] * len(sales) + ["Forecast"] * HORIZON,
    })
    return Forecast(
        table=table,
        model_error=_error(test, _fit_predict(train, test.index)),
        baseline_error=_error(test, sales.reindex(test.index - 12)),
    )
