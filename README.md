# Lei do Bem Knowledge Graph

Question answering about Brazil's **Lei do Bem** (Law 11.196/2005, tax incentives for R&D and technological innovation) using a **Neo4j knowledge graph** combined with an **LLM** through **LangChain**.

The project started at Becomex as an applied research initiative: make legal and technical knowledge about Lei do Bem easier to query in natural language, grounding the model's answers in a structured graph instead of relying only on what the LLM already knows.

## How it works

```
Question ──► Graph lookup (Neo4j) ──┐
                                    ├──► Prompt ──► LLM (Llama 3 via Ollama) ──► Answer
Fixed legal context ────────────────┤
Optional code evidence (repo scan) ─┘
```

1. **Graph lookup**: searches `(:Beneficio)` nodes in Neo4j whose description matches the question and returns them as context.
2. **Fixed legal context**: a short, curated summary of the law (objectives, benefits, eligibility).
3. **Optional repository evidence**: clones a Git repository and extracts snippets that mention R&D / Lei do Bem keywords, so the model can reason about whether a project could qualify.
4. **LLM answer**: everything is combined in a LangChain prompt and answered by Llama 3 running locally through Ollama.

## Files

| File | Purpose |
|---|---|
| `consulta_ollama.py` | Main pipeline: Neo4j context + fixed context + optional repo evidence → Llama 3 (Ollama) |
| `consulta_langchain.py` | Baseline: the same question sent to an LLM via OpenRouter **without** the graph, for comparison |
| `teste_neo4j.py` | Connectivity check for the Neo4j instance |

## Running it

Requirements: Python 3.10+, a running Neo4j instance with the graph loaded, and [Ollama](https://ollama.com) with the `llama3` model.

```bash
pip install neo4j langchain langchain-community langchain-ollama python-dotenv gitpython
ollama pull llama3
```

Create a `.env` file:

```
NEO4J_URI=neo4j://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your-password
OPENROUTER_API_KEY=your-key   # only for the baseline script
```

Then:

```bash
python consulta_ollama.py
```

## Limitations

- Graph retrieval is a simple keyword match (`CONTAINS`) on benefit descriptions; there is no Cypher generation or semantic search yet.
- The script that builds/loads the graph is not part of this repository.
- There is no evaluation set yet, so answer quality has not been measured.

## Next steps

- [ ] Add the graph ingestion script and document the schema (laws, articles, benefits, requirements)
- [ ] Text-to-Cypher so the LLM can query the graph directly
- [ ] Hybrid retrieval: embeddings / vector index alongside the graph (GraphRAG)
- [ ] A small question set with expected answers to evaluate *graph vs. no graph*
- [ ] Simple API (FastAPI) and Docker setup

## Tech stack

Python · Neo4j · LangChain · Ollama (Llama 3) · OpenRouter

---

*Author: Alexandre Tessaro · [LinkedIn](https://www.linkedin.com/in/alexandretessaro)*
