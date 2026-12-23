"""Introductory algorithms with explicit edge cases."""


def binary_search(values, target):
    """Return index in an ascending sorted sequence, or -1."""
    left, right = 0, len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


def fibonacci(count):
    """Return the first count Fibonacci numbers."""
    if count < 0:
        raise ValueError("count must not be negative")
    result = []
    a, b = 0, 1
    for _ in range(count):
        result.append(a)
        a, b = b, a + b
    return result


if __name__ == "__main__":
    print("binary_search:", binary_search([1, 3, 5, 7], 5))
    print("fibonacci:", fibonacci(10))
