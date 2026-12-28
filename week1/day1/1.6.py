import copy

def apply_bonus(customers, bonus):
    #result = [customer.copy() for customer in customers]
    result = copy.deepcopy(customers)
    for customer in result:
        customer["balance"] += bonus
    return result

customers = [
    {"name": "Daniel", "balance": 1000},
    {"name": "Adam", "balance": 2000},
    {"name": "Jan", "balance": 3000}
]

result = apply_bonus(customers, 500)

print(customers[0]["balance"] == 1000)
print(result[0]["balance"] == 1500)
print(result[1]["balance"] == 2500)
print(result[2]["balance"] == 3500)

print(result is not customers)
print(result[0] is not customers[0])