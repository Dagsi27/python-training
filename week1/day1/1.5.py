def add_amount_mutable(amounts: list[int], value: int) -> list[int]:
    amounts.append(value)
    return amounts

def add_amount_immutable(amounts: list[int], value: int) -> list[int]:
    return amounts + [value]

amounts = [100, 200, 300]

result = add_amount_mutable(amounts, 400)

print(amounts == [100, 200, 300, 400])
print(result is amounts)


result = add_amount_immutable(amounts, 500)

print(amounts == [100, 200, 300, 400])
print(result == [100, 200, 300, 400, 500])
print(result is not amounts)