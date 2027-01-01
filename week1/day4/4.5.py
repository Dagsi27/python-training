from typing import Any

DEFAULTS = {
    "batch_size": 1000,
    "retry": 3,
    "timeout": 30,
    "validate": True
}


def create_pipeline_config(
    source: str,
    /,
    target: str,
    **kwargs: Any
) -> dict[str, Any]:
    return {
        **DEFAULTS,
        **kwargs,
        "source": source,
        "target": target,
    }

config = create_pipeline_config("csv", "postgres")

assert config["batch_size"] == 1000
assert config["retry"] == 3
assert config["timeout"] == 30
assert config["validate"] is True

config2 = create_pipeline_config(
    "api",
    target="azure",
    batch_size=500,
    retry=5,
    validate=False,
    encoding="utf-8"
)

assert config2["source"] == "api"
assert config2["target"] == "azure"
assert config2["batch_size"] == 500
assert config2["retry"] == 5
assert config2["validate"] is False
assert config2["encoding"] == "utf-8"
v
assert config["batch_size"] == 1000

print("All tests passed!")