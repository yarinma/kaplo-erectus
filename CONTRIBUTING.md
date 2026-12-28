# Contributing

Start with the [development setup](README.md#quick-start). After edits, reinstall with `python -m pip install .` and run `python -m unittest discover -v`.

Keep the public function signature stable, the candidate pool balanced and the runtime dependency list empty. Any change to the number of response channels requires a hardware impact assessment.

For performance changes, attach the output of `python benchmarks/measure.py` with your Python version and platform. Tests should control the random draw rather than require a specific result from a real draw.
