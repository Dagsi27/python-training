from typing import TypedDict

class Transaction(TypedDict):
    category: str
    amount: int

def aggregate_transactions(
    transactions: list[Transaction]
) -> dict[str, dict[str, int]]:
    result = {}

    for transaction in transactions:
        category = transaction["category"]
        amount = transaction["amount"]

        if category not in result:
            result[category] = {
                "total": 0,
                "count": 0,
                "max": amount,
                "min": amount
            }

        result[category]["total"] += amount
        result[category]["count"] += 1
        result[category]["max"] = max(result[category]["max"], amount)
        result[category]["min"] = min(result[category]["min"], amount)

    return result

transactions = [
    {"category": "food", "amount": 100},
    {"category": "transport", "amount": 50},
    {"category": "food", "amount": 200},
    {"category": "shopping", "amount": 300},
    {"category": "transport", "amount": 150},
    {"category": "food", "amount": 50},
]

result = aggregate_transactions(transactions)

assert result["food"]["total"] == 350
assert result["food"]["count"] == 3
assert result["food"]["max"] == 200
assert result["food"]["min"] == 50

assert result["transport"]["total"] == 200
assert result["transport"]["count"] == 2

assert result["shopping"]["min"] == 300
assert result["shopping"]["max"] == 300

assert aggregate_transactions([]) == {}

print("All tests passed!")