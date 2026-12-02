# From error syndromes to temporal parity

A qubit exposed to three weak rotations can pick up a phase from the product of their three hidden signs. Every individual slot uses a fair rotation sign in either noise model. The task is to infer the product bias by controlling the qubits that receive the rotations and measuring the final state. Quantum error correction gives a way to turn the small parity-dependent phase into a new phase of the same logical qubit after each attempted block.

## Read the relevant parts of Preskill

The educational anchor is **John Preskill, *Quantum Information*, Chapter 7, “Quantum Error Correction,” updated March 2026**. The official prepublication chapter is linked from the [Caltech Spring 2026 course page](https://preskill.caltech.edu/ph219/ph219_2026.html). Printed page numbers below are six below the PDF viewer's page numbers. [Official Chapter 7](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf)

| Chapter location | Printed pages | Foundation |
|---|---|---|
| [§7.1](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=7) | 1–4 | Repetition and a check measurement that preserves a superposition within the measured sector. |
| [§7.2](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=10) | 4–8 | Expand a coherent error in operators, represent a channel by an isometry, and use a syndrome to decide a recovery. |
| [§§7.3.1–7.3.3](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=14) | 8–10 | Track which distinctions remain available in the system, a reference, or an environment. |
| [§§7.10.1–7.10.4](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=33) | 27–34 | Use stabilizer commutation to label syndromes and identify a Pauli action on the encoded qubit. |

## Translate the check into the phase basis

A repetition check measures whether two qubits agree in a chosen basis. The checks $`X_jX_{j+1}`$ compare neighbors in the $`X`$ basis, where a physical $`Z_j`$ flips the local basis label. The code has basis $`|+\rangle^{\otimes k},|-\rangle^{\otimes k}`$. Write $`X_L`$ for the logical operator that exchanges these two states. In this convention $`Z_1\cdots Z_k`$ induces $`X_L`$.

For any set of phase flips $`S`$, its syndrome records the boundaries at which membership of $`S`$ changes along the chain. The complement $`\bar S`$ has the same boundaries. For odd $`k`$ one member of each pair has at most $`(k-1)/2`$ flips. Correct the smaller member. The surviving action on the larger member is the all-site word $`Z_1\cdots Z_k`$, so the two histories still differ on the logical qubit after correction.

During slot $`j`$ the query applies $`U_{s_j}=\exp(-is_j\theta Z/2)`$, where $`s_j`$ is the hidden sign and $`\theta`$ is the supplied angle. Send slot $`j`$ to carrier $`j`$ and use $`c=\cos(\theta/2)`$ and $`u=\sin(\theta/2)`$. Each rotation has amplitude $`c`$ for the identity and $`-iu s_j`$ for its phase-flip term. When a check result leaves two candidate histories, their amplitude ratio depends on the product of all the rotation signs. The hypotheses assign means $`\pm\mu`$ to that product.

## Follow a complete three-slot example

Prepare an arbitrary logical state, encode it into three carriers, and pass each through its assigned slot. Measure $`X_1X_2`$ and $`X_2X_3`$. The outcomes divide the histories into four pairs. The last column is the phase flip applied in recovery.

| Syndrome | Histories | Recovery |
|---|---|---|
| $`(+,+)`$ | $`\varnothing,\{1,2,3\}`$ | $`I`$ |
| $`(-,+)`$ | $`\{1\},\{2,3\}`$ | $`Z_1`$ |
| $`(-,-)`$ | $`\{2\},\{1,3\}`$ | $`Z_2`$ |
| $`(+,-)`$ | $`\{3\},\{1,2\}`$ | $`Z_3`$ |

Write $`y=s_1s_2s_3`$. On the first outcome the unnormalized logical operator is $`c^3 I+i y u^3X_L`$. Its probability is $`c^6+u^6`$, independent of $`y`$ and of the encoded state, because the two coefficients are in phase quadrature. Its action on a logical superposition still depends on $`y`$. For each of the three other outcomes, multiplying the branch operator by an irrelevant unit phase puts it in the form $`c^2u I-i y cu^2X_L`$. Their probabilities are also independent of $`y`$.

After summing all four outcomes, the off-diagonal element in the $`X_L`$ eigenbasis is multiplied by

```math
1-2(3c^2u^4+u^6)-4iy(cu)^3.
```

The real departure from one is of order $`\theta^4`$. The imaginary part, which changes sign with the product, is of order $`\theta^3`$. The displayed channel averages over every syndrome. After recovery, decode and retain one logical wire for the next block.

## Connect the example to the resource theorem

Three project-specific steps extend the example.

1. **Identify the whole-block statistic.** Expanding arbitrary sequential control in histories indexed by the slots that supplied a phase-flip term leaves only equal and complementary histories after averaging the hidden signs. This is the origin of the paired histories in the [model](../science/model.md) and of the process-wide bound in the [converse](../science/converse.md).
2. **Choose how to read the same pair.** For a fresh block, separate probes put the two histories on orthogonal labels. A filter balances their amplitudes and exposes a rare conclusive event. With a persistent qubit, correction leaves their relative phase on that qubit. The two strategies have different costs in attempted blocks even though they share the same complementary histories. [Attaining protocols](../science/protocols.md)
3. **Account for a memory reset.** Preskill's recovery formalism supplies the language of isometries and inaccessible environments. The project uses a particular joint purification of the two hypothesis outputs to bound how far they can separate before a reset. Composing that bound with the classical transcript accounts for resets even if earlier output states are saved for a final measurement. [Reset-interval converse](../science/converse.md)

The [30 milestones](MILESTONES.md) connect these steps and state which inputs and resources the theorem assumes. The [finite checks](../verification/README.md) reproduce selected channel identities and small experiments.
