from functools import cache

from hypothesis import given
from hypothesis import strategies as st

from bot import best_move, empty_squares, has_won, next_player, opponent_of, place

I_WIN = 1
DRAW = 0
I_LOSE = -1


@cache
def perfect_result(board, me):
    """How the game ends if both sides play perfectly, worked out the slow, obvious way."""
    if has_won(board, me):
        return I_WIN
    if has_won(board, opponent_of(me)):
        return I_LOSE
    squares = empty_squares(board)
    if not squares:
        return DRAW
    player = next_player(board)
    results = [perfect_result(place(board, square, player), me) for square in squares]
    return max(results) if player == me else min(results)


def boards_still_in_play():
    """Every board you can reach from an empty one that still has a move to play."""
    found = set()
    to_visit = ["_" * 9]
    while to_visit:
        board = to_visit.pop()
        squares = empty_squares(board)
        is_over = has_won(board, "X") or has_won(board, "O") or not squares
        if is_over or board in found:
            continue
        found.add(board)
        player = next_player(board)
        to_visit += [place(board, square, player) for square in squares]
    return sorted(found, key=fewest_moves_left_first)


def fewest_moves_left_first(board):
    """Hypothesis shrinks towards the start of the list, so the simplest boards go there."""
    return len(empty_squares(board)), board


def test_takes_the_win():
    assert best_move("XX_OO____") == 2


def test_blocks_the_other_player():
    assert best_move("XX_O_____") == 2


@given(st.sampled_from(boards_still_in_play()))
def test_never_throws_a_game_away(board):
    """The rule. The bot's move never makes the result worse than perfect play."""
    me = next_player(board)
    board_after = place(board, best_move(board), me)
    assert perfect_result(board_after, me) == perfect_result(board, me)
