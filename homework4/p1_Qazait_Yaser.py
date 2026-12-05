"""Generate pseudorandom numbers with a linear congruential generator."""

MODULUS = 2**32
MULTIPLIER = 22695477
INCREMENT = 1


def next_value(value):
    """Calculate the next value in the sequence."""
    return (MULTIPLIER * value + INCREMENT) % MODULUS


class RndSeq:
    """Generate n values, or continue indefinitely if n is negative."""

    def __init__(self, x0, n):
        self.value = x0
        self.remaining = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.remaining == 0:
            raise StopIteration

        self.value = next_value(self.value)
        if self.remaining > 0:
            self.remaining -= 1

        return self.value


def rnd_gen(x0, n):
    """Yield the same sequence as RndSeq."""
    value = x0
    while n != 0:
        value = next_value(value)
        yield value

        if n > 0:
            n -= 1


def main():
    """Print ten values from each implementation using seed 2."""
    print("RndSeq:", list(RndSeq(2, 10)))
    print("rnd_gen:", list(rnd_gen(2, 10)))


if __name__ == "__main__":
    main()