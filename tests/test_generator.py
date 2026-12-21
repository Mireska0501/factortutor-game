"""Tests for the FactorTutor problem generator.

Every generated problem must be verified by SymPy expansion, respect its
tier's difficulty range, and cover the expected kinds.
"""

import re

import pytest
from sympy import Symbol, expand
from sympy.parsing.sympy_parser import (
    convert_xor,
    parse_expr,
    standard_transformations,
)

from factortutor.generator import TIERS, generate_problem

x = Symbol("x")


def _parse(text):
    return parse_expr(
        text, local_dict={"x": x},
        transformations=standard_transformations + (convert_xor,),
    )


def _coeffs(problem):
    return [int(c) for c in _parse(problem).as_poly(x).all_coeffs()]


@pytest.mark.parametrize("tier", TIERS)
def test_generated_answer_expands_to_problem(tier):
    for seed in range(30):
        p = generate_problem(tier, seed=seed)
        assert expand(_parse(p.problem)) == expand(_parse(p.factored))
        assert p.tier == tier
        assert p.degree in (2, 3)


def test_easy_is_small_monic_quadratic():
    for seed in range(30):
        p = generate_problem("easy", seed=seed)
        assert p.degree == 2
        assert p.kind == "monic quadratic"
        coeffs = _coeffs(p.problem)
        assert coeffs[0] == 1  # monic
        assert abs(coeffs[1]) <= 10 and abs(coeffs[2]) <= 25


def test_medium_includes_variety():
    kinds = {generate_problem("medium", seed=s).kind for s in range(60)}
    assert "difference of squares" in kinds
    assert "common factor" in kinds
    assert "monic quadratic" in kinds


def test_medium_difference_of_squares_shape():
    found = False
    for seed in range(60):
        p = generate_problem("medium", seed=seed)
        if p.kind == "difference of squares":
            found = True
            coeffs = _coeffs(p.problem)
            assert len(coeffs) == 3 and coeffs[1] == 0 and coeffs[2] < 0
    assert found


def test_hard_includes_non_monic_and_squares():
    kinds = {generate_problem("hard", seed=s).kind for s in range(60)}
    assert "non-monic quadratic" in kinds
    assert "perfect square" in kinds


def test_hard_non_monic_has_leading_coefficient():
    found = False
    for seed in range(60):
        p = generate_problem("hard", seed=seed)
        if p.kind == "non-monic quadratic":
            found = True
            assert abs(_coeffs(p.problem)[0]) >= 2
    assert found


def test_bangkok_includes_cubic_three_factor():
    kinds = {generate_problem("bangkok", seed=s).kind for s in range(60)}
    assert "cubic three-factor" in kinds


def test_bangkok_cubic_is_degree_three_with_three_factors():
    from sympy import factor_list

    found = False
    for seed in range(60):
        p = generate_problem("bangkok", seed=seed)
        if p.kind == "cubic three-factor":
            found = True
            assert p.degree == 3
            # three linear factors (a zero root gives a bare `x` factor)
            coeff, pairs = factor_list(_parse(p.factored), x)
            assert sum(exp for _fac, exp in pairs) == 3
    assert found


def test_problems_are_fresh_across_seeds():
    problems = {generate_problem("easy", seed=s).problem for s in range(20)}
    assert len(problems) >= 15  # random generation, not a fixed list


def test_unknown_tier_rejected():
    with pytest.raises(ValueError):
        generate_problem("impossible")


def test_generated_problems_are_diagnosable():
    """A generated problem's own answer must diagnose as correct, and a
    deliberately wrong sign-flip must diagnose as a sign error."""
    from factortutor.core import diagnose

    for seed in range(10):
        p = generate_problem("easy", seed=seed)
        assert diagnose(p.problem, p.factored).is_correct
    assert diagnose("x^2 - 5x + 6", "(x+2)(x+3)").misconception == "sign_error"


def test_problem_string_uses_caret_notation():
    for tier in TIERS:
        p = generate_problem(tier, seed=1)
        assert "**" not in p.problem
        assert re.search(r"x\^2|x\^3", p.problem)
