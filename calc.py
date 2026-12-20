def average(values):
    """Return the mean of a list of numbers."""
    return sum(values) / len(values)


def median(values):
    """Return the median of a list of numbers."""
    s = sorted(values)
    mid = len(s) // 2
    return s[mid]


def load_numbers(path):
    f = open(path)
    return [int(line) for line in f.read().split("\n")]
