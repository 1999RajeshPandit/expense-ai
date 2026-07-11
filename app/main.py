from fastapi import FastAPI

from app.graph.graph import build_graph

app = FastAPI(title="Expense AI")
graph = build_graph()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/run")
def run_agent(payload: dict) -> dict[str, object]:
    user_input = payload.get("input", "")
    result = graph.invoke({"input": user_input})
    return {"result": result}
