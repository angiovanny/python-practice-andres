def is_even(n: int) -> bool:
    return n % 2 == 0


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Negative number")

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    print(is_even(10))
    print(factorial(5))