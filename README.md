# 🛡️ Enterprise AI Research & Ops Agent (with Guardrails & Automated Eval CI/CD)

A production-grade multi-step AI Research & Operations Agent built with **LangGraph**, **FastAPI**, **Groq (Llama-3.3-70B)**, and **Tavily Search**, featuring real-time **Input/Output Security Guardrails**, **LangSmith Observability**, and **Automated CI/CD Evaluation Pipelines**.

---

## 🏗️ System Architecture

```text
[User Query] 
     │
     ▼
┌──────────────────────────────┐
│  1. Input Guardrails Layer   │ ──► Blocks Prompt Injections & Masks PII (Email, Phone, SSN/ID)
└──────────────────────────────┘
     │ (Sanitized Query)
     ▼
┌──────────────────────────────┐
│  2. LangGraph Agent Workflow │ ──► Planner ➔ Tavily Web Researcher ➔ Synthesizer + Reflection Loop
└──────────────────────────────┘
     │ (Traced via LangSmith)
     ▼
┌──────────────────────────────┐
│  3. Output Guardrails & API  │ ──► FastAPI Response + Latency & Revision Metrics
└──────────────────────────────┘
     │
     ▼
┌──────────────────────────────┐
│  4. Automated CI/CD Evals    │ ──► GitHub Actions runs Pytest + DeepEval on every git push
└──────────────────────────────┘
```

---

## 🚀 Key Enterprise Features
* **Security & Privacy Guardrails:** Regex & heuristic checks block jailbreak/prompt injection attempts (`400 Bad Request`) and redact sensitive PII (`[EMAIL_REDACTED]`, `[PHONE_REDACTED]`) before reaching the LLM.
* **Stateful Multi-Step Reasoning:** Built using **LangGraph** with iterative self-reflection (`revision_count`) to ensure grounded, executive-ready operational reports.
* **Automated Evaluation CI/CD:** Integrated **Pytest** and **GitHub Actions** (`.github/workflows/eval_ci.yml`) to automatically validate guardrail safety and agent accuracy on every commit.
* **Full Observability:** End-to-end latency, token usage, and trace debugging via **LangSmith**.

---

## 🛠️ Tech Stack
* **Agent & LLM:** LangGraph, LangChain, Groq (`llama-3.3-70b-versatile`), Tavily Search API
* **Backend & Containerization:** FastAPI, Pydantic, Uvicorn, Docker
* **LLMOps & CI/CD:** LangSmith, Pytest, DeepEval, GitHub Actions

---

## ⚙️ Local Setup & Run

1. **Clone & Activate Virtual Environment:**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. **Configure Environment Variables (`.env`):**
   ```env
   GROQ_API_KEY=your_groq_key
   TAVILY_API_KEY=your_tavily_key
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_API_KEY=your_langsmith_key
   ```
3. **Run Automated Tests & API Server:**
   ```bash
   python -m pytest tests/test_evals.py -v
   uvicorn src.main:app --reload
   ```



