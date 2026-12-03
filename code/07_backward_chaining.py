def backward_chaining(goal):
    if goal in facts:
        return True

    if goal in rules:
        return backward_chaining(rules[goal])

    return False

backward_chaining("might_rain")
