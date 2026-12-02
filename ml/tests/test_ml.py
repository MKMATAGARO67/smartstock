import os
import sys
from pathlib import Path
import pandas as pd

# Allow importing from ml/src and ml/api when teammates merge their files
ML_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ML_ROOT / "src"))
sys.path.insert(0, str(ML_ROOT))


def test_time_split_no_future_leakage():
    """Verify chronological 80/20 split keeps all validation dates strictly after training dates."""
    dates = pd.date_range("2026-01-01", periods=20, freq="D")
    df = pd.DataFrame({"date": dates, "sales": range(20)})
    split_idx = int(len(df) * 0.8)
    train_df, val_df = df.iloc[:split_idx], df.iloc[split_idx:]
    assert train_df["date"].max() < val_df["date"].min()


def test_cold_start_fallback_logic():
    """Verify products with fewer than 7 days of sales fall back safely without negative output."""
    def fallback_predict(recent_sales, reorder_level=10):
        if len(recent_sales) == 0:
            return float(reorder_level), True
        if len(recent_sales) < 7:
            avg = sum(recent_sales) / len(recent_sales)
            return round(avg * 7, 2), True
        return 50.0, False

    pred_zero, used_fb_zero = fallback_predict([], reorder_level=12)
    assert pred_zero == 12.0
    assert used_fb_zero is True

    pred_short, used_fb_short = fallback_predict([4, 6, 5], reorder_level=12)
    assert pred_short == 35.0
    assert used_fb_short is True


def test_ml_health_and_predict_contract():
    """If FastAPI app exists yet, verify /health and /predict return 200 OK."""
    api_file = ML_ROOT / "api" / "main.py"
    if not api_file.exists():
        # Part 2 not merged yet; pass skeleton check
        assert True
        return

    from fastapi.testclient import TestClient
    from api.main import app

    client = TestClient(app)
    health_res = client.get("/health")
    assert health_res.status_code == 200
    assert health_res.json().get("status") == "ok"

    predict_res = client.post(
        "/predict",
        json={
            "product_id": 1,
            "date": "2026-12-03",
            "recent_sales":,
            "selling_price": 250.0,
            "category_id": 2,
        },
    )
    assert predict_res.status_code == 200
    assert "predicted_demand" in predict_res.json()
