"""Measure the engine in isolation, excluding input construction."""

import argparse
import csv
import sys
from statistics import median
from timeit import Timer

from kaplo import critical_thinking


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(["alphabet", "code_points", "calls_per_trial", "trials", "median_us"])
    trials = 3 if args.quick else 7
    budget = 100_000 if args.quick else 2_000_000
    for alphabet, symbol in (("ASCII", "x"), ("Hebrew", "א")):
        for size in (0, 100, 1_000, 10_000, 100_000, 1_000_000):
            text = symbol * size
            calls = max(1, budget // max(100, size))
            timer = Timer(lambda: critical_thinking(text))
            samples = timer.repeat(repeat=trials, number=calls)
            output.writerow([alphabet, size, calls, trials, f"{median(samples)*1e6/calls:.3f}"])


if __name__ == "__main__":
    main()
