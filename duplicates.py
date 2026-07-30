def find_duplicates(lst):
    """
    Return a list of elements that appear more than once in `lst`.
    Each duplicate appears once, in order of first appearance.
    """
    from collections import Counter
    counts = Counter(lst)
    seen = set()
    duplicates = []
    for x in lst:
        if counts[x] > 1 and x not in seen:
            duplicates.append(x)
            seen.add(x)
    return duplicates


if __name__ == "__main__":
    tests = [
        ([1, 2, 2, 3, 3, 3, 4], [2, 3]),
        (["a", "b", "a", "c", "b"], ["a", "b"]),
        ([], []),
        ([1, 2, 3], []),
        ([1, 1, 1, 1], [1]),
    ]
    for inp, expected in tests:
        out = find_duplicates(inp)
        print(f"{inp} -> {out} (expected {expected})")
