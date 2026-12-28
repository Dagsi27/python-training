def inspect_data(data):
    for value in data:
        is_numeric = type(value) in (int, float)
        print(f"Value: {value} | Type: {type(value).__name__} | Numeric: {is_numeric}")

data = [
    100,
    "250",
    15.75,
    True,
    None,
    "Daniel",
    [1, 2, 3],
    {"currency": "PLN"},
    (10, 20),
    False,
    0
]

inspect_data(data)


