# Automatic Financial Document Summarizer (Llama + pandas)

## Какво прави
- Приема PDF/HTML финансови документи
- Извлича ключови метрики, събития и рискови фактори
- Генерира 2 нива на обобщение: Executive + Detailed
- Структурира извлеченото в pandas таблици (CSV)
- Сравнява множество документи и прави тренд анализ (YoY)

## Инсталация
```bash
cd fin_summarizer
python -m venv .venv
# Windows:
.venv\Scripts\activate
# mac/linux:
# source .venv/bin/activate

pip install -r requirements.txt
copy .env.example .env
```

## Стартиране
### 1 документ
```bash
python -m src.main --docs data/samples/example.html --out outputs
```

### 2+ документа (сравнение + тренд)
```bash
python -m src.main --docs file1.pdf file2.html --out outputs
```

## Какво изкарва в outputs/
- doc_1_metrics.csv, doc_1_events.csv, doc_1_risks.csv
- doc_1_executive_summary.txt
- doc_1_detailed_summary.txt
- compare_metrics.csv (ако има 2+ документа)
- trends.csv (ако има 2+ документа)

## Бележки
- За сканирани PDF без текст ще ти трябва OCR (не е включено).
- LLM клиента е направен да работи с Ollama-style endpoint `/api/generate`.
  Ако ползваш друг endpoint, смени `src/llm/llama_client.py`.
