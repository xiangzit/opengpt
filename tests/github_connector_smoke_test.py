"""GitHub connector read/write smoke test."""

def connector_smoke_test() -> str:
    """Return a stable marker used to verify repository file read-back."""
    return "github-read-write-ok"


if __name__ == "__main__":
    result = connector_smoke_test()
    assert result == "github-read-write-ok"
    print(result)
