# Project understanding map

The 30 milestones follow two phases. The 12 preliminaries connect signed rotations, syndrome measurements, and binary testing to the laboratory's memory interface. The 18 research milestones use those tools to build the two protocols, prove the converse, and interpret the time for which coherence must persist. The [Preskill bridge](PRESKILL_BRIDGE.md) connects the repetition-code material to the project's notation and includes a worked three-slot calculation. The [Watrous bridge](WATROUS_BRIDGE.md) covers channels and terminal measurements in the fresh-probe endpoint problem.

## Phase I · Background and preliminaries

### M01 A weak rotation about one axis

**Central question.** Which part of a qubit state responds to a signed $`Z`$ rotation?

**Understanding target.** Track a coherence in the $`Z`$ basis through a single rotation. Explain why the prepared $`X`$ eigenstate is sensitive to the angle and a $`Z`$ eigenstate alone has no measurable response.

**Prerequisites and connection.** This is the starting point. The local phase is the physical signal whose sign the noise source hides.

**Sources.** [Physical query](../science/model.md).

### M02 The two operator terms in one call

**Central question.** How can the same rotation be written as a coherent combination of Pauli terms?

**Understanding target.** Derive $`U_s=cI-isuZ`$, with $`c=\cos(\theta/2)`$ and $`u=\sin(\theta/2)`$. Use the factor $`-i`$ to track the relative phase between the terms.

**Prerequisites and connection.** M01 supplies the rotation. The expansion gives the units from which all slot histories are built.

**Sources.** [Noise model](../science/model.md) and [phase-basis translation](PRESKILL_BRIDGE.md#translate-the-check-into-the-phase-basis).

### M03 Signs and subset products

**Central question.** Which statistic characterizes a joint sign law with uniform proper marginals?

**Understanding target.** Form the Walsh character $`\chi_S=\prod_{j\in S}s_j`$ for a set of slots. Show that summing over any omitted slot cancels the full product in the distribution. Explain why the product of all the signs can remain biased.

**Prerequisites and connection.** M01 identifies an individual sign. This milestone turns the local signs into a model of a temporal correlation.

**Sources.** [Block law](../science/model.md).

### M04 Slots, blocks, and repeated attempts

**Central question.** What does independence of the blocks give the experimenter?

**Understanding target.** Distinguish a slot in a single block, a complete $`k`$-slot attempt, and a sequence of independent attempts governed by one unknown hypothesis. Account for $`k`$ physical calls per attempted block.

**Prerequisites and connection.** M02 and M03 define a slot and its within-block correlation. The block indexing identifies the point at which the experimenter can choose to retain or release the probe.

**Sources.** [Access and resource accounting](../science/model.md).

### M05 Checks and the two-dimensional code space

**Central question.** What does a repetition check reveal about its two data carriers?

**Understanding target.** Interpret the eigenvalues of $`X_jX_{j+1}`$ as agreement in the $`X`$ basis. Show that all positive adjacent checks allow an arbitrary superposition of the two uniform basis strings.

**Prerequisites and connection.** M01 and M02 supply the basis and the phase flip. The global check space gives a place to store one logical qubit across calls.

**Sources.** [Preskill §7.1](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=7) and [phase-basis translation](PRESKILL_BRIDGE.md#translate-the-check-into-the-phase-basis).

### M06 Syndromes and complements

**Central question.** Which error words have the same check outcomes?

**Understanding target.** Compute each syndrome bit from two neighboring membership bits. Recover an error word from those differences and an initial bit, and identify why flipping that initial bit complements the entire word.

**Prerequisites and connection.** M05 supplies the checks. The two representatives in each class will interfere when the error is a coherent rotation.

**Sources.** [Preskill §§7.10.1–7.10.2](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=33) and [three-slot syndrome table](PRESKILL_BRIDGE.md#follow-a-complete-three-slot-example).

### M07 Correction and logical action

**Central question.** What remains after both members of a syndrome class receive the same correction?

**Understanding target.** Use odd block length to choose a unique lower-weight representative. Show that applying its Pauli word to the higher-weight representative gives the all-site $`Z`$ word and identify the induced logical $`X_L`$.

**Prerequisites and connection.** M05 and M06 identify the code and the pairs. Recovery makes the distinction between the paired histories a logical operation.

**Sources.** [Preskill §7.10.4](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=39) and [repetition-code protocol](../science/protocols.md).

### M08 Measurement records and conditional states

**Central question.** Where can a parameter appear after a syndrome measurement?

**Understanding target.** Use a branch operator to compute the record probability and the conditional state. Identify how a relative phase in the branch operator can change the conditional state while keeping the branch probability fixed.

**Prerequisites and connection.** M02 and M07 provide the amplitudes and logical alternatives. The distinction explains how correction can leave a signal in the retained qubit.

**Sources.** [Preskill §§7.2–7.3](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=10) and [three-slot example](PRESKILL_BRIDGE.md#follow-a-complete-three-slot-example).

### M09 Isometries and inaccessible registers

**Central question.** Why can a proof represent a noisy process using a larger pure state?

**Understanding target.** Interpret an isometry followed by tracing out an environment as a channel. Track the difference between a recorded measurement outcome and an inaccessible mathematical flag. Relate overlap of chosen purifications to root fidelity of the accessible outputs.

**Prerequisites and connection.** M08 supplies the recorded and surviving systems. The converse will choose an inaccessible register that makes the hypotheses comparable.

**Sources.** [Preskill §7.2](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=10), [§7.3.3](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=15) and [paired-history dilation](../science/converse.md).

### M10 Fidelity and decision risk

**Central question.** How does closeness of output states limit the decision made from them?

**Understanding target.** Use trace distance to bound the difference between the two outcome distributions of any measurement. Explain why a fixed target error below one half requires a positive constant separation, and why root fidelity near one rules that out.

**Prerequisites and connection.** M09 explains how overlaps arise in a channel proof. This milestone turns overlap estimates into experimental lower bounds.

**Sources.** [Testing criterion](../science/model.md) and [converse](../science/converse.md).

### M11 Rare events and small biases

**Central question.** How does the strength of a binary record affect the number of attempts?

**Understanding target.** Compare a reliable label obtained with probability $`p`$ per attempt with an always-defined label of small bias $`b`$. Explain the fixed-confidence costs of order $`1/p`$ and $`1/b^2`$, respectively.

**Prerequisites and connection.** M04 and M10 fix the attempt and target risk. These two statistics will price the fresh and persistent protocols.

**Sources.** [Attaining protocols](../science/protocols.md).

### M12 The complete memory interface

**Central question.** What can a tester retain across a declared reset?

**Understanding target.** Combine block independence, arbitrary control within an epoch, classical feedback after a reset, and archive-only quantum outputs. Distinguish an archive used solely for the final joint measurement from a live register that can control a later query.

**Prerequisites and connection.** M04 and M08–M11 define the physical and statistical interfaces. Their combination states the resource question the two strategies must answer.

**Sources.** [Memory and decision model](../science/model.md).

## Phase II · Narrative and innovation

### M13 Expand an arbitrary tester in slot histories

**Central question.** How can a sequential tester with feedback admit the same subset labels as a parallel probe?

**Understanding target.** Replace each call by its two terms and index the resulting ordered circuits by the slots at which the $`Z`$ term was selected. Use purified controls to see why each circuit history remains an isometry.

**Prerequisites and connection.** M02, M04 and M09 provide the expansion and purification. This step keeps the converse valid for arbitrary control between slots.

**Sources.** [History expansion](../science/converse.md).

### M14 Average the histories over the hidden signs

**Central question.** Which pairs of amplitude histories survive the process average?

**Understanding target.** Compute $`\chi_S\chi_T=\chi_{S\triangle T}`$ and use the sign moments to keep $`T=S`$ and $`T=\bar S`$. Assign the hypothesis-dependent term to the complementary pairs.

**Prerequisites and connection.** M03 gives the moments and M13 gives the sequential amplitudes. Their combination explains why the same pair structure governs both protocols and the converse.

**Sources.** [Block law](../science/model.md) and [paired histories](../science/converse.md).

### M15 Find the optimal one-block contrast

**Central question.** How much distinction can any tester obtain in a single complete block?

**Understanding target.** Identify the signed difference map for each slot and its diamond norm $`|\sin\theta|`$. Relate their product to the attainable Ramsey scale $`a=|\sin\theta|^k`$, multiplied by the parity-bias magnitude.

**Prerequisites and connection.** M01, M10 and M14 give the signal, decision metric, and whole-block difference. The bound also sets the time scale for fully coherent testing.

**Sources.** [One-block contrast and hybrid](../science/converse.md).

### M16 Turn the complementary pairs into orthogonal probe labels

**Central question.** What changes when each slot receives its own fresh equatorial probe?

**Understanding target.** Identify which $`X`$-basis string each amplitude history produces. Explain how a measurement of the complementary pair label preserves coherence within that pair.

**Prerequisites and connection.** M05–M06 give the appropriate checks, and M14 gives the relevant pairs. The tester can now read the hidden product within a two-dimensional branch.

**Sources.** [Fresh-probe protocol](../science/protocols.md).

### M17 Balance a pair and charge inconclusive attempts

**Central question.** How can an unbalanced pair become a reliable sign readout?

**Understanding target.** Attenuate the larger amplitude to give two equal magnitudes and measure the relative phase. Relate the conclusive probability to twice the smaller squared magnitude and sum over all pair labels. Interpret the conclusion as a noisy sign when the parity bias is imperfect. Compare the full-attempt information of the filter with the two phase outcomes on each pair in the full-probe Fisher measurement.

**Prerequisites and connection.** M11 and M16 give the statistical cost and the branch. The full acceptance probability prices the fresh detector.

**Sources.** [Complementary-pair filter](../science/protocols.md) and [full-probe Fisher information](../science/endpoint-erasure.md#full-probe-benchmark).

### M18 Read the binomial tail in the fresh cost

**Central question.** Why does the conclusive probability have a different weak-angle power from the single-block contrast?

**Understanding target.** Identify $`q`$ as the total squared history mass above the odd-code correction radius. Find its first nonzero power $`\theta^{k+1}`$ and recognize how equal-weight pairs change the even-$`k`$ case.

**Prerequisites and connection.** M02 and M17 give the squared amplitudes and the accepted mass. The tail yields the fresh-block upper bound.

**Sources.** [Fresh-probe cost and oddness](../science/protocols.md).

### M19 Preserve the relative phase through error correction

**Central question.** How does a repeated memory experiment reuse a complementary pair?

**Understanding target.** Encode one qubit in the phase-flip repetition code, route the $`k`$ slots to separate carriers, correct the measured syndrome, and decode. Explain why both histories still act on the same retained logical qubit.

**Prerequisites and connection.** M07–M08 and M14 give the logical action, conditional state and phase term. The corrected branch exposes a coherent alternative to a conclusive flag.

**Sources.** [Three-slot bridge](PRESKILL_BRIDGE.md#follow-a-complete-three-slot-example) and [persistent-qubit protocol](../science/protocols.md).

### M20 Sum the recovered branch operators

**Central question.** Which contributions determine the recovered qubit's phase and attenuation?

**Understanding target.** Explain why the real multiplier is $`1-2q`$, and why the signed imaginary contributions produce a term of order $`\theta^k`$ after summing all measured syndromes. Connect the sign to the unknown parity bias.

**Prerequisites and connection.** M18 gives the high-weight mass and M19 gives the branch actions. Their combination produces one elementary logical channel per attempted block.

**Sources.** [Exact logical multiplier](../science/protocols.md) and [three-slot multiplier](PRESKILL_BRIDGE.md#follow-a-complete-three-slot-example).

### M21 Accumulate phase before coherence decays

**Central question.** How can one logical qubit register an order-one phase?

**Understanding target.** Raise the logical multiplier to the number of independent coherent blocks. Compare the order-$`\theta^k`$ phase increment with the order-$`\theta^{k+1}`$ attenuation, and choose a block count with constant phase separation.

**Prerequisites and connection.** M04, M10 and M20 give repetition, the decision threshold, and the one-block channel. The achievable cost matches the fully coherent scale from M15.

**Sources.** [Coherent accumulation](../science/protocols.md).

### M22 Use an intermediate reset interval

**Central question.** How much can the protocol learn when the qubit is reset before the phase becomes large?

**Understanding target.** Explain how an epoch of $`t`$ blocks gives a Ramsey bias of order $`t\theta^k`$ at small angle and for $`t`$ below saturation. Convert the bias to a cost in total attempted blocks, then compare it with the fresh filter.

**Prerequisites and connection.** M11, M18 and M21 give the statistical rules and both signal scales. Using the cheaper circuit gives the achievable number of attempts.

**Sources.** [Achievability with capped memory](../science/protocols.md).

### M23 Pair the two hypotheses in one dilation

**Central question.** How can the converse compare the two processes in the same environment basis?

**Understanding target.** Order each complementary pair by weight. Put its low-weight component in one amplitude map and its high-weight component in another, with a common environment label for the pair. Include a residual flag for imperfect parity bias.

**Prerequisites and connection.** M09, M13–M14 and M18 supply the dilation, the histories and their masses. The shared flag makes a direct overlap bound possible.

**Sources.** [Common dilation](../science/converse.md).

### M24 Use the anti-Hermitian cross term

**Central question.** Why does the coherent term enter the overlap deficit quadratically in epoch length?

**Understanding target.** Use the isometry identities to see why the cross term has zero real expectation on identical inputs. Bound its contribution at the next block by the distance that has already accumulated between the two purified inputs.

**Prerequisites and connection.** M15 and M23 give the one-block scale and common representation. The cancellation refines the linear trace-distance hybrid when only a short epoch is available.

**Sources.** [Purified-distance recurrence](../science/converse.md).

### M25 Bound distinguishability in one epoch

**Central question.** What can all $`t`$ attempts in one coherent epoch contribute?

**Understanding target.** Convert the purified-distance recurrence into a root-fidelity deficit of order $`tq+t^2a^2`$. Explain why the first part counts rare high-weight mass and the second part reflects phase accumulated before testing.

**Prerequisites and connection.** M10, M18 and M24 provide the distance conversion, tail, and recurrence. This is the local bound for a complete epoch, regardless of the intermediate circuit.

**Sources.** [One-epoch fidelity bound](../science/converse.md).

### M26 Compose across resets and archived outputs

**Central question.** Why can earlier measurement records and a final quantum archive still obey the epoch bound?

**Understanding target.** Condition on a classical transcript shared by the two descriptions of the tester. Factor the output fidelity along each transcript using the reset interface and explain how the classical transcript weights enter. Charge each epoch's deficit to the total attempted blocks.

**Prerequisites and connection.** M12 and M25 describe the memory restriction and one-epoch estimate. The composition proves a bound even with feedback between epochs and a joint final measurement.

**Sources.** [Transcript composition](../science/converse.md).

### M27 Recover both crossover scales

**Central question.** Where does increasing memory lifetime first help, and where do the gains saturate?

**Understanding target.** Combine the achievable epoch bias, the fidelity converse, and the fully coherent hybrid. Identify the scales $`R\asymp\theta^{-(k-1)}`$ and $`R\asymp\theta^{-k}`$. State how they divide the fresh, intermediate, and fully coherent regimes.

**Prerequisites and connection.** M15, M22 and M26 give the three components of the sharp resource law.

**Sources.** [Main result](../README.md), [converse](../science/converse.md) and [protocols](../science/protocols.md).

### M28 Interpret physical memory errors

**Central question.** How does a physical fault differ from a scheduled reset of the whole live register?

**Understanding target.** Track what a memory fault erases, when its occurrence is known, and which records survive. Relate this information to how a Ramsey phase or an epoch bound can be reused.

**Prerequisites and connection.** M12, M21 and M27 define the live memory and the ideal tradeoff. This milestone identifies which physical changes require a different theorem.

**Sources.** [Noisy memory](../science/noisy-memory.md).

### M29 Relate attribution and finite evidence to the theorem

**Central question.** Which steps have precedents, and what do finite computations establish?

**Understanding target.** Relate the complementary probe states to prior parity-state discrimination and the syndrome mechanism to prior coherent-error analyses. Explain how direct finite simulation checks the formulas and what the proof supplies for arbitrary controls and unbounded experiment sizes.

**Prerequisites and connection.** M17, M20, and M23–M28 supply the constructions, bound and scope. This milestone fixes the provenance and strength of the complete result. In the endpoint example, compare the light-cone condition with what a minimum-depth circuit can preserve in Fisher information.

**Sources.** [Related work](../references/RELATED_WORK.md), [finite verification](../verification/README.md) and [endpoint comparison](../science/endpoint-erasure.md#endpoint-readout).

### M30 Reconstruct the operational result

**Central question.** Why does a high-order correlation become cheaper to detect when the experimenter retains one qubit, and how long must that qubit remain coherent?

**Understanding target.** Starting from the sign law and the allowed inputs, explain the path from the invisible proper marginals to a fresh rare event and a persistent logical phase. Recover both matching bounds, state the resource counted, and identify the scope of the hard reset result and its noisy-memory extension.

**Prerequisites and connection.** M03–M04, M12, and M14–M29 connect the noise model, the circuits, the universal converse, and their qualifications into one account.

**Sources.** [Main result and proof routes](../README.md).
