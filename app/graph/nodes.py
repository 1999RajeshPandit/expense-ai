from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
import re

from app.tools.user_tools import get_user
from app.tools.transaction_tools import get_transactions
from app.tools.analytics_tools import analyze_transactions
from app.llm_models import OPEN_AI_MODEL,META_MODEL,LLAMA_MODEL

llm = LLAMA_MODEL

def intent_node(state):

    question = state["question"]

    prompt = f"""
    Classify the question.

    Return only one word.

    general
    account

    Question:
    {question}
    """

    response = llm.invoke(prompt)

    return {
        "intent": response.content.strip().lower()
    }

def user_node(state):

    question = state["question"]

    prompt = f"""
Extract user information from the question.
Return exactly one line, and nothing else.
Use one of these formats:

id:<user_id>
name:<user_name>

Examples:
id:4
name:Rajesh

Question:
{question}
"""

    response = llm.invoke(prompt).content.strip()
    print("LLM RESPONSE:", response)

    user = "User not found , please check name/id."

    user_id_match = re.search(r"^id\s*:\s*(\d+)$", response, re.IGNORECASE)
    user_name_match = re.search(r"^name\s*:\s*(.+)$", response, re.IGNORECASE)

    if user_id_match:
        user = get_user.invoke(
            {
                "user_identity": int(user_id_match.group(1))
            }
        )
    elif user_name_match:
        user = get_user.invoke(
            {
                "user_identity": user_name_match.group(1).strip()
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