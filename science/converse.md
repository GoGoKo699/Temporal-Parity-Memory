# Converse for a hard memory lifetime

Fix an odd block length $`k=2r+1\geq 3`$, an angle $`0\lt \theta\lt \pi/2`$, and a parity contrast $`0\lt \mu\leq 1`$. The same hidden hypothesis $`\eta\in\{+1,-1\}`$ applies to all blocks. A block has signs $`s=(s_1,\ldots,s_k)`$ drawn from

```math
p_\eta(s)=2^{-k}\left(1+\eta\mu\prod_{j=1}^k s_j\right).
```

The signs are drawn independently from block to block conditional on $`\eta`$. Every strict marginal of the within-block signs is uniform under both hypotheses. Slot $`j`$ applies $`U_{s_j}=\exp(-i s_j\theta Z/2)`$ to one probe qubit. The tester knows $`k,\theta,\mu`$ and may route probes and use arbitrary noiseless operations, ancillas, and feedback within an epoch. One may pad a stopped experiment with dummy attempts and leave its decision unchanged. The decision budget is $`B`$ fully attempted blocks. Each epoch uses at most $`R`$ blocks, with its length selected before that epoch from the available classical transcript. At its end, the tester may store a classical outcome and a passive quantum output. The next epoch starts from a state prepared from its classical history, in product with all previous passive outputs conditional on that history. Passive outputs can participate in a joint final measurement. This reset convention fixes the interfaces used in the converse.

Write $`c=\cos(\theta/2)`$, $`u=\sin(\theta/2)`$, and

```math
a=|\sin\theta|^k,\qquad
q=\Pr\{\mathrm{Bin}(k,u^2)>r\}
  =\sum_{w=r+1}^k \binom{k}{w}c^{2(k-w)}u^{2w}.
```

For fixed $`k`$, $`a=\Theta_k(\theta^k)`$ and $`q=\Theta_k(\theta^{k+1})`$ as $`\theta\to 0`$. Let $`D(\rho,\sigma)=\tfrac12\lVert\rho-\sigma\rVert_1`$ and use the root fidelity $`F(\rho,\sigma)=\lVert\sqrt{\rho}\sqrt{\sigma}\rVert_1`$. With equal priors, the optimal success probability for two available final states is $`(1+D)/2`$.

## Exact single-block distinction

Write $`\mathcal U_s`$ for conjugation by $`U_s`$ and $`\Delta=(\mathcal U_+-\mathcal U_-)/2`$. Half the difference of the two block outputs equals $`\mu`$ times the tester circuit with $`\Delta`$ in all $`k`$ slots. Multilinearity in the inserted maps lets us perform each signed sum $`\tfrac12\sum_{s_j=\pm1}s_j\mathcal U_{s_j}`$ inside its own slot. The map $`\Delta(X)=-icu[Z,X]`$ has diamond norm $`2cu=|\sin\theta|`$. The upper bound follows by the triangle inequality for left and right multiplication by $`Z`$, including on any reference extension. A perpendicular Bloch state attains the bound. Interleaved physical maps are contractions, so any tester, with arbitrary incoming quantum memory and reference and any outgoing quantum and classical record, gives $`D\leq\mu a`$.

Send one $`\lvert+\rangle`$ probe through every slot to attain the bound. Its off-diagonal matrix element is multiplied by

```math
\mathbb E_\eta\!\left[e^{-i\theta\sum_j s_j}\right]
 = (\cos\theta)^k+\eta\mu(-i\sin\theta)^k.
```

For odd $`k`$ the distinguishing contrast is in the Pauli $`Y`$ measurement. Thus the exact one-block optimum is $`D_1=\mu a`$. Replacing complete blocks one at a time and contracting through the remaining controls gives the global bound $`D_B\leq B\mu a`$. This bound also covers testers that retain arbitrary active quantum memory throughout.

## Purified block tester

Implement all within-block controls by common isometries, keeping a purification of any discarded systems or measurement records for analysis. Classical feedback is a control on its deferred record. A history $`x\in\{0,1\}^k`$ replaces the oracle in each slot by $`I`$ or $`Z`$ according to $`x_j`$. The resulting map $`W_x`$ is an isometry from the incoming laboratory register to its purified outgoing register. This remains valid when the incoming register has an arbitrary external reference. Conditional on the sign vector, the laboratory isometry is

```math
\sum_{x\in\{0,1\}^k} \alpha_x\left(\prod_{j=1}^k s_j^{x_j}\right)W_x,
\qquad
\alpha_x=c^{k-|x|}(-iu)^{|x|}.
```

In the sign average, the only surviving history pairs have equal bit strings or complementary bit strings. For each pair choose its unique representative $`x`$ of weight at most $`r`$ and write $`\bar x`$ for its complement. Attach an orthogonal environment flag $`|x\rangle_E`$ for that pair and define

```math
A=\sum_{|x|\leq r}|x\rangle_E\otimes\alpha_x W_x,\qquad
C=\sum_{|x|\leq r}|x\rangle_E\otimes\alpha_{\bar x} W_{\bar x}.
```

A common purification of the two block maps uses an additional two-dimensional environment register $`G`$ and the isometries

```math
V_\eta=|0\rangle_G\otimes(A+\eta\mu C)
             +|1\rangle_G\otimes\sqrt{1-\mu^2}\,C.
```

Tracing $`E,G`$ gives the averaged block output and the correct coefficient $`\eta\mu`$ on the pair cross terms. The flags are auxiliary purification labels. The laboratory has access to the actual probe and instrument outputs specified by its tester, while any artificial flags remain outside subsequent controls and the final decision.

Orthogonality of the flags and $`W_x^\dagger W_x=I`$ imply $`A^\dagger A=(1-q)I`$ and $`C^\dagger C=qI`$. For $`K=C^\dagger A-A^\dagger C`$, the cross overlap is

```math
V_+^\dagger V_-=(1-2\mu^2q)I+\mu K,
\qquad K^\dagger=-K,
\qquad \lVert K\rVert\leq 2\sum_{|x|\leq r}|\alpha_x\alpha_{\bar x}|=a.
```

The last equality uses $`2^{k-1}`$ pairs of product magnitude $`(cu)^k`$. When the incoming state is the same under both hypotheses, its expectation of $`K`$ is purely imaginary. A single fresh block therefore has root fidelity at least $`1-2\mu^2 q`$, even when the tester routes the query adaptively and retains its entire chosen output. In the hard-parity case $`\mu=1`$, separate $`X`$-basis probes give orthogonal histories $`W_x|\mathrm{in}\rangle`$. Each complementary block of the output then contains two pure states with root-overlap contribution $`\big||\alpha_x|^2-|\alpha_{\bar x}|^2\big|`$. Summing over pairs attains $`1-2q`$.

## Coherent epoch

Fix the classical history at an epoch boundary and consider $`t`$ consecutive blocks of that epoch. Purify the common starting state and compose the two block isometries with the tester's common controls. A block may act on the preceding laboratory register, with earlier environment flags carried passively. Let $`|\Psi_\eta^{(j)}\rangle`$ be the resulting normalized vectors after $`j`$ blocks and let $`d_j=\lVert\Psi_+^{(j)}-\Psi_-^{(j)}\rVert`$, with $`d_0=0`$. At any step,

```math
\left|\mathrm{Re}\langle\Psi_+^{(j-1)},K\Psi_-^{(j-1)}\rangle\right|
 \le a d_{j-1}.
```

Indeed, subtract the purely imaginary expectation of the anti-Hermitian $`K`$ in $`\Psi_+^{(j-1)}`$ and apply Cauchy–Schwarz. The cross-overlap identity consequently gives

```math
d_j^2\leq d_{j-1}^2+4\mu^2q+2\mu a d_{j-1}.
```

For $`M_t=\max_{0\leq j\leq t}d_j`$, sum the inequality up to a maximizing index to get $`M_t^2\leq 4t\mu^2q+2t\mu a M_t`$. Solving the quadratic gives $`d_t\leq 2\mu\sqrt{tq}+2t\mu a`$. After tracing inaccessible registers and applying the terminal instrument, the epoch output states obey

```math
1-F_{\rm epoch}\leq\tfrac12 d_t^2
                   \leq 4\mu^2(tq+t^2a^2).
```

The $`tq`$ term comes from the total high-weight mass. The quadratic term measures the coherent accumulation permitted within a single epoch.

## Adaptive composition across resets

For an epoch entered with common classical history $`h`$, let $`p_\eta(b\mid h)`$ be the probability of its announced outcome $`b`$ and $`\sigma_\eta^{h,b}`$ the corresponding archived state. Its classical-quantum root fidelity equals the sum over $`b`$ of the weights

```math
w(h,b)=\sqrt{p_+(b\mid h)p_-(b\mid h)}\,
                     F(\sigma_+^{h,b},\sigma_-^{h,b}).
```

A zero-probability branch has weight zero. When there is no passive archive, the conditional fidelity factor is one. Along a terminal transcript, the archives form a tensor product of the corresponding conditional states. Root fidelity is multiplicative on tensor products and additive over the common orthogonal classical sectors with the indicated probability weights. Thus the terminal root fidelity before the joint decision is the sum of the products of $`w(h,b)`$ along the terminal transcript tree. This description still applies if epoch lengths vary with the earlier outcomes.

Set $`L=4\mu^2(q+Ra^2)`$. An epoch of length $`t\leq R`$ has $`\sum_b w(h,b)\geq 1-Lt`$. If $`LB\lt 1`$, induction from the terminal nodes shows that the sum of weights in a subtree with $`m`$ blocks remaining is at least $`1-Lm`$. At its first node, $`t`$ is known from $`h`$, and the induction step is $`(1-Lt)(1-L(m-t))\geq 1-Lm`$. When $`LB\geq 1`$, the resulting lower bound on root fidelity is vacuous. In both cases the full output satisfies

```math
F_{\rm final}\geq \max(0,1-LB),\qquad
D_{\rm final}\leq\min\!\left\{1,\,B\mu a,\,\sqrt{8\mu^2B(q+Ra^2)}\right\},
```

where the fidelity bound on trace distance uses the [Fuchs–van de Graaf inequalities](https://doi.org/10.1109/18.761271). An arbitrary joint final measurement on all archives is already included in this bound.

For any fixed target error strictly below $`1/2`$, the number of attempted blocks is therefore $`\Omega(\max\{(\mu a)^{-1},[\mu^2(q+Ra^2)]^{-1}\})`$. At fixed $`k,\mu`$ and small $`\theta`$, this is equivalent to

```math
\Omega_{k,\mu}\!\left(
  \frac{1}{\theta^{k+1}+\min\{R\theta^{2k},\theta^k\}}
\right).
```

The constant in this last bound can also depend on the fixed target error. The two available mechanisms and the matching upper bound are developed in the [protocols](protocols.md).
