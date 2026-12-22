import sys
from pathlib import Path

import numpy as np
import pandas as pd
from streamlit.testing.v1 import AppTest

FRONTEND = Path(__file__).parents[1] / "frontend"
sys.path.insert(0, str(FRONTEND))

from forecast import forecast_sales, monthly_sales  # noqa: E402


def orders(months, sales):
    return pd.DataFrame({"Order Date": pd.period_range("2020-01", periods=months, freq="M").to_timestamp(), "Sales": sales})


def test_forecast_learns_trend_and_season():
    n = np.arange(48)
    result = forecast_sales(orders(48, 100 + n + 50 * (n % 12 == 11)))
    assert result.model_error < 0.01 < result.baseline_error
    assert result.table["Month"].iloc[-1] == "2024-06"


def test_no_forecast_from_too_little_history():
    assert forecast_sales(orders(12, 100.0)) is None


def test_months_without_orders_count_as_zero():
    df = orders(3, 100.0).drop(index=1)
    assert monthly_sales(df).tolist() == [100, 0, 100]


def test_dashboard_runs_answers_and_survives_empty_filters():
    app = AppTest.from_file(str(FRONTEND / "app.py"), default_timeout=60).run()
    assert not app.exception
    assert app.metric[0].value == "$2,297,201"

    app.text_input[0].set_value("What are total orders?").run()
    assert any("5009" in s.value for s in app.success)

    app.sidebar.multiselect[0].set_value([]).run()
    assert not app.exception
    assert "at least one region" in app.info[0].value
