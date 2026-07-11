from langchain_core.tools import tool
from sqlalchemy import select

from app.database import SessionLocal
from app.models import Transaction


@tool
def get_transactions(user_id: int):
    """
    Returns all transactions for a user.
    """

    with SessionLocal() as session:

        transactions = session.scalars(
            select(Transaction)
            .where(Transaction.user_id == user_id)
        ).all()

        return [
            {
                "id": t.id,
                "amount": t.amount,
                "transaction_type": t.transaction_type
            }
            for t in transactions
        ]