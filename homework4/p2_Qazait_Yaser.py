"""Demonstrate functional tools with pseudorandom sequences."""

from functools import reduce
from itertools import filterfalse, islice

from p1_Qazait_Yaser import rnd_gen


def gen_rndtup(m):
    """Yield ordered pairs of pseudorandom integers below m."""
    values = rnd_gen(1, -1)
    while True:
        a = next(values) % m
        b = next(values) % m
        yield min(a, b), max(a, b)


def main():
    """Print results for parts a through e."""
    # Part a: Show the first eight pairs from the generator.
    print("a)", list(islice(gen_rndtup(10), 8)))

    # Part b: Keep pairs whose sum is at least six.
    qualifying_pairs = filterfalse(
        lambda pair: sum(pair) < 6,
        gen_rndtup(10),
    )
    print("b)", list(islice(qualifying_pairs, 8)))

    # Part c: Combine two sequences and keep pairs where a <= b.
    first = (value % 101 for value in rnd_gen(1, -1))
    second = (value % 101 for value in rnd_gen(2, -1))
    ordered_pairs = ((a, b) for a, b in zip(first, second) if a <= b)
    print("c)")
    for pair in islice(ordered_pairs, 8):
        print(pair)

    # Part d: Find the first ten values divisible by thirteen.
    bounded_values = map(lambda value: value % 101, rnd_gen(1, -1))
    multiples = filter(lambda value: value % 13 == 0, bounded_values)
    print("d)", list(islice(multiples, 10)))

    # Part e: Add the first ten qualifying pairs component by component.
    qualifying_pairs = filter(lambda pair: sum(pair) >= 5, gen_rndtup(10))
    first_ten = islice(qualifying_pairs, 10)
    totals = reduce(
        lambda left, right: tuple(map(sum, zip(left, right))),
        first_ten,
        (0, 0),
    )
    print("e)", totals)


if __name__ == "__main__":
    main()