"""Regression for reversing the interaction and history gates."""
from itertools import product
import numpy as np
from dqnr.quantum_history import _run, matched_quantum_order


def test_echo_recovers_population():
    for g in (0, 0.22, 0.61, np.pi / 2):
        for length in range(1, 9):
            for sequence in product("AB", repeat=length):
                assert abs(_run(list(sequence), g, echo=True) - 1.0) < 1e-12


def test_forward_probabilities_preserved():
    result = matched_quantum_order()
    np.testing.assert_allclose(
        [result.ab, result.ba, result.aa, result.bb, result.echo_antisymmetry],
        [0.752333524672903, 0.7149989313606472, 0.4716195623337639,
         0.8738962629895857, 0.0], rtol=0, atol=1e-12,
    )
