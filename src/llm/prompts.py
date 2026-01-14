import json

def build_extraction_prompt(doc_id: str, chunks: list[str]) -> str:
    chunks_payload = []
    for i, c in enumerate(chunks, start=1):
        chunks_payload.append({"chunk_id": f"c{i:02d}", "text": c})

    schema_hint = {
        "document_id": doc_id,
        "company": "string or null",
        "currency": "string or null",
        "periods": ["FY2023", "FY2024"],
        "metrics": [
            {
                "period": "FY2024",
                "name": "Revenue|EBITDA|Net income|Total assets|Total liabilities|Equity|Operating cash flow|Free cash flow|Net debt|...",
                "value": 0,
                "unit": "EUR|USD|BGN|...",
                "confidence": 0.0,
                "evidence": "short snippet",
                "source_chunk_id": "c01"
            }
        ],
        "events": [
            {
                "period_or_date": "YYYY or YYYY-MM or YYYY-MM-DD",
                "type": "M&A|Financing|Guidance|Litigation|Management change|Regulatory|Other",
                "description": "string",
                "impact": "Positive|Negative|Mixed|Unknown",
                "confidence": 0.0,
                "evidence": "short snippet",
                "source_chunk_id": "c01"
            }
        ],
        "risks": [
            {
                "category": "Market|Credit|Liquidity|Operational|Regulatory|FX|Cyber|Legal|Other",
                "risk": "string",
                "severity": "Low|Medium|High",
                "likelihood": "Low|Medium|High",
                "mitigation": "string or null",
                "confidence": 0.0,
                "evidence": "short snippet",
                "source_chunk_id": "c01"
            }
        ]
    }

    instructions = f"""
You are a financial analyst. Extract key financial metrics, important events and risk factors from the provided document chunks.

RETURN ONLY VALID JSON. No markdown, no commentary, no extra keys.
- If something is unknown, use null or [].
- Values should be numeric when possible.
- Always include evidence and source_chunk_id when you can.
- Prefer consolidated values (annual/FY) if present.

JSON schema example (do not copy values blindly):
{json.dumps(schema_hint, ensure_ascii=False)}

DOCUMENT CHUNKS:
{json.dumps(chunks_payload, ensure_ascii=False)}
""".strip()

    return instructions


def build_exec_summary_prompt(extracted: dict) -> str:
    return f"""
Create an EXECUTIVE SUMMARY for management (8-12 bullets max).
Include:
- Key numbers (top 5 metrics if available)
- 3-5 most important events
- Top 3 risks
Be concise. No markdown headings, just bullets.

DATA:
{json.dumps(extracted, ensure_ascii=False)}
""".strip()


def build_detailed_prompt(extracted: dict) -> str:
    return f"""
Create a DETAILED ANALYSIS with sections:
1) Performance
2) Liquidity & Cash Flow
3) Capital Structure
4) Outlook (if mentioned)
5) Risks

Write in clear business language. Use numbers when available.
Max ~600-900 words.

DATA:
{json.dumps(extracted, ensure_ascii=False)}
""".strip()
