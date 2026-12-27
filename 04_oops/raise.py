# Runs normally and prints 10
print(5 + 5)

# Runs normally and prints 10
print(5 + 5)

# `raise` intentionally triggers an exception right here.
# Because there is no `try...except` block catching it, Python stops
# execution immediately and prints a traceback with `IndexError`.

# raise IndexError()

# These lines are NEVER reached because `raise` interrupted the program above
print(5 + 5)
print(5 + 5)


def get_item(items: list, index: int):
    # Validate the index and intentionally raise `IndexError` with a clear message
    if index < 0 or index >= len(items):
        raise IndexError(f"Index {index} is out of range for list of length {len(items)}.")
    return items[index]


colors = ["red", "green", "blue"]

# Valid call: prints "green"
print(get_item(colors, 1))

# Handling the raised `IndexError` instead of letting the program crash
try:
    print(get_item(colors, 5))  # Triggers `raise IndexError(...)` inside `get_item`
except IndexError as e:
    # Execution jumps here as soon as the error is raised
    print("Caught an error:", e)

# Program continues smoothly after handling the exception
print("Program finished cleanly.")