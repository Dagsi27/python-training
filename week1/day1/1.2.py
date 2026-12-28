def count_types(data):
    type_counts: dict[str, int] = {}

    for value in data:
        type_name = type(value).__name__
        type_counts[type_name] = type_counts.get(type_name, 0) + 1

    return type_counts

data = [
    100, 200, 300,
    "Daniel", "Python", "100",
    True, False,
    15.5, 20.5,
    None, None, None,
    [1, 2],
    {"id": 1}
]

print(count_types(data))