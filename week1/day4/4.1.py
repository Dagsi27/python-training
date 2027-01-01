def create_import_config(file_path: str, /, table_name: str, *, delimiter: str, encoding: str)-> dict[str, str]:
    return {
        "file_path": file_path,
        "table_name": table_name,
        "delimiter": delimiter,
        "encoding": encoding
    }

result = create_import_config(
    "energy.csv",
    "measurements",
    delimiter=";",
    encoding="utf-8"
)

""" Show Error
result = create_import_config(
    file_path="energy.csv",
    table_name="measurements",
    delimiter=";",
    encoding="utf-8"
)

result = create_import_config("energy.csv", "measurements", ";", "utf-8")
"""

assert result["file_path"] == "energy.csv"
assert result["table_name"] == "measurements"
assert result["delimiter"] == ";"
assert result["encoding"] == "utf-8"

result = create_import_config(
    "bank.csv",
    table_name="transactions",
    encoding="utf-8",
    delimiter=","
)

assert result["table_name"] == "transactions"

print("All tests passed!")