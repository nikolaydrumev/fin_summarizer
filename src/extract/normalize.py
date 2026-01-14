import pandas as pd

def to_dataframes(extracted: dict):
    company = extracted.get("company")
    currency = extracted.get("currency")

    metrics = extracted.get("metrics", []) or []
    events = extracted.get("events", []) or []
    risks = extracted.get("risks", []) or []

    metrics_rows = []
    for m in metrics:
        metrics_rows.append({
            "company": company,
            "currency": currency,
            "period": m.get("period"),
            "metric": m.get("name"),
            "value": m.get("value"),
            "unit": m.get("unit") or currency,
            "confidence": m.get("confidence"),
            "evidence": m.get("evidence"),
            "source_chunk_id": m.get("source_chunk_id"),
        })

    events_rows = []
    for e in events:
        events_rows.append({
            "company": company,
            "period_or_date": e.get("period_or_date"),
            "event_type": e.get("type"),
            "description": e.get("description"),
            "impact": e.get("impact"),
            "confidence": e.get("confidence"),
            "evidence": e.get("evidence"),
            "source_chunk_id": e.get("source_chunk_id"),
        })

    risks_rows = []
    for r in risks:
        risks_rows.append({
            "company": company,
            "category": r.get("category"),
            "risk": r.get("risk"),
            "severity": r.get("severity"),
            "likelihood": r.get("likelihood"),
            "mitigation": r.get("mitigation"),
            "confidence": r.get("confidence"),
            "evidence": r.get("evidence"),
            "source_chunk_id": r.get("source_chunk_id"),
        })

    metrics_df = pd.DataFrame(metrics_rows)
    events_df = pd.DataFrame(events_rows)
    risks_df = pd.DataFrame(risks_rows)

    return metrics_df, events_df, risks_df
