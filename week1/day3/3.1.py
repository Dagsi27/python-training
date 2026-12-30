def convert_measurements(
    measurements: list[str]
) -> list[float]:
    return [
        round(float(measurement) / 1000, 2)
        for measurement in measurements
    ]

measurements = [
    "1000",
    "2500",
    " 3500 ",
    "500",
    "10000",
    "0",
    "1250"
]

result = convert_measurements(measurements)

assert result == [1.0, 2.5, 3.5, 0.5, 10.0, 0.0, 1.25]

assert convert_measurements([]) == []
assert convert_measurements(["100"]) == [0.1]
assert convert_measurements(["-500"]) == [-0.5]

assert measurements[0] == "1000"

assert all(type(value) is float for value in result)

print("All tests passed!")