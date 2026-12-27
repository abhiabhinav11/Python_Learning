# Decorator function: takes another function (`func`) as an argument
def make_pretty(func):
    # Inner wrapper function that adds extra behavior before/after `func` runs
    def inner():
        # Extra pre-step ("decorated" behavior) that runs before the original function
        print("I got decorated")
        # Calls the original function that was passed into `make_pretty`
        func()

    # Returns the `inner` function (not calling it yet) so it can replace `func`
    return inner


# `@make_pretty` is shorthand for: ordinary = make_pretty(ordinary)
@make_pretty
def ordinary():
    print("I am ordinary")


# Calling `ordinary()` actually runs `inner()`, which prints:
# 1) "I got decorated"
# 2) "I am ordinary"
ordinary()