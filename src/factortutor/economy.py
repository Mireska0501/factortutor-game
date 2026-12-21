"""Heart economy for FactorTutor.

Rules (shared by the backend tests and the frontend — the frontend
mirrors these exact rules in ``frontend/js/game.js``):

- Hearts start at 3 and are capped at 5; they never go above 5.
- A heart can be bought for 50 coins ("Buy heart (50 coins)").
  Buying is refused at 5 hearts or with fewer than 50 coins.
- Every 10 correct answers in a row grants +1 heart (capped at 5).
  Earning a heart while already at 5 shows "Hearts full (5/5)".
- Hearts are a persistent resource: they carry across stages and are
  part of the save (and of milestone snapshots).

These are pure functions so the rules can be tested without the game.
"""

from __future__ import annotations

MAX_HEARTS = 5
START_HEARTS = 3
HEART_COST_COINS = 50
STREAK_HEART_EVERY = 10

__all__ = [
    "HEART_COST_COINS",
    "MAX_HEARTS",
    "START_HEARTS",
    "STREAK_HEART_EVERY",
    "buy_heart",
    "clamp_hearts",
    "streak_heart_reward",
]


def clamp_hearts(hearts: int) -> int:
    """Clamp a heart count to the valid range [0, MAX_HEARTS]."""
    return max(0, min(MAX_HEARTS, hearts))


def buy_heart(coins: int, hearts: int) -> tuple[int, int, bool, str]:
    """Try to buy 1 heart for 50 coins.

    Returns ``(coins, hearts, ok, message_key)`` where ``message_key`` is
    one of ``"ok"``, ``"shop.heartsFull"`` or ``"shop.notEnoughCoins"``
    (i18n keys, English base).
    """
    if hearts >= MAX_HEARTS:
        return coins, hearts, False, "shop.heartsFull"
    if coins < HEART_COST_COINS:
        return coins, hearts, False, "shop.notEnoughCoins"
    return coins - HEART_COST_COINS, hearts + 1, True, "ok"


def streak_heart_reward(streak: int, hearts: int) -> tuple[int, bool, str]:
    """Apply the streak reward after a correct answer.

    Every 10 correct answers in a row grants +1 heart (capped at 5).
    Returns ``(hearts, granted, message_key)`` where ``message_key`` is
    ``"play.streakHeart"`` when a heart was granted, ``"shop.heartsFull"``
    when the streak hit a multiple of 10 but hearts were already full,
    and ``""`` otherwise.
    """
    if streak <= 0 or streak % STREAK_HEART_EVERY != 0:
        return hearts, False, ""
    if hearts >= MAX_HEARTS:
        return hearts, False, "shop.heartsFull"
    return hearts + 1, True, "play.streakHeart"
