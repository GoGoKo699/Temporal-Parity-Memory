# The parity experiment and its resource model

A tester tries to distinguish two sources of weak dephasing. They produce the same statistics for every strict subset of slots in a block. Within the block, only the sign of the full correlation changes. The question is how many physical query slots the tester needs when its own coherent memory has a limited lifetime.

## The supplied process

The unknown label is $`\eta\in\{-1,+1\}`$ and stays fixed across the experiment. Each independent block consists of $`k`$ timed queries. The unobserved sign vector $`s\in\{-1,+1\}^k`$ has probability

```math
p_\eta(s)=2^{-k}\left(1+\eta\mu\prod_{j=1}^k s_j\right).
```

The block boundaries, $`k`$, the angle $`0\lt \theta\lt \pi/2`$, and the correlation strength $`0\lt \mu\le1`$ are supplied. Slot $`j`$ applies $`U_{s_j}=\exp(-is_j\theta Z/2)`$ to a qubit selected by the tester. The interface supplies one call per slot. The tester can introduce noiseless ancillas, use arbitrary controls and readout between slots, and route successive slots to different carriers. The source gives no sign flags, extra calls, controlled or inverse versions of the unknown rotation, or access to the latent sign register.

Summing the probability law over any omitted sign removes the parity term. Thus every proper subset has the uniform distribution under both labels. A causal tester that never accesses all $`k`$ queries of a block is also blind to the label. Up to the penultimate accessed slot, the next sign conditioned on the earlier accessed signs is fair. Induction then gives identical accessible records under both labels. The first distinguishable moment is the full product, with mean $`\eta\mu`$.

## What a reset means

An **epoch** is a sequence of adjacent blocks during which quantum records can feed into subsequent queries. Its length is chosen before the epoch and is at most $`R`$. That choice can depend on earlier classical records. Each epoch starts with a fresh active quantum state conditioned on those records. Earlier quantum outputs may be stored in a passive archive and measured jointly at the end. An archived state cannot interact with later queries, with the active memory supporting them, or with intermediate measurements that choose later settings.

Use a fixed worst-case budget $`B`$ of attempted blocks, including failed filters and all queried slots. We ask for a decision with worst-case error at most a fixed $`\delta\in(0,1/2)`$. The physical query count is $`kB`$. Idle slots and controls do not shift the declared block boundaries. The ideal model measures query cost separately from the time and noise of trusted controls. The protocols give their own gate, preparation and storage counts.

## Main result

For fixed odd $`k\ge3`$, fixed positive $`\mu`$, and sufficiently small $`\theta`$, the minimum budget satisfies

```math
B_*(\theta,R)=
\Theta_{k,\mu,\delta}\!\left(
\frac{1}{\theta^{k+1}+\min\{R\theta^{2k},\theta^k\}}
\right).
```

The constants are uniform in integer $`R\ge1`$. The single-block trace-distance optimum is exactly $`\mu|\sin\theta|^k`$. A fresh probe can turn a rare complementary pair of Pauli histories into a high-contrast sign, which sets the $`\theta^{k+1}`$ term. A repetition-code experiment instead turns the full correlation into a logical phase and retains one decoded qubit across blocks inside an epoch. This produces the $`R\theta^{2k}`$ improvement until the phase is of constant size. At even $`k`$, equally weighted complementary histories occur at order $`\theta^k`$, so fresh probes already attain the coherent query exponent.

Read the [converse](converse.md) for the controls allowed by the lower bound and the [protocols](protocols.md) for the matching experiments. The [noisy-memory analysis](noisy-memory.md) treats random full resets and commuting dephasing of a single retained qubit.
