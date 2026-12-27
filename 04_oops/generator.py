# A generator function uses `yield` instead of `return` to produce values one at a time
def numbers():
    yield 1  # Pauses here and yields 1 when requested
    yield 2  # Resumes here on the next step and yields 2
    yield 3
    yield 4
    yield 5


# Calling a generator function returns a generator object (it does NOT run the body yet)
x = numbers()

# `next()` pulls one yielded value at a time and pauses until the next call
print(next(x))  # 1
print(next(x))  # 2
print(next(x))  # 3
print(next(x))  # 4
print(next(x))  # 5

# Calling `next(x)` once all values are exhausted raises `StopIteration`
# (the 6th `print(next(x))` in the screenshot is shown to demonstrate that exception)
# print(next(x))
print("----------")
# A `for` loop automatically calls `next()` behind the scenes and stops cleanly on `StopIteration`
for i in numbers():
    print(i)


from pathlib import Path


# Generator function that yields matching log lines one by one
def error_logs(file_path: str, keyword: str = "ERROR"):
    path = Path(file_path)
    # `with` safely closes the file automatically when iteration finishes or stops
    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if keyword in line:
                # Yield a formatted entry and pause until the next value is requested
                yield f"Line {line_number}: {line.strip()}"


# Creates the generator object; no file lines are read yet
errors = error_logs("server.log", "ERROR")

# Pulls only the first matching error line on demand
# print(next(errors))

# Or iterate through all matching lines cleanly with a `for` loop
for entry in errors:
    print(entry)    