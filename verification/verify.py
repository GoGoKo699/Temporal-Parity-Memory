"""Finite checks for temporal parity sensing with limited coherent memory."""

from itertools import product
from math import atan2, comb, cos, exp, log1p, pi, sin, sqrt

import numpy as np


SEED = 20261202
TOLERANCE = 2e-12


def history_arrays(length):
    signs = np.array(list(product((1, -1), repeat=length)), dtype=np.int64)
    weights = np.count_nonzero(signs == -1, axis=1)
    indices = np.arange(len(signs))
    complements = len(signs) - 1 - indices
    # Pair equal weights only once. For odd lengths the rule is just majority.
    first = indices[
        (weights * 2 < length) | ((weights * 2 == length) & (indices < complements))
    ]
    return signs, weights, first, complements[first]


def sector_weights(signs, hypothesis, parity_strength):
    parity = np.prod(signs, axis=1)
    return (1 + hypothesis * parity_strength * parity) / len(signs)


def block_scales(length, angle):
    """Complementary-pair tail and Ramsey contrast for the tested angles."""
    c, s = cos(angle / 2), sin(angle / 2)
    radius = length // 2
    q = sum(
        comb(length, weight) * c ** (2 * (length - weight)) * s ** (2 * weight)
        for weight in range(radius + 1, length + 1)
    )
    if length % 2 == 0:
        q += comb(length, radius) * (c * s) ** length / 2
    contrast = abs(sin(angle)) ** length
    return q, contrast


def logical_phase_strength(length, angle):
    return 2 * (cos(angle / 2) * sin(angle / 2)) ** length * comb(
        length - 1, length // 2
    )


def physical_amplitudes(slot_signs, angle):
    """Evolve the all-plus state in the Z basis, then change to the X basis."""
    walsh = np.prod(
        np.where(slot_signs[None, :, :] < 0, slot_signs[:, None, :], 1), axis=-1
    )
    phases = np.exp(-0.5j * angle * (slot_signs @ slot_signs.T))
    return phases @ walsh / len(slot_signs)


def check_code_and_fresh_filter():
    code_cases = 0
    fresh_cases = 0
    for length in range(2, 8):
        signs, _, first, last = history_arrays(length)
        for angle in (0.09, 0.31, 0.82, pi / 2):
            q, contrast = block_scales(length, angle)
            amplitudes = physical_amplitudes(signs, angle)
            low, high = amplitudes[:, first], amplitudes[:, last]
            corrected = np.sum((low + high) * (low - high).conj(), axis=1)

            # Use the all-positive setting to calibrate each known analysis phase.
            ratio = abs(high[0] / low[0])
            reference_phase = high[0] * low[0].conj()
            reference_phase /= abs(reference_phase)
            filtered_low = ratio * low
            filtered_high = reference_phase.conj() * high
            sign_probabilities = np.stack(
                [
                    np.sum(abs(filtered_low + filtered_high) ** 2, axis=1) / 2,
                    np.sum(abs(filtered_low - filtered_high) ** 2, axis=1) / 2,
                ],
                axis=1,
            )

            for parity_strength, hypothesis in product((0.0, 0.37, 1.0), (1, -1)):
                prior = sector_weights(signs, hypothesis, parity_strength)
                expected = q * np.array(
                    [1 + hypothesis * parity_strength, 1 - hypothesis * parity_strength]
                )
                conclusive = prior @ sign_probabilities
                np.testing.assert_allclose(conclusive, expected, rtol=1e-7, atol=3e-14)
                assert_close(1 - conclusive.sum(), 1 - 2 * q)
                fresh_cases += 1
                if length % 2 == 0:
                    continue
                phase = logical_phase_strength(length, angle)
                expected = 1 - 2 * q - 1j * hypothesis * parity_strength * phase
                assert_close(prior @ corrected, expected)
                code_cases += 1

            # Ramsey coherence directly averages the scalar phase from all slots.
            phases = np.exp(-1j * angle * signs.sum(axis=1))
            plus = sector_weights(signs, 1, 0.37) @ phases
            minus = sector_weights(signs, -1, 0.37) @ phases
            assert_close(abs(plus - minus) / 2, 0.37 * contrast)

    print(f"Repetition recovery: {code_cases} odd-length multiplier checks.")
    print(f"Fresh filter: {fresh_cases} full-attempt outcome distributions, with even ties.")
    print("One-qubit Ramsey: direct sign-law averaging for each length and angle.")


def random_unitary(size, rng):
    matrix = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    q, r = np.linalg.qr(matrix)
    diagonal = np.diag(r)
    return q * (diagonal / abs(diagonal))


def ordered_history(controls, slot_operators):
    history = np.eye(controls[0].shape[0], dtype=complex)
    for control, operator in zip(controls, slot_operators, strict=True):
        history = control @ operator @ history
    return history


def cross_overlap(left, right):
    return np.einsum("fij,fik->jk", left.conj(), right)


def enlarge_purification(maps, vectors):
    return np.einsum("fij,jh->ifh", maps, vectors).reshape(vectors.shape[0], -1)


def apply_mixture(maps, prior, density):
    return np.einsum("f,fij,jk,flk->il", prior, maps, density, maps.conj())


def assert_close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=TOLERANCE)


def check_paired_histories():
    rng = np.random.default_rng(SEED)
    identity = np.eye(4, dtype=complex)
    z = np.diag([1, -1, 1, -1])
    schedules = 0

    for length, angle, parity_strength in product((3, 5), (0.07, 0.24, 0.52), (0.37, 1.0)):
        signs, weights, first, last = history_arrays(length)
        c, s = cos(angle / 2), sin(angle / 2)
        coefficients = c ** (length - weights) * (-1j * s) ** weights
        q, contrast = block_scales(length, angle)
        prior_plus = sector_weights(signs, 1, parity_strength)
        prior_minus = sector_weights(signs, -1, parity_strength)
        for _ in range(8):
            state = random_unitary(4, rng)[:, :1]
            plus, minus = state.copy(), state.copy()
            density_plus = state @ state.conj().T
            density_minus = density_plus.copy()
            for elapsed in range(1, 4):
                controls = [random_unitary(4, rng) for _ in range(length)]
                weighted = np.array(
                    [
                        coefficient
                        * ordered_history(controls, [z if sign < 0 else identity for sign in row])
                        for coefficient, row in zip(coefficients, signs, strict=True)
                    ]
                )
                a, b = weighted[first], weighted[last]
                tail = sqrt(1 - parity_strength**2) * b
                plus_maps = np.concatenate([a + parity_strength * b, tail])
                minus_maps = np.concatenate([a - parity_strength * b, tail])

                skew = cross_overlap(b, a) - cross_overlap(a, b)
                assert_close(cross_overlap(a, a), (1 - q) * identity)
                assert_close(cross_overlap(b, b), q * identity)
                assert_close(cross_overlap(plus_maps, plus_maps), identity)
                assert_close(cross_overlap(minus_maps, minus_maps), identity)
                assert_close(
                    cross_overlap(plus_maps, minus_maps),
                    (1 - 2 * parity_strength**2 * q) * identity + parity_strength * skew,
                )
                np.testing.assert_array_less(np.linalg.norm(skew, ord=2), contrast + TOLERANCE)

                plus = enlarge_purification(plus_maps, plus)
                minus = enlarge_purification(minus_maps, minus)
                direct_maps = np.array(
                    [
                        ordered_history(controls, [c * identity - 1j * sign * s * z for sign in row])
                        for row in signs
                    ]
                )
                density_plus = apply_mixture(direct_maps, prior_plus, density_plus)
                density_minus = apply_mixture(direct_maps, prior_minus, density_minus)
                assert_close(density_plus, plus @ plus.conj().T)
                assert_close(density_minus, minus @ minus.conj().T)
                epoch_bound = parity_strength * (2 * sqrt(elapsed * q) + elapsed * contrast)
                np.testing.assert_array_less(np.linalg.norm(plus - minus), epoch_bound + TOLERANCE)
                distance = 0.5 * np.sum(abs(np.linalg.eigvalsh(density_plus - density_minus)))
                np.testing.assert_array_less(distance, elapsed * parity_strength * contrast + TOLERANCE)
            schedules += 1

    print(f"Paired histories: {schedules} random three-block schedules matched explicit sign mixtures.")
    print("Paired-history overlap, hybrid trace-distance and epoch-distance bounds passed.")


def check_rate_crossovers():
    ratios = []
    for length in (3, 5, 7):
        for exponent in (3, 5, 8, 12):
            angle = 2.0 ** (-exponent)
            q, contrast = block_scales(length, angle)
            phase = logical_phase_strength(length, angle)
            for parity_strength in (0.37, 1.0):
                y = parity_strength * phase
                multiplier_phase = atan2(y, 1 - 2 * q)
                log_modulus = 0.5 * log1p(-4 * q + 4 * q**2 + y**2)
                for relative_cap in (
                    1, q / (8 * contrast**2), q / contrast**2, 8 * q / contrast**2,
                    1 / (8 * contrast), 1 / contrast, 8 / contrast,
                ):
                    cap = max(1, int(relative_cap))
                    length_used = min(cap, max(1, int(1 / (4 * y))))
                    signal = exp(length_used * log_modulus) * abs(
                        sin(length_used * multiplier_phase)
                    )
                    fresh_rate = parity_strength**2 * q
                    coherent_rate = signal**2 / length_used
                    predicted = fresh_rate + min(
                        cap * (parity_strength * contrast) ** 2, parity_strength * contrast
                    )
                    ratios.append(max(fresh_rate, coherent_rate) / predicted)
                    np.testing.assert_array_less(predicted / 50, max(fresh_rate, coherent_rate))

    print(
        f"Reset caps: {len(ratios)} rate comparisons across both crossovers "
        f"(smallest achieved-to-predicted ratio {min(ratios):.3f})."
    )


def segment_lengths(mask):
    length = 1
    lengths = []
    for reset in mask:
        if reset:
            lengths.append(length)
            length = 1
        else:
            length += 1
    return lengths + [length]


def longest_run_tail(blocks, hazard, target):
    """Propagate active runs that have never reached the target length."""
    if target == 1:
        return 1.0
    below = np.zeros(target - 1)
    below[0] = 1.0
    for _ in range(blocks - 1):
        below = np.concatenate(([hazard * below.sum()], (1 - hazard) * below[:-1]))
    return 1 - below.sum()


def check_reset_masks():
    masks_checked = 0
    for blocks, hazard in product(range(1, 10), (0.0, 0.03, 0.3, 0.9, 1.0)):
        expected_square_sum = float(blocks)
        expected_square_sum += 2 * sum(
            (blocks - lag) * (1 - hazard) ** lag for lag in range(1, blocks)
        )
        actual_square_sum = 0.0
        longest_distribution = np.zeros(blocks + 1)
        for mask in product((0, 1), repeat=blocks - 1):
            resets = sum(mask)
            probability = hazard**resets * (1 - hazard) ** (blocks - 1 - resets)
            lengths = segment_lengths(mask)
            actual_square_sum += probability * sum(length**2 for length in lengths)
            longest_distribution[max(lengths)] += probability
        assert_close(actual_square_sum, expected_square_sum)
        for target in range(1, blocks + 1):
            assert_close(longest_distribution[target:].sum(), longest_run_tail(blocks, hazard, target))
        if hazard > 0:
            np.testing.assert_array_less(actual_square_sum, 2 * blocks / hazard + TOLERANCE)
        masks_checked += 1
    print(f"Flagged resets: exact mask enumeration in {masks_checked} block-count and hazard cases.")


def dephase_joint(density, hazard):
    """Compare basis pinching and local measurement with repreparation."""
    states = np.array([[1, 1], [1, -1]]) / sqrt(2)
    projectors = [np.outer(state, state.conj()) for state in states]
    archive_identity = np.eye(2)
    pinched = (1 - hazard) * density
    simulated = pinched.copy()
    joint = density.reshape(2, 2, 2, 2)
    for state, projector in zip(states, projectors, strict=True):
        joint_projector = np.kron(projector, archive_identity)
        pinched += hazard * (joint_projector @ density @ joint_projector)
        archive_posterior = np.einsum("i,iajb,j->ab", state.conj(), joint, state)
        simulated += hazard * np.kron(projector, archive_posterior)
    assert_close(pinched, simulated)

    # In the dephasing basis, only the live-wire off-diagonal blocks shrink.
    basis_change = np.kron(states.T, archive_identity)
    rotated = (basis_change.conj().T @ density @ basis_change).reshape(2, 2, 2, 2)
    for left, right in ((0, 1), (1, 0)):
        rotated[left, :, right, :] *= 1 - hazard
    assert_close(pinched, basis_change @ rotated.reshape(4, 4) @ basis_change.conj().T)


def check_dephasing():
    rng = np.random.default_rng(SEED)
    density = np.diag([0.7, 0.2, 0.1, 0])
    for _ in range(12):
        unitary = random_unitary(4, rng)
        joint = unitary @ density @ unitary.conj().T
        for hazard in (0.0, 0.03, 0.3, 0.9, 1.0):
            dephase_joint(joint, hazard)

    checked_coherences = 0
    for length, hazard in product((3, 5, 7), (0.0, 0.03, 0.3, 0.9, 1.0)):
        angle = 0.31
        q, _ = block_scales(length, angle)
        multiplier = 1 - 2 * q - 1j * logical_phase_strength(length, angle)
        # The density matrix is in the logical X basis.
        logical_channel = np.array([[1, multiplier], [multiplier.conjugate(), 1]])
        density = np.full((2, 2), 0.5, dtype=complex)
        for elapsed in range(1, 9):
            density = logical_channel * density
            assert_close(2 * density[0, 1], (1 - hazard) ** (elapsed - 1) * multiplier**elapsed)
            density = (1 - hazard) * density + hazard * np.diag(density.diagonal())
            checked_coherences += 1

    rate_ratios = []
    for length, exponent in product((3, 5, 7), (3, 5, 8, 12)):
        angle = 2.0 ** (-exponent)
        q, contrast = block_scales(length, angle)
        phase = logical_phase_strength(length, angle)
        arg = atan2(phase, 1 - 2 * q)
        log_modulus = 0.5 * log1p(-4 * q + 4 * q**2 + phase**2)
        for hazard in (0.0, contrast / 4, contrast, 4 * contrast, contrast**2 / q, 0.3, 1.0):
            scale = max(hazard, contrast)
            group_size = max(1, int(0.25 / scale))
            attenuation = (1 - hazard) ** (group_size - 1)
            # Use log1p when a very small hazard is below the subtraction resolution.
            if hazard < 1 and group_size > 1:
                attenuation = exp((group_size - 1) * log1p(-hazard))
            signal = attenuation * exp(group_size * log_modulus) * abs(sin(group_size * arg))
            achieved = max(q, signal**2 / group_size)
            predicted = q + contrast**2 / scale
            np.testing.assert_array_less(predicted / 100, achieved)
            rate_ratios.append(achieved / predicted)

    print("Single-wire dephasing: 60 channel simulations on a live wire and inert archive.")
    print(f"Logical coherence: {checked_coherences} noisy-group multiplier checks.")
    print(
        f"Noisy boundaries: {len(rate_ratios)} rate comparisons across the hazard regimes "
        f"(smallest achieved-to-predicted ratio {min(rate_ratios):.3f})."
    )


def main():
    check_code_and_fresh_filter()
    check_paired_histories()
    check_rate_crossovers()
    check_reset_masks()
    check_dephasing()


if __name__ == "__main__":
    main()
