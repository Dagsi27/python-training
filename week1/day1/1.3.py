def clean_amounts(data: list[object]) -> list[float]:
    result: list[float] = []

    for value in data:
        if isinstance(value, bool):
            continue

        if isinstance(value, str):
            value = value.replace(",", ".")

        try:
            result.append(float(value))
        except (ValueError, TypeError):
            continue

    return result


data = [
    "100",
    " 250.50 ",
    300,
    45.75,
    None,
    True,
    False,
    "",
    "abc",
    "0",
    0,
    "-50",
    "12.5",
    [],
    {}
]

print(clean_amounts(data))