import copy
from typing import Any


def clean_transactions(
    transactions: list[dict[str, Any]]
) -> list[dict[str, float]]:
    result = []

    for transaction in transactions:
        amount = transaction.get("amount")

        if isinstance(amount, bool) or amount is None:
            continue

        if isinstance(amount, str):
            amount = amount.replace(",", ".")

        try:
            amount = float(amount)
        except (ValueError, TypeError):
            continue

        cleaned_transaction = copy.deepcopy(transaction)
        cleaned_transaction["amount"] = amount

        result.append(cleaned_transaction)

    return result

transactions = [
    {"id": 1, "amount": "100.50"},
    {"id": 2, "amount": 200},
    {"id": 3, "amount": None},
    {"id": 4, "amount": True},
    {"id": 5, "amount": "invalid"},
    {"id": 6, "amount": " 300 "},
    {"id": 7, "amount": -50},
    {"id": 8, "amount": "0"},
    {"id": 9, "amount": 0.0},
    {"id": 10, "amount": "25,50"},
]

result = clean_transactions(transactions)

assert len(result) == 7
assert result[0]["amount"] == 100.5
assert result[1]["amount"] == 200.0
assert result[2]["amount"] == 300.0
assert result[-1]["amount"] == 25.5

assert transactions[0]["amount"] == "100.50"
assert result is not transactions
assert result[0] is not transactions[0]

assert all(type(t["amount"]) is float for t in result)

print("All tests passed!")