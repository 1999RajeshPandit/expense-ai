from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
import re

from pydantic import BaseModel, Field

from app.tools.user_tools import get_user
from app.tools.transaction_tools import get_transactions
from app.tools.analytics_tools import analyze_transactions
from app.llm_models import OPEN_AI_MODEL,META_MODEL,LLAMA_MODEL

class IntentCategory(BaseModel):
    intent: str = Field(description="user's question intent")

class UserIdentity(BaseModel):
    id:int|None = Field(description="user's id")
    name: str|None = Field(description="user's name")


llm = LLAMA_MODEL

def intent_node(state):
    question = state["question"]

    prompt = f"""
    you are a helpulf assitant, Classify the question.

    Return one of these values:
    - general
    - account

    Question:
    {question}
    """
    try:
        response: IntentCategory = (
            llm.with_structured_output(IntentCategory)
            .invoke(prompt)
        )

        return {"intent": response.intent.lower()}
    except Exception:
        # Some models/APIs may require tool usage; fallback to plain text parsing
        fallback = llm.invoke(prompt)
        text = getattr(fallback, "content", str(fallback)).lower()
        if "account" in text:
            return {"intent": "account"}
        return {"intent": "general"}

def user_node(state):

    question = state["question"]

    prompt = f"""
Extract user information from the question.
Return exactly one line, and nothing else.
don't use tool if the question is general question
Use one of these formats:

id:<user_id>
name:<user_name>

Examples:
id:4
name:Rajesh

Question:
{question}
"""

    user_identity: UserIdentity = (llm.with_structured_output(UserIdentity).invoke(prompt))
    print("LLM RESPONSE:", user_identity)

    user = "User not found , please check name/id."
    if user_identity.id is not None:
        user = get_user.invoke(
            {
                "user_identity": user_identity.id
            }
        )
    elif user_identity.name is not None:
        user = get_user.invoke(
            {
                "user_identity": user_identity.name.strip()
            }
        )

    return {
        "user": user
    }

def transaction_node(state):

    print("User Data", state)
    user = state.get("user")

    if not isinstance(user, dict):
        return {
            "transactions": [],
            "final_response": ", please"
        }

    transactions = get_transactions.invoke(
        {
            "user_id": user["id"]
        }
    )

    return {
        "transactions": transactions
    }

def summary_node(state):

    summary = analyze_transactions.invoke(
        {
            "transactions": state["transactions"]
        }
    )

    return {
        "summary": summary
    }

def answer_node(state):

    prompt = f"""
    Question:

    {state['question']}

    User:

    {state['user']}

    Summary:

    {state['summary']}

    Answer the user's question.
    """

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }

def general_node(state):

    response = llm.invoke(state["question"])

    return {
        "answer": response.content
    }

