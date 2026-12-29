from problem.state import Move, ProblemConfig, State


def is_valid_state(state: State, config: ProblemConfig = ProblemConfig()) -> bool:
    m_left, c_left, boat = state

    if boat not in (0, 1):
        return False
    if not (0 <= m_left <= config.missionaries and 0 <= c_left <= config.cannibals):
        return False

    m_right = config.missionaries - m_left
    c_right = config.cannibals - c_left

    left_safe = m_left == 0 or m_left >= c_left
    right_safe = m_right == 0 or m_right >= c_right

    return left_safe and right_safe


def is_goal_state(state: State, config: ProblemConfig = ProblemConfig()) -> bool:
    return state == config.goal_state


def is_boat_move_valid(move: Move, config: ProblemConfig = ProblemConfig()) -> bool:
    m, c = move
    total = m + c
    return m >= 0 and c >= 0 and 1 <= total <= config.boat_capacity


def has_enough_people(
    state: State, move: Move, config: ProblemConfig = ProblemConfig()
) -> bool:
    m_left, c_left, boat = state
    m, c = move

    if boat == 0:
        return m <= m_left and c <= c_left

    m_right = config.missionaries - m_left
    c_right = config.cannibals - c_left
    return m <= m_right and c <= c_right