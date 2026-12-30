def process_products(batches):
    products = {
        product_id: {
            "category": category.strip().lower(),
            "price": price
        }
        for batch in batches
        for product_id, category, price in batch
        if price is not None
        and price >= 0
        and category is not None
        and category.strip()
    }

    categories = {
        product["category"]
        for product in products.values()
    }

    return {
        "products": products,
        "categories": categories,
        "total_products": len(products)
    }

batches = [
    [
        (101, " Electronics ", 100),
        (102, "FOOD", 50),
        (103, "Clothing", None)
    ],
    [
        (104, " food ", 200),
        (105, "BOOKS", -10),
        (106, "Electronics", 0)
    ],
    [],
    [
        (101, "electronics", 150),
        (107, " Books ", 300),
        (108, None, 100)
    ]
]

result = process_products(batches)

assert result["products"][101]["price"] == 150
assert result["products"][102]["category"] == "food"
assert result["products"][106]["price"] == 0

assert 103 not in result["products"]
assert 105 not in result["products"]
assert 108 not in result["products"]

assert result["categories"] == {
    "electronics", "food", "books"
}

assert result["total_products"] == 5

assert process_products([]) == {
    "products": {},
    "categories": set(),
    "total_products": 0
}

print("All tests passed!")