# Fresh probes and coherent logical readout

Let $`k=2r+1`$, $`c=\cos(\theta/2)`$, and $`u=\sin(\theta/2)`$. Take $`0\lt \theta\lt \pi/2`$ so the larger amplitude in a complementary pair is the one associated with its lower-weight history. For a subset $`S\subseteq[k]`$, write $`\bar S=[k]\setminus S`$, $`\chi_S(s)=\prod_{j\in S}s_j`$, and $`\alpha_S=c^{k-|S|}(-iu)^{|S|}`$. The independent sign blocks have law $`p_\eta(s)=2^{-k}(1+\eta\mu\chi_{[k]}(s))`$, with $`\eta\in\{-1,+1\}`$ unknown and $`0\lt \mu\le1`$ fixed. The pair structure comes from

```math
\mathbb E_\eta[\chi_S(s)\chi_T(s)]
=\mathbf 1_{S=T}+\eta\mu\,\mathbf 1_{T=\bar S}.
```

Define the probability of a high-weight history by

```math
q=\sum_{j=r+1}^{k}\binom{k}{j}c^{2(k-j)}u^{2j}
=\Pr\{\mathrm{Bin}(k,u^2)>r\}.
```

## Fresh complementary-pair measurement

The complementary-pair measurement and its pure-parity success probability go back to [Bennett, Mor, and Smolin](../references/RELATED_WORK.md). The circuit below implements that measurement for the timed query interface.

Prepare $`k`$ probes in $`|+\rangle^{\otimes k}`$ and send probe $`j`$ through slot $`j`$. In the physical $`X`$ basis, the resulting state for a fixed sign vector is $`\sum_S\alpha_S\chi_S(s)|S\rangle_X`$. Here $`|S\rangle_X`$ has $`X`$ eigenvalue $`-1`$ at the sites of $`S`$. The joint projective measurement of $`X_jX_{j+1}`$ for $`1\le j\lt k`$ resolves unordered pairs $`\{S,\bar S\}`$ while preserving their internal coherence. In each pair label $`S`$ by $`|S|\le r`$. Identify the ordered pair with $`|0\rangle,|1\rangle`$. The unnormalized conditional state, with $`\alpha=\alpha_S`$ and $`\beta=\alpha_{\bar S}`$, is

```math
\begin{pmatrix}
|\alpha|^2 & \eta\mu\alpha\overline\beta\\
\eta\mu\overline\alpha\beta & |\beta|^2
\end{pmatrix}.
```

Apply the filter with success operator $`F=\mathrm{diag}(|\beta|/|\alpha|,1)`$. The filter succeeds on this branch with unconditional probability $`2|\beta|^2`$. A known phase rotation removes the phase of $`\alpha\overline\beta`$. On success the resulting qubit is $`(I+\eta\mu X)/2`$. Measuring $`X`$ then gives $`\eta`$ exactly when $`\mu=1`$ and gives a binary outcome of mean $`\eta\mu`$ for general $`\mu`$.

The success probability summed over every pair is $`2q`$ under either hypothesis. For pure parity, the probability of obtaining no sign after $`B`$ attempts is $`(1-2q)^B`$. At a fixed softer bias, $`O(\mu^{-2})`$ conclusive signs suffice for fixed error. Hence the total resource is $`O(q^{-1})`$ attempted blocks at fixed positive $`\mu`$, including every failed filter. Each attempt consumes $`k`$ probes and $`k`$ query slots. A nearest-neighbor CNOT sweep in the $`X`$ basis maps the probes to one orientation qubit and $`k-1`$ adjacent parities. The pair identification, this sweep, the conditional phase, and a single controlled rotation with a measured flag implement the experiment with $`O(k)`$ trusted gates and classical operations per attempt. The gate count uses ideal adjustable one- and two-qubit gates.

## Coherent phase-flip repetition code

Use the code with $`|0_L\rangle=|+\rangle^{\otimes k}`$ and $`|1_L\rangle=|-\rangle^{\otimes k}`$. A $`Z`$ on a data carrier flips its $`X`$ eigenvalue. The operator $`Z^{\otimes k}`$ exchanges the two codewords and acts as the logical $`X_L`$. Encode the retained logical qubit into the $`k`$ data carriers and send each carrier through its slot. Measure the same $`k-1`$ checks $`X_jX_{j+1}`$. A history $`S`$ and its complement have the same syndrome on both codewords. Apply the product of physical $`Z`$ gates specified by the lower-weight member $`S`$. The corrected histories then act as $`I_L`$ and $`X_L`$, respectively.

For pure parity, the logical Kraus operator for syndrome $`\{S,\bar S\}`$ is

```math
K_{S,\eta}=\alpha_S I_L+\eta\alpha_{\bar S}X_L.
```

At bias $`\mu`$ the cross terms of the corresponding map acquire a factor $`\mu`$. This follows either from the sign average or by mixing the two pure-parity channels with probabilities $`(1+\mu)/2`$ and $`(1-\mu)/2`$. In the logical $`X_L`$ eigenbasis the channel leaves the two populations fixed. Its multiplier on the $`(+,-)`$ off-diagonal entry is

```math
\begin{aligned}
\lambda_\eta
&=\sum_{|S|\le r}\left(|\alpha_S|^2-|\alpha_{\bar S}|^2
  +\eta\mu\,[\alpha_{\bar S}\overline{\alpha_S}
                -\alpha_S\overline{\alpha_{\bar S}}]\right)\\
&=1-2q-i\eta\mu g,\\
g&=2(cu)^k\binom{k-1}{r}.
\end{aligned}
```

For $`|S|=j`$, the product $`\alpha_S\overline{\alpha_{\bar S}}`$ equals $`i(-1)^{r+j}(cu)^k`$. The identity $`\sum_{j=0}^{r}(-1)^j\binom{k}{j}=(-1)^r\binom{k-1}{r}`$ gives the sign and magnitude of the imaginary term. This imaginary term is the phase signal. The weight tail contributes $`1-2q`$ to the real part. At fixed odd $`k`$, $`g=\Theta(\theta^k)`$ and $`q=\Theta(\theta^{k+1})`$ as $`\theta\to0`$.

The decoder returns the logical qubit to one wire between blocks. In a rotated basis one can use the usual repetition-code encode and inverse encode with $`k-1`$ CNOTs each, together with local Hadamards. Coherent syndrome extraction followed by check measurement and correction also uses $`O(k)`$ gates. Equivalently, inverse encoding exposes all syndromes on the $`k-1`$ extra data wires. Measuring those wires and applying the corresponding single logical Pauli correction implements the same map. Each block uses $`k`$ slots, $`k-1`$ freshly initialized data wires, and $`O(k)`$ trusted gates. Only the decoded qubit carries quantum information between blocks.

## Choosing the coherent segment length

Start a segment with equal amplitudes on the logical $`X_L`$ eigenstates. Use the code for $`t`$ consecutive independent blocks and measure the quadrature $`Y`$ in this eigenbasis. Let $`v=|\lambda_\eta|`$ and $`\phi=\arctan(\mu g/(1-2q))`$. The binary outcome has mean

```math
\eta\,v^t\sin(t\phi).
```

Choose $`t=\min\{R,\lfloor c_0/g\rfloor\}`$ for a sufficiently small absolute constant $`c_0\gt 0`$, with angles small enough that the floor is at least one. This ensures $`t\phi`$ remains in the linear regime of the sine. Also $`v^t\ge(1-2q)^t`$ stays bounded below by a positive constant because $`tq=O(\theta)`$. At fixed bias, the mean therefore has magnitude $`\Theta(tg)`$. Repeating $`O((tg)^{-2})`$ such segments and taking the sign of the sample mean achieves fixed worst-case error, at $`O(1/(tg^2))`$ attempted blocks.

Choose the cheaper construction using the known parameters. At fixed odd $`k`$ and fixed positive $`\mu`$, the resulting attempted-block bound is

```math
O\!\left(\frac{1}{q+\min\{Rg^2,g\}}\right)
=O\!\left(\frac{1}{\theta^{k+1}+\min\{R\theta^{2k},\theta^k\}}\right).
```

The first crossover occurs at $`R\asymp \theta^{-(k-1)}`$, where $`Rg^2`$ reaches the fresh success scale $`q`$. The coherent gain saturates at $`R\asymp \theta^{-k}`$. A coherence duration of one block supports the fresh $`\theta^{-(k+1)}`$ scale. At the saturation scale the logical phase supports $`\theta^{-k}`$ attempts.

## Even block length

For even $`k`$, middle-weight histories have equal amplitudes within each complementary pair. Choose either history as the representative at a tie. These histories contribute their full total probability to fresh readout success. The success rate is $`2\Pr\{\mathrm{Bin}(k,u^2)\gt k/2\}+\Pr\{\mathrm{Bin}(k,u^2)=k/2\}=\Theta(\theta^k)`$. The per-slot hybrid bound then gives the same optimal $`\theta^{-k}`$ scale even at $`R=1`$. The gap in the odd case comes from the missing middle-weight pairs and the imaginary phase retained by the corrected logical qubit.
