def calculate_consumption(
    *measurements: int,
    convert_to_kwh: bool = False,
    ignore_negative: bool = True
) -> float:
    total = sum(
        value
        for value in measurements
        if not ignore_negative or value >= 0
    )

    return total / 1000 if convert_to_kwh else float(total)

assert calculate_consumption(1000, 2000, 3000) == 6000

assert calculate_consumption(
    1000, 2000, 3000,
    convert_to_kwh=True
) == 6.0

assert calculate_consumption(100, -50, 200) == 300

assert calculate_consumption(
    100, -50, 200,
    ignore_negative=False
) == 250

assert calculate_consumption(
    1000, -500, 2000,
    convert_to_kwh=True,
    ignore_negative=False
) == 2.5

assert calculate_consumption() == 0

print("All tests passed!")