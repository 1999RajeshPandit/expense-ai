from langchain_core.tools import tool
from sqlalchemy import select

from app.database import SessionLocal
from app.models import User


@tool
def get_user(
    user_identity: int | str #can be user's id or user's name
):
    """
    Get user details by user ID or user name.
    At least one parameter must be provided.
    """
    if user_identity is None:
        return "Please provide either user identity."

    with SessionLocal() as session:

        if isinstance(user_identity, int):
            user = session.scalar(
                select(User).where(User.id == user_identity)
            )
        else:
            user = session.scalar(
                select(User).where(User.name == user_identity)
            )
        if user is None:
            return "User not found"

        return {
            "id": user.id,
            "name": user.name,
            "monthly_salary": user.monthly_salary,
            "net_balance": user.net_balance,
        }
    