from typing import Annotated, Optional

from langgraph.graph.message import add_messages
from typing_extensions import TypedDict


class ExpenseState(TypedDict):
    """
    Shared state across the LangGraph workflow.
    """

    # Conversation
    messages: Annotated[list, add_messages]

    # Original question
    question: str

    # -------- Intent --------

    # general | account
    intent: Optional[str]

    # -------- User Resolution --------

    # id | name
    identifier_type: Optional[str]

    # Extracted value
    identifier_value: Optional[str | int]

    # User fetched from DB
    user: Optional[dict]

    # -------- Query Classification --------

    # user_info
    # transactions
    # analytics
    # both
    query_type: Optional[str]

    # -------- Database --------

    transactions: Optional[list]

    # -------- Analytics --------

    summary: Optional[dict]

    # -------- Final Answer --------

    final_response: Optional[str]