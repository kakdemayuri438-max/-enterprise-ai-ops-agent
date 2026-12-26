import time
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.guardrails import check_input_guardrails, redact_pii
from src.agent import agent_app

app = FastAPI(title="Enterprise AI Research & Ops Agent")

class ResearchRequest(BaseModel):
    query: str

@app.post("/analyze")
def analyze_topic(request: ResearchRequest):
    start_time = time.time()

    # 1. Input Guardrail Check
    is_safe, clean_query = check_input_guardrails(request.query)
    if not is_safe:
        raise HTTPException(status_code=400, detail=clean_query)

    # 2. Run LangGraph Research & Ops Agent
    result = agent_app.invoke({
        "query": clean_query,
        "research_notes": "",
        "draft_report": "",
        "revision_count": 0
    })

    # 3. Output Guardrail (PII Check)
    final_report = redact_pii(result["draft_report"])
    latency = round(time.time() - start_time, 2)

    return {
        "status": "success",
        "sanitized_query": clean_query,
        "revisions": result["revision_count"],
        "latency_seconds": latency,
        "report": final_report
    }
    