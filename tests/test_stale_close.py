"""Fechamento ainda nao publicado (NaN no fim do download) nao pode virar retorno 0%.

Defeito real (out-dez/2026): o ffill repetia o fechamento da vespera, a barra era
gravada na serie canonica e o movimento daquele dia sumia para sempre.
"""

import numpy as np
import pandas as pd
import pytest

import paper_trading.prices as prices
from data.real import _handle_missing_data
from paper_trading.drift import block_bootstrap_mean_ci
from paper_trading.prices import divergent_days, pending_histories, update_canonical


def _frame(closes):
    idx = pd.bdate_range("2026-10-12", periods=len(closes))
    return pd.DataFrame({c: closes for c in ["open", "high", "low", "close", "volume"]}, index=idx, dtype=float)


def test_trailing_missing_close_is_dropped_not_filled():
    out = _handle_missing_data(_frame([100, 110, np.nan]), "X")
    assert list(out["close"]) == [100, 110]


def test_internal_gap_is_still_filled():
    out = _handle_missing_data(_frame([100, np.nan, 121]), "X")
    assert list(out["close"]) == [100, 100, 121]


def test_late_close_is_recovered_on_the_next_run(tmp_path, monkeypatch):
    monkeypatch.setattr(prices, "PRICES_DIR", tmp_path)
    update_canonical("X", _handle_missing_data(_frame([100, 110, np.nan]), "X")["close"])
    c = update_canonical("X", _handle_missing_data(_frame([100, 110, 99, 99]), "X")["close"])
    assert c.iloc[-1] / c.iloc[0] == pytest.approx(0.99)
    assert c.pct_change().iloc[2] == pytest.approx(-0.10)


def test_pending_histories_replays_every_missed_bar_in_order():
    close = _frame([1, 2, 3, 4])["close"]
    log = pd.DataFrame({"close": [1, 2]}, index=close.index[:2])
    assert [h.index[-1] for h in pending_histories(close, log)] == list(close.index[2:])
    assert [len(h) for h in pending_histories(close, None)] == [4]
    assert [len(h) for h in pending_histories(close, log.reindex(close.index))] == [4]


def test_divergent_days_catches_a_lost_return():
    fresh = _frame([100, 110, 99, 99])["close"]
    bad = pd.Series([100, 110, 110, 110.0], index=fresh.index)
    assert list(divergent_days(bad, fresh, since=fresh.index[0])) == [fresh.index[2]]
    assert len(divergent_days(fresh * 3, fresh, since=fresh.index[0])) == 0


def test_constant_skill_has_no_confidence_interval():
    mean, lo, hi = block_bootstrap_mean_ci(np.full(60, 0.0216), 20, 200, 0.05, 0)
    assert mean == pytest.approx(0.0216) and np.isnan(lo) and np.isnan(hi)
    # o lado desfavoravel continua conclusivo: nao pode desligar o alarme
    assert block_bootstrap_mean_ci(np.full(60, -0.1), 20, 200, 0.05, 0)[2] < 0


def test_feed_behind_the_stored_series_is_a_no_op(tmp_path, monkeypatch):
    monkeypatch.setattr(prices, "PRICES_DIR", tmp_path)
    full = _frame([100, 110, 99])["close"]
    update_canonical("X", full)
    assert list(update_canonical("X", full.iloc[:2])) == [100, 110, 99]
