# 01 · Why do two Hadamard gates undo each other?

A qubit has amplitudes a and b for states |0⟩ and |1⟩. Measuring in this basis gives probabilities |a|² and |b|², which sum to 1.

The Hadamard gate maps (a, b) to ((a + b)/√2, (a − b)/√2).

| Starting from 0 | Amplitudes | Probability of measuring 1 |
| --- | --- | --- |
| No gate | (1, 0) | 0 |
| One H | (1/√2, 1/√2) | ½ |
| Two H gates | (1, 0) | 0 |

The second gate subtracts equal amplitudes for outcome 1. They cancel, an example of destructive interference. This requires leaving the qubit unmeasured between gates.

**Try it** · In the [lab](../labs/01_qubits.py), change the starting amplitudes to (0, 1). Predict which outcome disappears after two gates.
