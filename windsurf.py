from collections import Counter


def find_duplicates(items):
    """Return list of elements appearing more than once, in first-seen order."""
    counts = Counter(items)
    seen = set()
    out = []
    for x in items:
        if counts[x] > 1 and x not in seen:
            seen.add(x)
            out.append(x)
    return out


if __name__ == "__main__":
    print(find_duplicates([1, 2, 3, 2, 1, 5]))
    print(find_duplicates(["a", "b", "a", "c", "c", "c"]))
    print(find_duplicates([1, 2, 3]))
    print(find_duplicates([]))
