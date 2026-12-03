# From quantum channels to the surviving parity probe

John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018), supplies the channel and measurement framework for the [fresh-probe endpoint problem](../science/endpoint-erasure.md). The [Preskill bridge](PRESKILL_BRIDGE.md) develops the repetition-syndrome mechanism used for retaining coherence across blocks. [Author's book page](https://jhwatrous.github.io/books-and-courses.html#the-theory-of-quantum-information)

| Foundation | Reading | Use here |
| --- | --- | --- |
| States and tensor factors | [Chapter 2, §2.1](https://jhwatrous.github.io/TQI.2.pdf) | Write the independent probe register in the physical $`X`$ basis, then separate its averaged baseline and parity derivative. |
| Channels and partial trace | [Chapter 2, §2.2](https://jhwatrous.github.io/TQI.2.pdf) | Compose the known encoding with the terminal loss channel. Pull a final observable back by the adjoint to compute its probabilities. |
| Measurements | [Chapter 2, §2.3](https://jhwatrous.github.io/TQI.2.pdf) | Compare a complementary-history measurement with the two outcomes available from an endpoint projector. |
| State discrimination | [Chapter 3, §3.1](https://jhwatrous.github.io/TQI.3.pdf) | Interpret trace distance as the best one-block testing advantage and compare it with local Fisher information under repeated readout. |

## Track a single block

For the [endpoint family](../science/endpoint-erasure.md), the sign average leaves the known product baseline and a term proportional to $`bY^{\otimes k}`$. The sign bias $`b`$ is estimated at zero, with the supplied angle $`\theta`$ fixed. Use $`\Phi(A)=\operatorname{Tr}_{2,\ldots,k}(UAU^\dagger)`$ for a specified encoding $`U`$. The adjoint takes an endpoint effect $`E`$ to $`U^\dagger(E\otimes I)U`$. Its overlap with the product baseline gives the click probability $`p_0`$. Its overlap with the parity derivative gives the slope $`d`$.

A binary readout gives probabilities $`p_0+bd`$ and $`1-p_0-bd`$. Square each derivative and divide by its probability at $`b=0`$ to obtain $`d^2/[p_0(1-p_0)]`$. The inverse factor depends on how often the outcome appears across all attempted blocks. For three sites, follow the final pair projection in the [endpoint circuit](https://github.com/GoGoKo699/Quantum-Parity-Under-Erasure/blob/main/science/04-weak-parity-endpoint.md) to see explicitly how a small baseline enhances the squared slope.

For the full register, place the complementary-history label in a classical register and compute the contribution from each block separately. For the endpoint, follow the same derivative through the partial trace. [Fresh-probe benchmark and comparison](../science/endpoint-erasure.md) · [Milestone map](MILESTONES.md)
