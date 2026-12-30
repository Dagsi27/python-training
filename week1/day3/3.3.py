Measurement = tuple[int, str, int, int | None]
MeasurementKey = tuple[int, str, int]

def index_measurements(
    measurements: list[Measurement]
) -> dict[MeasurementKey, float]:
    return {
        (ppe_id, date, hour): consumption / 1000
        for ppe_id, date, hour, consumption in measurements
        if consumption is not None
    }

measurements = [
    (101, "2026-12-01", 1, 1000),
    (101, "2026-12-01", 2, 2000),
    (102, "2026-12-01", 1, None),
    (103, "2026-12-01", 1, 3500),
    (101, "2026-12-01", 1, 1500),
    (104, "2026-12-01", 1, 0)
]

result = index_measurements(measurements)

assert len(result) == 4
assert result[(101, "2026-12-01", 1)] == 1.5
assert result[(101, "2026-12-01", 2)] == 2.0
assert result[(103, "2026-12-01", 1)] == 3.5
assert result[(104, "2026-12-01", 1)] == 0.0

assert index_measurements([]) == {}

print("All tests passed!")