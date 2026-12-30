def clean_measurements(
    measurements: list[int | None]
) -> list[int]:
    return [
        measurement if measurement > 0 else 0
        for measurement in measurements
        if measurement is not None
    ]

measurements = [
    100,
    None,
    -50,
    200,
    0,
    -10,
    None,
    350,
    500
]

result = clean_measurements(measurements)

assert result == [100, 0, 200, 0, 0, 350, 500]

assert clean_measurements([]) == []
assert clean_measurements([None, None]) == []
assert clean_measurements([-10, -20]) == [0, 0]
assert clean_measurements([0, None, 0]) == [0, 0]
assert clean_measurements([10, -5, None]) == [10, 0]

print("All tests passed!")