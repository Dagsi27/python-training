Measurement = tuple[int, str, int, int]
MeasurementKey = tuple[int, str, int]

def index_measurements(
        measurements: Measurement
) -> dict[MeasurementKey, int]:
    result = {}
    for ppe_id, date, hour, consumption in measurements:
        result[(ppe_id, date, hour)] = consumption
    return result

measurements = [
    (101, "2026-12-01", 1, 150),
    (101, "2026-12-01", 2, 200),
    (102, "2026-12-01", 1, 300),
    (101, "2026-12-01", 1, 180),
    (102, "2026-12-01", 2, 400),
]

result = index_measurements(measurements)

assert len(result) == 4
assert result[(101, "2026-12-01", 1)] == 180
assert result[(101, "2026-12-01", 2)] == 200
assert result[(102, "2026-12-01", 1)] == 300
assert result[(102, "2026-12-01", 2)] == 400
assert index_measurements([]) == {}

print("All tests passed!")