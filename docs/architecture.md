[Overview](../README.md) / Architecture

# Decision policy

**Status** · Accepted  |  **Version** · 2.0  |  **Owner** · Yarin Masas

## 01 · Review completeness

A submission is a Python string of length *n*. The engine visits all *n* Unicode code points in order. No routing decision occurs before iterator exhaustion. Empty submissions satisfy this condition immediately.

Retaining the loop is a deliberate design decision. Removing it preserves the output distribution but violates the review requirement. The [traversal probe](../tests/test_engine.py) checks this distinction.

## 02 · Channel allocation

| Channel | Label | Probability per call |
| ---: | :--- | ---: |
| 0 | מפגינים אנרכיסטים | ½ |
| 1 | נהוראי | ½ |

The channel numbers are logical identifiers, independent of list position. Both labels occur exactly once in the candidate pool. Python's uniform choice operation receives the same pool for every submission.

For a fixed argument *x*, assuming an independent uniform draw,

$$P(Y=0 \mid X=x) = P(Y=1 \mid X=x) = \tfrac{1}{2}.$$

Consequently the output entropy is one bit and the mutual information between argument and label is zero. The distinction matters. A high-entropy response stream can convey exactly zero information about the question.

This guarantee concerns the label alone. Runtime and the optional CLI length field depend on the input. A finite run can contain unequal numbers of labels.

## 03 · Resource model

The loop performs exactly *n* body iterations. The final selection from a fixed pair has constant expected cost. Total expected time is Θ(n + 1), including the empty case. Auxiliary storage stays constant. One bit describes the choice between labels. The interpreter, strings and random generator require additional memory.

## 04 · Rejected alternatives

| Proposal | Review outcome |
| :--- | :--- |
| Return immediately | Fails full traversal |
| Cache decisions | Prevents reconsideration |
| Introduce a third label | Exceeds the one-bit channel budget |
| Use the argument | Changes the statistical contract |
