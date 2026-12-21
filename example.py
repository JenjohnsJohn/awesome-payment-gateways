def fulfilled(events):
    return sorted({order for event, order, state in events
                   if state == "succeeded"})


if __name__ == "__main__":
    assert fulfilled([("e1","o1","pending")]) == []
    assert fulfilled([("e1","o1","succeeded")] * 2) == ["o1"]
    assert fulfilled([("e1","o1","succeeded"), ("e2","o1","succeeded")]) == ["o1"]
    print("All examples passed")
