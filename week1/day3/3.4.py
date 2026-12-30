def get_unique_categories(
    categories: list[str | None]
) -> set[str]:
    return {
        category.lower().strip()
        for category in categories
        if category is not None and category.strip()
    }

categories = [
    " Electronics ",
    "electronics",
    "FOOD",
    " Food ",
    None,
    "",
    "Clothing",
    "CLOTHING",
    "   ",
    "Books",
    "books"
]

result = get_unique_categories(categories)

assert result == {
    "electronics",
    "food",
    "clothing",
    "books"
}

assert get_unique_categories([]) == set()
assert get_unique_categories([None, "", "   "]) == set()
assert get_unique_categories(["ABC", "abc", " AbC "]) == {"abc"}

print("All tests passed!")