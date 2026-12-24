def validate(record):
    assert isinstance(record["diagnosis"], list)
    assert all(m["name"] for m in record["medications"])
    assert record["follow_up"] is None or isinstance(record["follow_up"], str)
    assert isinstance(record["summary"], str)
    return record
