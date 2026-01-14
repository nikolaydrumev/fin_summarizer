import pandas as pd

def compare_documents(metrics_dfs: list[pd.DataFrame]) -> pd.DataFrame:
    base = None
    for df in metrics_dfs:
        tmp = df.copy()
        needed = ["document_id", "company", "period", "metric", "value", "unit"]
        tmp = tmp[[c for c in needed if c in tmp.columns]]
        base = tmp if base is None else pd.concat([base, tmp], ignore_index=True)

    pivot = base.pivot_table(
        index=["company", "period", "metric", "unit"],
        columns="document_id",
        values="value",
        aggfunc="first"
    ).reset_index()

    docs = [c for c in pivot.columns if c.startswith("doc_")]
    if len(docs) >= 2:
        first = docs[0]
        for d in docs[1:]:
            pivot[f"diff_{d}_vs_{first}"] = pivot[d] - pivot[first]

    return pivot
