# AI Customer Engagement Assistant

**A human-in-the-loop GenAI system that drafts personalised telecom customer emails (loyalty rewards, re-engagement offers and payment reminders) where every fact is verified by code and every send is approved by a person.**

Built for the **HCLTech Future Ready AI Engineer Hackathon**.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-19_endpoints-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-9_pages-FF4B4B?logo=streamlit&logoColor=white)
![Tests](https://img.shields.io/badge/tests-119_passing-brightgreen)
![LLM](https://img.shields.io/badge/LLM-Claude-D97757)

> **Core principle:** Python decides eligibility and actions. RAG retrieves policy. The LLM only writes the wording. Deterministic validators enforce safety. A human approves every delivery.

---

## The problem

Companies often send the same promotional email to every customer. A loyal customer gets a generic promotion, a lapsing customer gets no reason to come back, and a customer with an overdue bill gets a discount instead of a reminder.

LLMs can write personalised emails, but they can also invent an amount, promise an offer the customer isn't eligible for, or message someone who opted out. In customer communication, those mistakes cost money and trust, and can break consumer-protection rules.

## The solution

| Customer behaviour | Message the system prepares |
|---|---|
| Pays on time and is active (**CONSISTENT**) | Appreciation, with an optional thank-you bonus |
| Long tenure (**LOYAL**) | Thanks plus an approved loyalty reward |
| Usage dropped by more than 40% (**DECLINING**) | Friendly re-engagement offer |
| No activity for 90+ days (**DORMANT**) | Win-back offer |
| Overdue bill (**OVERDUE**) | Courteous, then firm, then formal reminder. Never a promotion. |

## Key features

- **Explainable segmentation:** a rules engine driven by YAML config. Every decision carries reason codes, pass/fail evidence and a confidence score. Bad data or borderline cases go to a human instead of being guessed.
- **The LLM never decides anything:** offers come from an approved catalog through 7 deterministic eligibility checks. The LLM writes placeholders such as `{amount_due}`, and code fills in the verified values, so it can't get an amount or date wrong.
- **21 validation checks:** amounts, dates, percentages, offer eligibility and expiry, consent, contact frequency, duplicates, banned phrases and personal-data leakage, all checked by code, not by another LLM.
- **Self-repairing generation:** writing errors get a targeted repair prompt (at most 2 attempts), then an approved static template. Data and policy failures are blocked *before* any LLM call, so they cost nothing.
- **Human review workflow:** approve, edit (always re-validated), reject with a reason, or regenerate with feedback. A pre-send gate re-checks fresh data, so a reminder is cancelled if the customer paid in the meantime.
- **Policy RAG:** policy documents are chunked, embedded and searched (ChromaDB + Sentence Transformers, with a TF-IDF fallback). The assistant answers "why did this customer get this message?" with cited sections, or says *Insufficient policy evidence*. It also strips prompt-injection lines.
- **Append-only audit trail:** every stage logs evidence, rule, prompt and model versions, validation results, reviewer actions, tokens and latency, with names and emails redacted.
- **Privacy by design:** protected attributes (gender, age, income and so on) are dropped at ingestion and never reach the rules or the LLM.

## Architecture

```mermaid
flowchart LR
  A[CSV / upload] --> B[Preprocess + enrich] --> C[(SQLite)]
  C --> D[Profile + data gate] --> E[Segmentation rules]
  E --> F[Strategy + approved offer]
  K[Policy RAG] --> G
  F -->|blocked| X[BLOCKED, no LLM call]
  F --> G[LLM writer] --> H{Validator}
  H -->|writing error| G
  H -->|repairs exhausted| T[Static template] --> H
  H -->|pass| R[Human review] --> S{Pre-send gate} --> M[Mock email]
  M --> Z[(Audit log)]
```

## Tech stack

| Area | Technology |
|---|---|
| Backend API | Python, FastAPI, Pydantic v2, Uvicorn |
| UI | Streamlit, Plotly |
| Data | Pandas (chunked processing of 1M rows), SQLite |
| GenAI | Anthropic Claude (or any OpenAI-compatible endpoint), versioned prompt templates |
| RAG | ChromaDB, Sentence Transformers (`all-MiniLM-L6-v2`), TF-IDF fallback |
| Validation | Python rules, regex, Pydantic; optional Microsoft Presidio; optional LLM tone judge (advisory only) |
| Testing | pytest, FastAPI TestClient, fault injection |

## Results

Evaluation on 13 hand-labelled demo scenarios plus planted errors (full report: [`reports/evaluation_report.md`](reports/evaluation_report.md)):

| Metric | Result |
|---|---|
| Planted errors caught by the validator | 14 / 14 |
| Injected LLM mistakes (wrong amount, invented offer, banned phrase, …) caught and repaired | 6 / 6 |
| Clean approved templates wrongly flagged | 0 |
| End-to-end demo scenarios passing | 13 / 13 |
| Test suite | 119 passed, 1 skipped |

These scenarios are synthetic. They show that the rules and safeguards behave as designed; they are not a measure of real-world accuracy.

**Performance (100k rows):** ingestion with cleaning took about 5 s, batch classification about 16 s, and a filtered customer query about 80 ms.

## Quick start

```bash
git clone https://github.com/Pratyush-Mishraa/Customer-Engagement-Assistant.git
cd Customer-Engagement-Assistant
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                 # optional: add ANTHROPIC_API_KEY
python scripts/setup_all.py                          # loads the dataset if present, else a local sample
python -m pytest -q                                  # run the tests

streamlit run app.py                                 # UI at http://localhost:8501
uvicorn main:app --reload                            # API docs at http://localhost:8000/docs
```

Without an API key, the app runs fully offline using approved static templates. To see the safety net in action, open **Email Generator** and inject a fault such as `wrong_amount`, then watch the validator catch it and the repair loop fix it.

**Dataset:** [Kaggle Customer Churn Prediction Dataset 1M](https://www.kaggle.com/datasets/isandeep06/customer-churn-prediction-dataset-1m). Place `customer_churn_1m.csv` in `data/raw/`, or run `python scripts/download_dataset.py`. Fields the dataset lacks (names, billing, consent, contact history) are generated deterministically and labelled as synthetic.

## Project structure

```
├── app.py                 # Streamlit entry point (9 pages)
├── main.py                # FastAPI entry point (19 endpoints)
├── backend/               # API routes, shared Pydantic models, services
├── modules/
│   ├── data_engineering/  # chunked loader, cleaning, synthetic enrichment, profiles
│   ├── segmentation/      # rules engine with reason codes and confidence
│   ├── rag/               # chunking, embeddings, retrieval, policy Q&A
│   ├── offers/            # catalog and eligibility rules
│   ├── strategy/          # segment → objective, tone, template, reminder stage
│   ├── generation/        # prompts, LLM client, generate → validate → repair loop
│   └── validation/        # 21 deterministic checks
├── policies/              # business rules as YAML (segments, offers, reminders, privacy)
├── prompts/               # versioned prompt templates
├── knowledge_base/        # policy documents and approved email templates
├── scripts/               # setup, data loading, evaluation, end-to-end demo
└── tests/                 # 119 pytest tests
```

## Documentation

- [DESIGN.md](DESIGN.md): full design (HLD, LLD, segmentation rules, validation checks, regeneration logic, API reference)
- [API_CONTRACTS.md](API_CONTRACTS.md): request and response formats
- [demo_scenarios.md](demo_scenarios.md): click-by-click demo script
- [DATA_DICTIONARY.md](DATA_DICTIONARY.md): every field and its source
- [TEAM_ASSIGNMENT.md](TEAM_ASSIGNMENT.md): module ownership

## Limitations

- Billing, consent and contact-history fields are synthetic. A real deployment would read them from billing and CRM systems.
- Email delivery is mocked; nothing is ever really sent.
- There is no authentication or role-based access yet, and rule changes need an app restart.

## Team

Built by a team of four for the HCLTech Future Ready AI Engineer Hackathon:

| Member | Ownership |
|---|---|
| **Pratyush Kumar Mishra** ([GitHub](https://github.com/Pratyush-Mishraa)) | TEAM_MEMBER_ROLE |
| TEAMMATE_2 | TEAMMATE_2_ROLE |
| TEAMMATE_3 | TEAMMATE_3_ROLE |
| TEAMMATE_4 | TEAMMATE_4_ROLE |
