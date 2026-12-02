# Verification

Run the verifier from the repository root with Python 3.10 or later and NumPy.

```bash
python verification/verify.py
```

The suite uses a fixed random seed and checks the following parts of the analysis.

| Check | Finite coverage |
| --- | --- |
| Repetition recovery | 72 comparisons between physical rotations followed by syndrome recovery and the closed-form logical multiplier, for odd block lengths 3, 5 and 7 |
| Fresh-probe measurement | 144 full-attempt sign and erasure distributions for block lengths 2 through 7, including even-weight ties, pure parity, partial bias and zero bias |
| Paired-history representation | 96 three-block schedules with a qubit and a memory qubit. Explicit sign mixtures agree with the paired isometries. The tests also check the overlap operator and the hybrid and epoch bounds |
| Reset-cap rate | 168 comparisons of the fresh or coherent protocol with the hard-reset rate expression around the two crossover scales |
| Flagged resets | Exact mask enumeration for 45 combinations of block count and reset probability, including the segment second moment and the longest-run probabilities |
| Single-qubit dephasing | 60 comparisons with local measure-and-reprepare on a live qubit correlated with an untouched archive and 120 checks of repeated logical coherence |
| Noisy-memory rate | 84 numerical comparisons of the fresh or coherent protocol with the stated rate around the hazard crossovers |

The suite also checks the Ramsey contrast by directly averaging the phases from all sign strings at each tested length and angle. The random schedules contain interleaved joint unitaries in a four-dimensional laboratory. The analytic converse covers general allowed testers and arbitrary reset schedules.
