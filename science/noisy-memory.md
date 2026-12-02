# Resets and dephasing of the retained memory

Consider odd $`k\ge 3`$ fixed. Within a block the sign vector has probability $`2^{-k}(1+\eta\mu\prod_j s_j)`$. The same unknown hypothesis $`\eta\in\{+1,-1\}`$ applies to every block and $`0\lt\mu\le1`$ is fixed. A call inserts $`e^{-is_j\theta Z/2}`$, and draws in different blocks are independent. All calls count toward the resource cost. The controls, encoding, recovery and terminal readout are ideal. The two boundary noise models below apply after a completed block and before the next one.

Write $`c=\cos(\theta/2)`$, $`b=\sin(\theta/2)`$, $`\beta=|\sin\theta|^k`$ and

```math
q=\sum_{m=(k+1)/2}^{k}\binom{k}{m}c^{2(k-m)}b^{2m}.
```

The quantity $`q`$ is the total weight of the higher-weight histories across complementary pairs of rotation histories. In particular, $`q=\Theta(\theta^{k+1})`$ as $`\theta\downarrow0`$.

## Boundary noise models

| Model | Quantum systems that can enter subsequent controls |
| --- | --- |
| Flagged full reset of probability $`p`$ | Independently at every boundary, a public flag announces whether every active quantum register will be erased. The controller can read out registers before a flagged reset and keep classical records. The reset replaces the active state by a fixed state independent of the input. |
| Dephasing with strength $`p`$ | At most one qubit is retained across each boundary. The qubit undergoes $`\mathcal D_p=(1-p)\mathrm{id}+p\Delta_X`$, where $`\Delta_X`$ is complete dephasing in the $`X`$ basis. It has no flag. Fresh workspace inside each block and arbitrary classical records are allowed. |

Either model allows an archive of quantum outputs that can be measured jointly at the end. Archived registers cannot enter later controls. In the dephasing model, the single live qubit is the only quantum register that can return as input to a later block.

For fixed worst-case error in $`(0,1/2)`$, the optimal deterministic budget of blocks in either model is

```math
N_\star(\theta,p)=
\Theta\!\left(\frac{1}{q+\beta^2/\max\{p,\beta\}}\right).
```

The bounds are uniform in $`0\le p\le1`$ for sufficiently small $`\theta\gt0`$, with constants depending on $`k`$, $`\mu`$ and the error target. At $`p\lesssim\theta^k`$ the coherent block count is $`\Theta(\theta^{-k})`$. At $`p\gtrsim\theta^{k-1}`$ the fresh-probe count is $`\Theta(\theta^{-(k+1)})`$. The intermediate regime has count $`\Theta(p\theta^{-2k})`$.

## Converse for flagged resets

A purified tester expands every rotation into its identity and $`Z`$ terms. Pair each lower-weight history $`S`$ with its complement $`S^c`$. The parity law removes cross terms between different pairs and weights the cross term within each pair by $`\eta\mu`$. Assign a distinct purification flag to each pair and write the pure-parity isometry as $`A+\eta B`$, where $`A`$ collects the lower-weight histories and $`B`$ the higher-weight histories. Each individual history is an isometry up to its scalar coefficient. Consequently

```math
A^\dagger A=(1-q)I,\qquad B^\dagger B=qI,\qquad
A^\dagger B+B^\dagger A=0,\qquad
\|A^\dagger B\|\le 2^{k-1}|cb|^k=\beta/2.
```

At general $`\mu`$ use $`\lvert0\rangle(A+\eta\mu B)+\lvert1\rangle\sqrt{1-\mu^2}B`$ as in the [hard-reset converse](converse.md). Purification includes measurements, classical feedback and an untouched reference. If $`d_j`$ is the norm of the difference between the two purified vectors after $`j`$ coherent blocks, expansion of their overlap gives

```math
d_{j+1}^2\le d_j^2+4\mu^2q+2\mu\beta d_j,\qquad
d_j\le 2\mu\sqrt{jq}+j\mu\beta.
```

For the recurrence, the real diagonal expectation of $`B^\dagger A-A^\dagger B`$ vanishes, so its contribution to the real overlap is bounded by its norm times $`d_j`$. The second bound follows by induction from $`d_0=0`$. A segment of length $`\ell`$ thus has root fidelity at least $`1-\mu^2(4\ell q+\ell^2\beta^2)`$, using $`1-\operatorname{Re}\langle\psi_+|\psi_-\rangle=d_\ell^2/2`$ and monotonicity under discarding purification registers.

Give the tester the entire reset mask in advance. For a fixed mask, let $`\ell_1,\ell_2,\ldots`$ be the lengths of the segments between resets, including the initial and terminal segments. Even with readouts before the resets, active quantum memory cannot connect two segments. Conditioned on a fixed classical transcript through the preceding segments, the new active input has a common preparation in both hypotheses and the old archive is untouched. The root fidelity of the joint classical record and archive is therefore at least the product of the segment lower bounds clipped at zero. This follows by the direct-sum formula for root fidelity of classical records and the product formula for the quantum outputs conditioned on a fixed record. The final collective measurement cannot increase distinguishability.

Average the fidelity loss over the common reset mask. The second moment of the segment lengths obeys

```math
\mathbb E\sum_j\ell_j^2
=N+2\sum_{h=1}^{N-1}(N-h)(1-p)^h\le \frac{2N}{p}
\qquad (p>0),
```

because two blocks at distance $`h`$ lie in the same segment exactly when all $`h`$ separating boundaries survive. The total root fidelity deficit is at most $`\mu^2(4Nq+2N\beta^2/p)`$. A fixed testing advantage forces a root fidelity deficit bounded away from zero, giving $`N=\Omega(1/(q+\beta^2/p))`$ at fixed $`\mu`$.

For every $`p`$, including zero, the unrestricted tester also needs $`N=\Omega(1/\beta)`$. Replacing the hypothesis in one block changes the output by at most $`\mu\beta`$ in half trace distance. Indeed, the block channel difference inserts $`(\mathcal U_+-\mathcal U_-)/2`$ in all $`k`$ slots and has an overall factor of $`2\mu`$. Each signed map has diamond norm $`|\sin\theta|`$, and the intermediate controls are contractive. A hybrid across blocks yields a total half trace distance at most $`N\mu\beta`$. The two lower bounds give the stated law at fixed $`\mu`$, using $`q=O(\beta)`$.

## Achievability for flagged resets

A fresh experiment in every block gives the $`O(1/q)`$ branch. Send one carrier initialized in $`|+\rangle`$ through each slot and project the output onto one of the subspaces spanned by a history basis string and its complement. Filter the larger amplitude down to the smaller one inside the identified pair. The filter succeeds with overall probability $`2q`$. At pure parity the two balanced outputs are orthogonal. At fixed softer bias, the conclusive outcomes have sign mean $`\eta\mu`$. Each failed filter still consumes the full block.

For the coherent branch, encode one logical qubit in the phase-flip repetition code with basis $`|+\rangle^{\otimes k},|-\rangle^{\otimes k}`$. Send one carrier through each slot, measure the $`X_jX_{j+1}`$ syndromes and correct the lower-weight history. The logical $`X`$-basis coherence is multiplied after one block by

```math
z_\eta=1-2q-i\eta\mu g,\qquad
g=2(cb)^k\binom{k-1}{(k-1)/2}=\Theta(\beta).
```

The cross term is imaginary for odd $`k`$. Its coefficient follows from $`\sum_{m=0}^{(k-1)/2}(-1)^m\binom{k}{m}=(-1)^{(k-1)/2}\binom{k-1}{(k-1)/2}`$. A single logical qubit can be decoded between blocks and re-encoded for the next one.

Use disjoint groups of $`L=\max\{1,\lfloor a/\max(p,\beta)\rfloor\}`$ blocks with a sufficiently small fixed $`a>0`$. Start each group with a fresh logical state. If a reset occurs at an internal boundary, record score zero for that group and still charge all of its blocks. Otherwise perform the Ramsey quadrature readout at its end. The probability of an uninterrupted group is $`(1-p)^{L-1}`$, bounded below by a positive constant with this choice of $`L`$. Also $`Lq=o(1)`$ and $`L|\arg z_\eta|=O(a)`$. The signed score has mean of magnitude $`\Theta(L\beta)`$ and the mean signs are opposite under the two hypotheses. A bounded-score test over $`O(1/(L\beta)^2)`$ groups uses $`O(1/(L\beta^2))`$ blocks. Taking the smaller block budget of the two branches gives the upper bound.

## Single-qubit dephasing

The flagged-reset model simulates the unflagged dephasing model with one live qubit. On a reset boundary, measure the retained qubit in the $`X`$ basis before erasing it and prepare the observed eigenstate afterward. Keep the outcome and the reset flag private from the simulated tester. This implements complete dephasing on the live qubit even when it is correlated with an untouched archive. With probability $`1-p`$ there is no boundary operation. The flagged-reset converse thus applies to the unflagged model.

The repetition protocol gives a direct upper bound without access to flags. Decode the logical carrier to the one live qubit, in the basis where its $`X`$ eigenbasis matches the memory dephasing basis. Within a group of $`L`$ blocks the coherence multiplier is exactly

```math
(1-p)^{L-1}z_\eta^L.
```

Thus the same Ramsey quadrature gives mean separation of order $`L\beta`$, with no discarded groups. The fresh per-block filter remains available.

These results concern independent boundary noise applied at a known rate. Dephasing one wire in a laboratory with another live noiseless memory does not enforce the lifetime bound. Noise during encoding, syndrome extraction and the slot controls lies outside both models.
