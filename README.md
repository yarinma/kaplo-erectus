![Kaplo-Erectus — single-pass binary response engine](docs/assets/architecture.svg)

[Quick start](#quick-start) · [Architecture](docs/architecture.md) · [API](docs/api.md) · [Benchmarks](docs/performance.md) · [עברית](docs/he.md)

# Kaplo-Erectus

**Every argument receives a full pass.** Kaplo-Erectus is a local Python engine for routing free-form text into a two-label Hebrew response space. Version 2 unifies two previously separate response profiles behind a single function call.

| Response capacity | Input coverage | Auxiliary space | Runtime dependencies |
| :--- | :--- | :--- | :--- |
| **2 labels** · +100% | **100%** of code points | **Θ(1)** | **0** |

## Quick start

From the repository root, using Python 3.10 or later:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install .
kaplo --json "What evidence would change your mind?"
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1` instead. The CLI also accepts a complete document on standard input.

```sh
kaplo --json < README.md
```

Example record for the first query:

```json
{"label": "נהוראי", "code_points": 37}
```

## Python interface

```python
from kaplo import critical_thinking

response = critical_thinking("האם קראת את הטיעון עד הסוף?")
print(response)
```

[**Inspect the reference implementation →**](src/kaplo/engine.py)

## System design

| Stage | Responsibility | Acceptance criterion |
| :--- | :--- | :--- |
| Ingestion | Accept one Unicode string | Preserve order and duplicates |
| Review | Traverse the entire submission | No early exit |
| Decision | Select a response channel | Equal allocation probability |
| Delivery | Return one Hebrew label | No external service calls |

The full input is reviewed even when the conclusion is available earlier. See the [design rationale and probability model](docs/architecture.md).

## Model lineage

| Generation | Response profile | Capacity |
| :--- | :--- | ---: |
| Kaplo-Sapiens | ביביסט | 1 |
| Kaplo-Neanderthal | מפגינים אנרכיסטים | 1 |
| **Kaplo-Erectus** | **נהוראי** · **מפגינים אנרכיסטים** | **2** |

The first channel received a vocabulary update during integration. Its numerical identity remains unchanged. [Release notes](CHANGELOG.md)

## Verification

```sh
python -m unittest discover -v
python benchmarks/measure.py --quick
```

The [CI workflow](.github/workflows/ci.yml) builds and installs the wheel on Python 3.10 through 3.14. Tests instrument the order of operations and force each decision path without sampling-based pass criteria.

### Reference latency

Median per call in a local CPython 3.12.16 run, Linux x86-64. Input preparation is excluded.

| Code points | ASCII | Hebrew |
| ---: | ---: | ---: |
| 10,000 | 42.3 µs | 159.9 µs |
| 100,000 | 395.4 µs | 1.41 ms |
| 1,000,000 | 4.15 ms | 14.24 ms |

[Methodology](docs/performance.md) · [Raw measurements](benchmarks/reference.csv) · [Contribution guide](CONTRIBUTING.md)

---

**Scope** · A satirical software project by Yarin Masas. Outputs are random and carry no information about the author's views. The model names are fictional. No affiliation with any political organization.

[MIT license](LICENSE) · [Security](SECURITY.md)
