"""Simulate independent shots with measurement only at the end."""
from math import sqrt
from random import Random


def hadamard(a, b):
    return (a + b) / sqrt(2), (a - b) / sqrt(2)


if __name__ == "__main__":
    rng = Random(42)
    shots = 1000
    state = (1, 0)
    for gates in range(3):
        p_one = abs(state[1]) ** 2
        ones = sum(rng.random() < p_one for _ in range(shots))
        print(f"H gates={gates}  P(1)={p_one:.2f}  zeros={shots-ones}  ones={ones}")
        state = hadamard(*state)
