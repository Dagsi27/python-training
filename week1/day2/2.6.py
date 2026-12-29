from typing import TypedDict

class Statistics(TypedDict):
    total: int
    count: int

class MeasurementResult(TypedDict):
    statistics: dict[int, Statistics]
    unique_ppe: set[int]
    duplicates: int

def process_measurements(
    measurements: list[tuple[int, str, int, int]]
) -> MeasurementResult:

    unique_measurements = {}
    statistics: dict[int, Statistics] = {}
    unique_ppe: set[int] = set()

    # 1. Deduplication
    for ppe_id, date, hour, consumption in measurements:
        unique_measurements[(ppe_id, date, hour)] = consumption

    # 2. Aggregation
    for (ppe_id, date, hour), consumption in unique_measurements.items():
        unique_ppe.add(ppe_id)

        if ppe_id not in statistics:
            statistics[ppe_id] = {
                "total": 0,
                "count": 0
            }

        statistics[ppe_id]["total"] += consumption
        statistics[ppe_id]["count"] += 1

    # 3. Count duplicates
    duplicates = len(measurements) - len(unique_measurements)

    return {
        "statistics": statistics,
        "unique_ppe": unique_ppe,
        "duplicates": duplicates
    }

measurements = [
    (101, "2026-12-01", 1, 100),
    (101, "2026-12-01", 2, 200),
    (102, "2026-12-01", 1, 300),
    (101, "2026-12-01", 1, 150),
    (102, "2026-12-01", 2, 400),
    (103, "2026-12-01", 1, 500),
    (103, "2026-12-01", 1, 500),
]

result = process_measurements(measurements)

assert result["statistics"][101]["total"] == 350
assert result["statistics"][101]["count"] == 2

assert result["statistics"][102]["total"] == 700
assert result["statistics"][102]["count"] == 2

assert result["statistics"][103]["total"] == 500
assert result["statistics"][103]["count"] == 1

assert result["unique_ppe"] == {101, 102, 103}
assert result["duplicates"] == 2

assert process_measurements([]) == {
    "statistics": {},
    "unique_ppe": set(),
    "duplicates": 0
}

print("All tests passed!")