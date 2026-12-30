def process_batches(
    batches: list[list[int | None]]
) -> list[float]:
    return [
        float(value) / 1000
        for batch in batches
        for value in batch
        if value is not None and value >= 0
    ]

batches = [
    [1000, 2000, None],
    [3000, -500, 4000],
    [],
    [None, 5000, 0],
    [6000, 7000]
]

result = process_batches(batches)
print(result)
assert result == [1.0, 2.0, 3.0, 4.0, 5.0, 0.0, 6.0, 7.0]

assert process_batches([]) == []
assert process_batches([[], []]) == []
assert process_batches([[None, -100]]) == []
assert process_batches([[0, 1000]]) == [0.0, 1.0]
assert process_batches([[1500], [2500]]) == [1.5, 2.5]

print("All tests passed!")