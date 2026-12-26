import os
from typing import TypedDict
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from tavily import TavilyClient

load_dotenv()

llm = llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.2)
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

class AgentState(TypedDict):
    query: str
    research_notes: str
    draft_report: str
    revision_count: int

def researcher_node(state: AgentState):
    response = tavily.search(query=state["query"], max_results=3)
    notes = "\n".join([f"- {r['title']}: {r['content']}" for r in response["results"]])
    return {"research_notes": notes}

def analyst_node(state: AgentState):
    prompt = f"""You are an Enterprise AI Research & Ops Analyst.
Using ONLY the research notes below, write an executive report for: {state['query']}

Research Notes:
{state['research_notes']}

Structure your report with:
1. Executive Summary
2. Key Findings
3. Operational Risks & Recommendations"""
    
    result = llm.invoke(prompt)
    return {
        "draft_report": result.content,
        "revision_count": state.get("revision_count", 0) + 1
    }

def should_continue(state: AgentState):
    if len(state["draft_report"]) < 250 and state["revision_count"] < 2:
        return "researcher"
    return END

workflow = StateGraph(AgentState)
workflow.add_node("researcher", researcher_node)
workflow.add_node("analyst", analyst_node)

workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "analyst")
workflow.add_conditional_edges("analyst", should_continue, {"researcher": "researcher", END: END})

agent_app = workflow.compile()