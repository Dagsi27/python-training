def process_measurements(measurements):
    pass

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