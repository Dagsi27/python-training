def find_missing_transactions(source, target):
    target_set = set(target)
    result = []

    for transaction in source:
        if transaction not in target_set:
            result.append(transaction)

    return result

source = [5, 1, 2, 3, 4, 5, 6, 7]
target = [2, 4, 6]

result = find_missing_transactions(source, target)

assert result == [5, 1, 3, 5, 7]
assert find_missing_transactions([], []) == []
assert find_missing_transactions([1, 2], []) == [1, 2]
assert find_missing_transactions([1, 2], [1, 2]) == []

print("All tests passed!")