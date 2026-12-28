def process_batches(batches: list[list[int]]) -> list[int]:
    result = []

    for batch in batches:
        result.extend(batch)

    return result[-2:0:-1]

batches = [
    [100, 200, 300],
    [400, 500],
    [],
    [600, 700, 800],
    [900, 1000]
]

result = process_batches(batches)

assert result == [900, 800, 700, 600, 500, 400, 300, 200]

assert batches[0] == [100, 200, 300]
assert batches[-1] == [900, 1000]

assert process_batches([]) == []
assert process_batches([[]]) == []
assert process_batches([[100]]) == []
assert process_batches([[100, 200]]) == []
assert process_batches([[100], [200], [300]]) == [200]

print("All tests passed!")