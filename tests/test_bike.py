import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import streamlit as st
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import data_pipeline  # noqa: E402


def sample_trips(rows=300):
    rng = np.random.default_rng(0)
    return pd.DataFrame({
        "duration_sec": rng.integers(60, 3000, rows),
        "start_station_name": rng.choice(["A St", "B St", "C St"], rows),
        "user_type": rng.choice(["Subscriber", "Customer"], rows, p=[0.8, 0.2]),
        "member_birth_year": rng.integers(1950, 2001, rows).astype(float),
        "member_gender": rng.choice(["Male", "Female", "Other"], rows),
        "bike_share_for_all_trip": rng.choice(["No", "Yes"], rows),
    })


def test_clean_adds_columns_and_removes_bad_rows():
    raw = sample_trips(3)
    raw["member_birth_year"] = [1989.0, 1878.0, np.nan]
    raw["duration_sec"] = [120, 60, 60]
    cleaned = data_pipeline.clean(raw)
    assert cleaned[["age", "duration_min"]].values.tolist() == [[30, 2.0]]


@pytest.fixture
def app(tmp_path, monkeypatch):
    path = tmp_path / "clean.csv"
    data_pipeline.clean(sample_trips()).to_csv(path, index=False)
    monkeypatch.setattr(data_pipeline, "CLEAN_PATH", path)
    st.cache_data.clear()
    return AppTest.from_file(str(ROOT / "app.py"), default_timeout=60)


@pytest.mark.parametrize("section", ["Overview", "Single variables", "Comparisons", "Correlation"])
def test_every_section_renders(app, section):
    app.run()
    app.sidebar.radio[0].set_value(section).run()
    assert not app.exception
    assert app.title[0].value == section


def test_missing_data_is_downloaded(app, tmp_path, monkeypatch):
    raw = tmp_path / "raw.csv.zip"
    sample_trips().to_csv(raw, index=False)
    monkeypatch.setattr(data_pipeline, "SOURCE", str(raw))
    monkeypatch.setattr(data_pipeline, "CLEAN_PATH", tmp_path / "data" / "clean.csv")
    app.run()
    assert not app.exception and app.title[0].value == "Overview"
    assert data_pipeline.CLEAN_PATH.is_file()


def test_failed_download_shows_an_error(app, tmp_path, monkeypatch):
    monkeypatch.setattr(data_pipeline, "SOURCE", str(tmp_path / "missing.zip"))
    monkeypatch.setattr(data_pipeline, "CLEAN_PATH", tmp_path / "missing.csv")
    app.run()
    assert "could not be downloaded" in app.error[0].value
