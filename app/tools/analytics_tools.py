from langchain_core.tools import tool

from app.schemas import TransactionSummary


@tool
def analyze_transactions(transactions: list) -> TransactionSummary:
    """Use for analyze user monthly transaction"""
    total_credit = 0.0
    total_debit = 0.0
    largest_credit = 0.0
    largest_debit = 0.0

    for t in transactions:
        amount = float(t['amount'])
        transaction_type = t['transaction_type'].lower()

        if transaction_type == 'credit':
            total_credit += amount
            largest_credit = max(largest_credit, amount)
        else:
            total_debit += amount
            largest_debit = max(largest_debit, amount)

    return TransactionSummary(
        total_credit=total_credit,
        total_debit=total_debit,
        spent=total_debit,
        largest_credit=largest_credit if largest_credit else None,
        largest_debit=largest_debit if largest_debit else None,
        transaction_count=len(transactions) if transactions else None,
        net_balance= total_credit - total_debit,
    )
