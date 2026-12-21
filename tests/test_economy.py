"""Tests for the FactorTutor heart economy.

Rules: hearts start at 3, cap at 5; 1 heart costs 50 coins; every
10 correct in a row grants +1 heart; hearts never exceed 5.
"""

from factortutor.economy import (
    HEART_COST_COINS,
    MAX_HEARTS,
    START_HEARTS,
    STREAK_HEART_EVERY,
    buy_heart,
    clamp_hearts,
    streak_heart_reward,
)


def test_constants():
    assert START_HEARTS == 3
    assert MAX_HEARTS == 5
    assert HEART_COST_COINS == 50
    assert STREAK_HEART_EVERY == 10


def test_buy_heart_deducts_50_coins_and_adds_1_heart():
    coins, hearts, ok, msg = buy_heart(100, 3)
    assert ok is True
    assert coins == 50
    assert hearts == 4
    assert msg == "ok"


def test_buy_heart_with_exactly_50_coins():
    coins, hearts, ok, _ = buy_heart(50, 2)
    assert (coins, hearts, ok) == (0, 3, True)


def test_cannot_buy_at_5_hearts():
    coins, hearts, ok, msg = buy_heart(1000, 5)
    assert ok is False
    assert (coins, hearts) == (1000, 5)
    assert msg == "shop.heartsFull"


def test_cannot_buy_with_fewer_than_50_coins():
    coins, hearts, ok, msg = buy_heart(49, 3)
    assert ok is False
    assert (coins, hearts) == (49, 3)
    assert msg == "shop.notEnoughCoins"


def test_cannot_buy_with_zero_coins():
    _, _, ok, msg = buy_heart(0, 1)
    assert ok is False
    assert msg == "shop.notEnoughCoins"


def test_buying_repeatedly_stops_at_5():
    coins, hearts = 1000, 3
    for _ in range(5):
        coins, hearts, ok, _ = buy_heart(coins, hearts)
    assert hearts == 5
    assert ok is False  # the last attempt was refused (already full)
    assert coins == 1000 - 2 * 50  # only 2 hearts were actually bought


def test_10_streak_grants_1_heart():
    hearts, granted, msg = streak_heart_reward(10, 3)
    assert (hearts, granted) == (4, True)
    assert msg == "play.streakHeart"


def test_20_streak_grants_again():
    hearts, granted, _ = streak_heart_reward(20, 4)
    assert (hearts, granted) == (5, True)


def test_streak_below_10_grants_nothing():
    for streak in (1, 5, 9, 11, 19):
        hearts, granted, msg = streak_heart_reward(streak, 3)
        assert (hearts, granted, msg) == (3, False, "")


def test_streak_at_5_hearts_shows_full():
    hearts, granted, msg = streak_heart_reward(10, 5)
    assert (hearts, granted) == (5, False)
    assert msg == "shop.heartsFull"


def test_hearts_never_exceed_5():
    assert clamp_hearts(99) == 5
    assert clamp_hearts(5) == 5
    assert clamp_hearts(3) == 3
    assert clamp_hearts(0) == 0
    assert clamp_hearts(-2) == 0
    # streak reward from 5 stays at 5
    hearts, _, _ = streak_heart_reward(30, 5)
    assert hearts == 5
    # buying from 5 stays at 5
    _, hearts, _, _ = buy_heart(500, 5)
    assert hearts == 5
