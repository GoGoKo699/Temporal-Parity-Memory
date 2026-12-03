# Temporal Parity Memory

How long must a qubit stay coherent to detect a temporal correlation that every shorter test misses?

In each block, an unknown source applies $`k`$ weak qubit rotations with hidden signs. Two source models agree on every proper subset of signs and differ in their full parity. For odd $`k`$, a repetition-code circuit converts that parity into a logical phase. A single decoded qubit carries the phase across blocks. A matching lower bound sets the number of attempts even when the tester can use arbitrary quantum controls within its coherence interval.

## How many blocks are needed?

Let $`\theta`$ be the rotation angle and $`R`$ the maximum number of blocks before the tester resets its active quantum memory. At fixed odd $`k\ge3`$ and fixed error probability, the optimal number of attempted blocks is

```math
\Theta\!\left(\frac{1}
{\theta^{k+1}+\min\{R\theta^{2k},\theta^k\}}\right).
```

| Coherence available to the tester | Optimal attempt count |
| --- | --- |
| Reset after every block | $`\Theta(\theta^{-(k+1)})`$ |
| Retain coherence for $`R`$ blocks between the two crossovers | $`\Theta(1/(R\theta^{2k}))`$ |
| Retain coherence for order $`\theta^{-k}`$ blocks or longer | $`\Theta(\theta^{-k})`$ |

The crossovers occur at $`R\asymp\theta^{-(k-1)}`$ and $`R\asymp\theta^{-k}`$. For three rotations per block, fresh probes need order $`\theta^{-4}`$ attempts. One retained qubit brings this down to order $`\theta^{-3}`$. Each attempt consumes $`k`$ physical query slots.

The [noisy-memory result](science/noisy-memory.md) covers independent flagged full resets and unflagged dephasing about the logical rotation axis on the sole live qubit. With reset or dephasing strength $`p`$ per block boundary, the sharp odd-length count in these models is

```math
\Theta\!\left(\frac{1}
{\theta^{k+1}+\min\{\theta^{2k}/p,\theta^k\}}\right),
```

with the saturated value at $`p=0`$.

## Run the readout

1. **With fresh probes**, send a separate $`X`$ eigenstate through each slot. Measure adjacent $`X`$ parities, which identify a pair of complementary histories. Balance their amplitudes with a filter and read the remaining relative sign. Count every failure.
2. **With coherent memory**, encode one qubit in the phase-flip repetition code and expose each data carrier to one slot. Measure the same checks, correct the lower-weight history, and decode onto one wire. Repeat before the reset and read the accumulated phase in a Ramsey measurement.

Each coherent block uses $`k-1`$ fresh data qubits and $`O(k)`$ trusted gates. Only the decoded qubit persists. The model assumes independent blocks with known boundaries, a supplied small angle, a parity bias bounded away from zero, and ideal controls within each block. For even block length, fresh probes already reach the coherent query exponent.

## Parity readout after endpoint erasure

The sister project [Quantum-Parity-Under-Erasure](https://github.com/GoGoKo699/Quantum-Parity-Under-Erasure) studies terminal loss after shallow processing. Our [joint endpoint calculation](science/endpoint-erasure.md) sends the fresh-probe parity mixture through that geometry with one known endpoint surviving. A fixed two-layer circuit on three sites gives $`\sin^4\theta/4`$ Fisher information per attempted block, matching the unrestricted angle exponent. On five sites the best four-layer endpoint information has order $`\theta^8`$, versus $`\theta^{10}`$ for Clifford circuits and $`\theta^6`$ for unrestricted fresh-probe readout. [Endpoint circuits and depth bound](https://github.com/GoGoKo699/Quantum-Parity-Under-Erasure/blob/main/science/04-weak-parity-endpoint.md)

## Read and reproduce

| Question | Route |
| --- | --- |
| What does the device supply, and what does a reset remove? | [Model](science/model.md) |
| Why can arbitrary controls and archived output records not beat the bound? | [Converse](science/converse.md) |
| How do the fresh and coherent circuits attain it? | [Protocols](science/protocols.md) |
| What changes with random resets or dephasing? | [Noisy memory](science/noisy-memory.md) |
| Which results come from earlier work? | [Related work](references/RELATED_WORK.md) |
| How do channels and measurements describe the endpoint experiment? | [Watrous bridge](learning/WATROUS_BRIDGE.md) |
| How does the repetition code connect to this experiment? | [Preskill bridge](learning/PRESKILL_BRIDGE.md) and [30 milestones](learning/MILESTONES.md) |

Run the [finite checks](verification/README.md) with Python and NumPy.

```sh
python verification/verify.py
```

The [reader guide](llms.txt) maps technical questions to the corresponding proof and verification routes.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
