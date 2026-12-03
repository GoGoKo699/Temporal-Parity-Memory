# Fresh parity probes with one surviving endpoint

The [fresh-probe protocol](protocols.md#fresh-complementary-pair-measurement) reads the complementary histories in a single block. Suppose instead that the $`k`$ independently prepared probes lie on an open line and only a known endpoint remains available at readout. Apply a unitary circuit on disjoint nearest-neighbor pairs after all the signed rotations and before loss. The model allows local gates and a terminal endpoint measurement. The erasures are input-independent and occur together at the end. There are no ancillas, intermediate measurements, or quantum feedback between blocks.

## Full-probe benchmark

Write $`b`$ for the sign-product mean, so the sign law is $`2^{-k}(1+b\prod_j s_j)`$. The binary hypotheses in the [original model](model.md) correspond to $`b=\pm\mu`$. The local information here is for $`b`$ at $`b=0`$, with supplied angle $`0<\theta<\pi/2`$. The fresh block after sign averaging is

```math
\rho_b = \left(\frac{I+\cos\theta\,X}{2}\right)^{\otimes k}+
           b\,\frac{\sin^k\theta}{2^k}\,Y^{\otimes k}.
```

In the $`X`$-history basis, let $`p=\sin^2(\theta/2)`$ and $`w_j=(1-p)^{k-j}p^j`$. The baseline weights of every complementary history pair of sizes $`j`$ and $`k-j`$ are $`w_j`$ and $`w_{k-j}`$. Its bias derivative is off-diagonal with modulus $`\sqrt{w_jw_{k-j}}`$. Measure the pair label, then the equal superpositions with the known relative phase that resolves this off-diagonal term. The two unconditional probabilities in that pair are $`(w_j+w_{k-j})/2\pm b\sqrt{w_jw_{k-j}}`$. The two-outcome measurement realizes the symmetric logarithmic derivative in each pair and attains the Fisher information of the full block. Thus at $`k=2r+1`$ the unrestricted fresh-probe benchmark is

```math
J_{\mathrm{full}}(k,\theta)=
\sum_{j=0}^{r}\binom{k}{j}\frac{4w_jw_{k-j}}{w_j+w_{k-j}}.
```

This is the complementary-string decomposition used by Bennett, Mor and Smolin. The least imbalanced pairs with $`j=r`$ determine the leading term $`4\binom{k}{r}(\theta^2/4)^{r+1}`$. The orders at $`k=3`$ and $`k=5`$ are $`\theta^4`$ and $`\theta^6`$, with coefficients $`3/4`$ and $`5/8`$. [Related work](../references/RELATED_WORK.md#parity-states-and-conclusive-readout)

## Endpoint readout

| Probes | Pair layers | Fixed circuit information | Best Clifford | Full-probe information to leading order |
| --- | --- | --- | --- | --- |
| 3 | 2 | $`\sin^4\theta/4`$ | $`\sin^6\theta`$ | $`3\theta^4/4`$ |
| 5 | 4 | $`\sin^8\theta/4`$ | $`\sin^{10}\theta`$ | $`5\theta^6/8`$ |

In the $`X`$-history coordinates, the inward sweep uses a phase rotation on the right wire followed by a CNOT from left to right. On each edge it moves the product of the two $`Y`$ factors onto the left wire, up to a sign, and keeps the diagonal history probabilities there. The last gate lets an endpoint click select $`|11\rangle`$ and $`(|01\rangle+|10\rangle)/\sqrt{2}`$ on the final pair. At zero bias the click probability is $`p`$ and its absolute derivative is $`\sin^k\theta/4`$. Since $`p(1-p)=\sin^2\theta/4`$, the circuit achieves $`\sin^{2k-2}\theta/4`$ using gates fixed independently of $`\theta`$.

At three sites the two-layer circuit attains the full-probe exponent. At five sites every four-layer endpoint circuit has Fisher information $`O(\theta^8)`$, including circuits chosen using the supplied angle. At depth four the endpoint's causal path uses edges 45, 34, 23 and 12 in that order on the line numbered from the survivor. The proof uses the overlap of a pulled-back endpoint event with the vacuum and single-excitation histories. These histories contribute at least order $`\theta^2`$ times their event weight to its baseline probability. The squared parity slope is bounded by order $`\sin^{10}\theta`$ times the same event weight. The displayed construction makes the order sharp. Fewer than $`k-1`$ layers leave some input outside the endpoint's backward cone, so the bias derivative vanishes. The [sister proof](https://github.com/GoGoKo699/Quantum-Parity-Under-Erasure/blob/main/science/04-weak-parity-endpoint.md) gives the exact circuits, the Clifford comparison, and the depth-four bound.

Each row reports information per attempted block. The endpoint click and the no-click are both counted, and each uses all $`k`$ physical queries. Divide the table entries by $`k`$ to express information per query. The full-probe measurement also counts every label and its outcome. The endpoint depth comparison acts within one fresh block. The [coherence-time law](model.md#main-result) concerns a distinct resource and allows a decoded qubit to enter later queries within an epoch.
