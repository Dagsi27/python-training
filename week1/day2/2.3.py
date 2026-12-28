def compare_transactions(
    source_ids: list[int],
    target_ids: list[int]
) -> dict[str, set[int]]:
    source = set(source_ids)
    target = set(target_ids)

    return {
        "common": source & target,
        "missing_in_target": source - target,
        "missing_in_source": target - source,
        "all_ids": source | target,
        "different": source ^ target,
    }

source_ids = [1, 2, 3, 4, 5, 5, 6]
target_ids = [3, 4, 5, 6, 7, 8, 8]

result = compare_transactions(source_ids, target_ids)

assert result["common"] == {3, 4, 5, 6}
assert result["missing_in_target"] == {1, 2}
assert result["missing_in_source"] == {7, 8}
assert result["all_ids"] == {1, 2, 3, 4, 5, 6, 7, 8}
assert result["different"] == {1, 2, 7, 8}

print("All tests passed!")