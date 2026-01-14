import argparse
from pathlib import Path

from src.io.pdf_reader import read_pdf_text
from src.io.html_reader import read_html_text
from src.preprocess.cleaner import clean_text
from src.preprocess.chunker import chunk_text
from src.llm.llama_client import LlamaClient
from src.llm.prompts import (
    build_extraction_prompt,
    build_exec_summary_prompt,
    build_detailed_prompt,
)
from src.extract.normalize import to_dataframes
from src.analysis.compare import compare_documents
from src.analysis.trends import build_trends


def load_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return read_pdf_text(path)
    if suffix in [".html", ".htm"]:
        return read_html_text(path)
    raise ValueError(f"Unsupported file type: {suffix} ({path})")


def process_one(doc_path: Path, llama: LlamaClient, doc_id: str):
    raw = load_text(doc_path)
    cleaned = clean_text(raw)
    chunks = chunk_text(cleaned, max_chars=8000)

    # 1) Extract structured JSON (LLM)
    prompt = build_extraction_prompt(doc_id=doc_id, chunks=chunks)
    extracted = llama.json_call(prompt)  # dict

    # 2) Summaries (2 levels)
    exec_prompt = build_exec_summary_prompt(extracted)
    detailed_prompt = build_detailed_prompt(extracted)

    extracted["executive_summary"] = llama.call(exec_prompt)
    extracted["detailed_summary_text"] = llama.call(detailed_prompt)

    # 3) DataFrames
    metrics_df, events_df, risks_df = to_dataframes(extracted)

    return extracted, metrics_df, events_df, risks_df


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", nargs="+", required=True, help="Paths to PDF/HTML docs")
    ap.add_argument("--out", default="outputs", help="Output folder")
    args = ap.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    llama = LlamaClient()

    dfs = []

    for i, p in enumerate(args.docs, start=1):
        doc_path = Path(p)
        doc_id = f"doc_{i}"

        extracted, metrics_df, events_df, risks_df = process_one(doc_path, llama, doc_id)

        # enrich dfs with doc_id
        metrics_df["document_id"] = doc_id
        events_df["document_id"] = doc_id
        risks_df["document_id"] = doc_id

        dfs.append((doc_id, metrics_df, events_df, risks_df))

        metrics_df.to_csv(out_dir / f"{doc_id}_metrics.csv", index=False)
        events_df.to_csv(out_dir / f"{doc_id}_events.csv", index=False)
        risks_df.to_csv(out_dir / f"{doc_id}_risks.csv", index=False)

        (out_dir / f"{doc_id}_executive_summary.txt").write_text(
            extracted.get("executive_summary", ""), encoding="utf-8"
        )
        (out_dir / f"{doc_id}_detailed_summary.txt").write_text(
            extracted.get("detailed_summary_text", ""), encoding="utf-8"
        )

    # Compare + Trends if multiple docs
    if len(dfs) >= 2:
        metrics_list = [d[1] for d in dfs]
        compare_df = compare_documents(metrics_list)
        compare_df.to_csv(out_dir / "compare_metrics.csv", index=False)

        trends_df = build_trends(metrics_list)
        trends_df.to_csv(out_dir / "trends.csv", index=False)


if __name__ == "__main__":
    main()
