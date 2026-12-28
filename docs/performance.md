[Overview](../README.md) / Performance

# Reproducing the measurements

Install the package according to the [quick start](../README.md#quick-start). Run from the root on an otherwise idle machine.

```sh
python benchmarks/measure.py > local.csv
```

The [reference CSV](../benchmarks/reference.csv) was collected with CPython 3.12.16 on Linux x86-64. The harness preallocates each string and times seven batches with Python's monotonic timeit clock. Each row reports the median batch duration divided by calls per batch in microseconds. Use `--quick` for a three-trial smoke run.

The two workloads repeat a single code point, either Latin x or Hebrew aleph. They isolate traversal from input construction. Timing includes the final draw and excludes interpreter startup, command parsing, I/O and serialization. Absolute timings vary by machine.

Large inputs show approximately proportional growth. Timings alone cannot establish full coverage. The instrumented iterator in the [test suite](../tests/test_engine.py) records every visit and checks that the decision follows exhaustion.
