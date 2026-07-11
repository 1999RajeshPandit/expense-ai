from app.graph.state import ExpenseState
def route_intent(state: ExpenseState):
    """
    Route based on the detected intent.
    """
    if state.get("intent") == "general":
        return "general"

    return "account"