def tile_floor(n):
    """Return the number of ways to tile a 2-by-n floor."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer")

    if n <= 1:
        return 1

    two_back = 1
    one_back = 1

    for width in range(2, n + 1):
        current = one_back + two_back
        two_back = one_back
        one_back = current

    return one_back


if __name__ == "__main__":
    for width in (0, 1, 2, 3, 5, 10):
        print(f"{width} -> {tile_floor(width)}")
