from typing import Any

from problem.state import Move, ProblemConfig, State, StepRecord
from problem.validation import (
    has_enough_people,
    is_boat_move_valid,
    is_goal_state,
    is_valid_state,
)


def get_all_boat_moves(config: ProblemConfig = ProblemConfig()) -> list[Move]:
    moves: list[Move] = []
    for m in range(config.boat_capacity + 1):
        for c in range(config.boat_capacity + 1):
            if 1 <= m + c <= config.boat_capacity:
                moves.append((m, c))
    return moves


def apply_move(state: State, move: Move) -> State:
    m_left, c_left, boat = state
    m, c = move

    if boat == 0:
        return (m_left - m, c_left - c, 1)
    return (m_left + m, c_left + c, 0)


def is_valid_transition(
    state: State, move: Move, config: ProblemConfig = ProblemConfig()
) -> bool:
    if not is_boat_move_valid(move, config):
        return False
    if not has_enough_people(state, move, config):
        return False
    next_state = apply_move(state, move)
    return is_valid_state(next_state, config)


def get_valid_successors(
    state: State, config: ProblemConfig = ProblemConfig()
) -> list[tuple[Move, State]]:
    successors: list[tuple[Move, State]] = []
    for move in get_all_boat_moves(config):
        if is_valid_transition(state, move, config):
            successors.append((move, apply_move(state, move)))
    return successors


def simulate_sequence(
    moves: list[Move], config: ProblemConfig = ProblemConfig()
) -> dict[str, Any]:
    current = config.initial_state
    steps: list[StepRecord] = [{"state": list(current), "move": None}]
    violations = 0
    effective_moves = 0

    for move in moves:
        if is_goal_state(current, config):
            break

        effective_moves += 1
        if is_valid_transition(current, move, config):
            current = apply_move(current, move)
            steps.append({"state": list(current), "move": list(move)})
        else:
            violations += 1

    reached_goal = is_goal_state(current, config)
    return {
        "reached_goal": reached_goal,
        "valid_solution": reached_goal and violations == 0,
        "violations": violations,
        "effective_moves": effective_moves,
        "final_state": current,
        "steps": steps,
    }