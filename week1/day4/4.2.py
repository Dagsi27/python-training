
def create_pipeline_config():
    pass

config = create_pipeline_config("csv", "postgres")

assert config["source"] == "csv"
assert config["target"] == "postgres"
assert config["batch_size"] == 1000
assert config["retry"] == 3
assert config["validate"] is True
assert config["columns"] == []

config2 = create_pipeline_config(
    "api",
    target="azure",
    batch_size=500,
    retry=5,
    validate=False,
    columns=["id", "amount"]
)

assert config2["batch_size"] == 500
assert config2["retry"] == 5
assert config2["validate"] is False
assert config2["columns"] == ["id", "amount"]

config3 = create_pipeline_config("csv", "postgres")

assert config["columns"] is not config3["columns"]

print("All tests passed!")