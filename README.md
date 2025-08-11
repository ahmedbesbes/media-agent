## LC Labs Anecdote Crawler — X + Reddit → Structured Treatment Outcomes (1–10)

Badges: Python, LangChain, OpenAI/Anthropic/Ollama, Chroma/SQLite, MIT

What it does

- Crawls X & Reddit for self-reported treatment anecdotes
- Extracts treatments + 1–10 effectiveness (rule-based + optional LLM refinement)
- Aggregates quantitative stats and generates a Markdown/HTML report
- Keeps embeddings/chat over the corpus for deeper exploration

Quickstart

```bash
git clone <your-fork-url> lclabs-anecdote-crawler
cd lclabs-anecdote-crawler
cp .env.sample .env   # add your keys or run rule-only mode
pip install -r requirements.txt
make run              # crawl (30 days) + generate report
```

Configuration

- `config/queries.yaml`: search terms, subreddits, time window, language
- `config/scoring.yaml`: keywords → score mappings; thresholds
- CLI flags: `--since_days`, `--max-items`, `--lang`, `--dry-run`

Output Artifacts

- `reports/anecdotes_<date>.md` (primary deliverable)
- `reports/anecdotes_<date>.html`
- `reports/data/anecdotes.jsonl`
- `reports/figures/*.png` (top treatments, distributions)

Method

- Pattern/regex + spaCy NP chunks for treatment extraction
- Rule score + optional LLM refinement prompt (JSON schema)
- Robust stats: mean/median/IQR/%≥7; link-back examples

LLM Prompt (used internally)

```json
{
 "task": "Normalize anecdote to a 1–10 effectiveness score.",
 "scale_definition": {
   "1-2": "made worse / severe side effects",
   "3-4": "no real effect",
   "5-6": "minor or mixed effect",
   "7-8": "helpful / noticeable improvement",
   "9-10": "strong / transformative improvement"
 },
 "inputs": {"text": "<post_text>", "rule_score": 7},
 "output_schema": {"final_score": "int 1-10", "rationale": "short string"}
}
```

Compliance & Notes

- Links back to sources; respects platform ToS/rate limits
- For research only; no medical advice

Roadmap

- Better NER for treatments, dosage extraction, de-dup, time-to-effect

License: MIT
