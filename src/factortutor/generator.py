"""Auto-generated polynomial factorization problems for FactorTutor.

Every problem is generated fresh from random coefficients within the
level's range, and the answer is computed at generation time with SymPy,
so diagnosis (expand-and-compare) always works.

Difficulty by tier (city size grows with the tier):
- easy:   small monic quadratics, roots in [-5, 5]
- medium: mixed signs, difference of squares, common factor; roots in [-9, 9]
- hard:   non-monic quadratics, perfect squares, larger coefficients
- bangkok (final boss): cubic three-factor problems

The frontend asks the backend for a problem of a given tier; the backend
never sends the answer until the player asks for it (or it is needed for
diagnosis), so a player cannot cheat by reading the page source.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from sympy import Symbol, expand, factor

x = Symbol("x")

__all__ = ["Problem", "TIERS", "generate_problem"]

TIERS = ("easy", "medium", "hard", "bangkok")


@dataclass(frozen=True)
class Problem:
    """One generated problem (answer included for the server only)."""

    problem: str
    factored: str
    kind: str
    tier: str
    degree: int

    def public(self) -> dict:
        """What the frontend is allowed to see (no answer)."""
        return {
            "problem": self.problem,
            "kind": self.kind,
            "tier": self.tier,
            "degree": self.degree,
        }


def _fmt(expr) -> str:
    """SymPy expression -> readable string with ^ for powers."""
    return str(expr).replace("**", "^")


def _rand_nonzero(rng: random.Random, lo: int, hi: int) -> int:
    v = 0
    while v == 0:
        v = rng.randint(lo, hi)
    return v


def _monic_quadratic(rng: random.Random, root_range: int) -> tuple[str, str]:
    a = rng.randint(-root_range, root_range)
    b = rng.randint(-root_range, root_range)
    while b == a:
        b = rng.randint(-root_range, root_range)
    expr = expand((x + a) * (x + b))
    return _fmt(expr), _fmt(factor(expr))


def _difference_of_squares(rng: random.Random, root_range: int) -> tuple[str, str]:
    a = rng.randint(2, root_range)
    expr = expand((x - a) * (x + a))
    return _fmt(expr), _fmt(factor(expr))


def _perfect_square(rng: random.Random, root_range: int) -> tuple[str, str]:
    a = _rand_nonzero(rng, -root_range, root_range)
    expr = expand((x + a) ** 2)
    return _fmt(expr), _fmt(factor(expr))


def _common_factor(rng: random.Random, root_range: int) -> tuple[str, str]:
    g = rng.randint(2, 5)
    a = _rand_nonzero(rng, -root_range, root_range)
    b = _rand_nonzero(rng, -root_range, root_range)
    expr = expand(g * x * (x + a)) if rng.random() < 0.5 else expand(g * (x + a) * (x + b))
    return _fmt(expr), _fmt(factor(expr))


def _non_monic_quadratic(rng: random.Random, root_range: int) -> tuple[str, str]:
    lead = rng.randint(2, 5)
    a = _rand_nonzero(rng, -root_range, root_range)
    b = _rand_nonzero(rng, -root_range, root_range)
    expr = expand((lead * x + a) * (x + b))
    return _fmt(expr), _fmt(factor(expr))


def _cubic_three_factor(rng: random.Random) -> tuple[str, str]:
    roots = set()
    while len(roots) < 3:
        roots.add(rng.randint(-6, 6))
    a, b, c = sorted(roots)
    expr = expand((x + a) * (x + b) * (x + c))
    return _fmt(expr), _fmt(factor(expr))


_GENERATORS = {
    "easy": [
        (lambda r: _monic_quadratic(r, 5), "monic quadratic"),
    ],
    "medium": [
        (lambda r: _monic_quadratic(r, 9), "monic quadratic"),
        (lambda r: _difference_of_squares(r, 9), "difference of squares"),
        (lambda r: _common_factor(r, 6), "common factor"),
    ],
    "hard": [
        (lambda r: _non_monic_quadratic(r, 9), "non-monic quadratic"),
        (lambda r: _perfect_square(r, 9), "perfect square"),
        (lambda r: _monic_quadratic(r, 12), "monic quadratic"),
        (lambda r: _common_factor(r, 9), "common factor"),
    ],
    "bangkok": [
        (lambda r: _cubic_three_factor(r), "cubic three-factor"),
        (lambda r: _non_monic_quadratic(r, 12), "non-monic quadratic"),
    ],
}


def generate_problem(tier: str, seed: int | None = None) -> Problem:
    """Generate one fresh problem for ``tier``.

    Raises ValueError for an unknown tier. The returned answer is verified
    by expanding it and comparing with the problem.
    """
    if tier not in _GENERATORS:
        raise ValueError(f"Unknown tier {tier!r}; expected one of {TIERS}.")
    rng = random.Random(seed)
    gen, kind = rng.choice(_GENERATORS[tier])
    problem, factored = gen(rng)
    # Verify: the factored answer must expand back to the problem.
    assert expand(_parse(problem)) == expand(_parse(factored)), (
        f"generator bug: {problem} != expand({factored})"
    )
    degree = 3 if kind == "cubic three-factor" else 2
    return Problem(problem=problem, factored=factored, kind=kind,
                   tier=tier, degree=degree)


def _parse(text: str):
    from sympy.parsing.sympy_parser import (
        convert_xor,
        parse_expr,
        standard_transformations,
    )

    return parse_expr(
        text, local_dict={"x": x},
        transformations=standard_transformations + (convert_xor,),
    )
