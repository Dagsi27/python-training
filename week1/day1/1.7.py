def collect_transaction(amount, transactions=None):
    if transactions is None:
        transactions = []

    transactions.append(amount)
    return transactions

a = collect_transaction(100)
b = collect_transaction(200)
c = collect_transaction(300)

assert a == [100]
assert b == [200]
assert c == [300]
assert a is not b

transactions = [1000, 2000]

result = collect_transaction(3000, transactions)

assert result == [1000, 2000, 3000]
assert result is transactions