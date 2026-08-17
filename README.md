# AI Engineer Demo Task — Intelligence Graph Ingestion Pipeline

A production-oriented demo for the GraphOne / FrontierAtlas assessment.

## Implemented
- Async crawler architecture using asyncio + aiohttp
- Bounded concurrency and retry/backoff with jitter
- Multi-tier LLM fallback interface: Gemini Flash -> Groq Llama -> DeepSeek
- Payload chunking for 413/context-window protection
- 429 rate-limit handling
- 24-hour freshness filtering
- Deterministic entity resolution
- Idempotency/deduplication keys
- Google-Sheets-compatible CSV/XLSX output
- Architecture document

## Important
The assessment explicitly warns that hallucinated data can cause disqualification. Therefore this demo contains only a small truthful sample and code for scaling to the required volume. Do not submit fabricated 1,000-row data.

## Run
```bash
python -m venv .venv
pip install -r requirements.txt
python src/demo_pipeline.py
```

## Architecture
Sources -> Queue -> Async Crawlers -> Raw Storage -> Freshness/Dedup -> Chunker -> LLM Fallback -> JSON Validation -> Entity Resolver -> PostgreSQL/Object Storage -> Sheets + Graph/Vector layer.

## Scale
Increase queue partitions and stateless crawler workers to scale toward 500k+ records without changing the crawler logic.
