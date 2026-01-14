import pandas as pd

def build_trends(metrics_dfs: list[pd.DataFrame]) -> pd.DataFrame:
    allm = pd.concat(metrics_dfs, ignore_index=True)

    allm["metric_norm"] = allm["metric"].astype(str).str.lower().str.strip()

    target = allm[allm["metric_norm"].isin([
        "revenue", "ebitda", "net income",
        "приходи", "печалба", "нетна печалба"
    ])].copy()

    target["year"] = target["period"].astype(str).str.extract(r"(\d{4})")
    target["year"] = pd.to_numeric(target["year"], errors="coerce")

    target = target.dropna(subset=["year"])
    target = target.sort_values(["company", "metric_norm", "year"])

    target["yoy_abs"] = target.groupby(["company", "metric_norm"])["value"].diff()
    target["yoy_pct"] = target.groupby(["company", "metric_norm"])["value"].pct_change() * 100

    return target[["document_id", "company", "period", "year", "metric", "value", "unit", "yoy_abs", "yoy_pct"]]
