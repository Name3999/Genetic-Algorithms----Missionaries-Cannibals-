from problem import (
    ProblemConfig,
    apply_move,
    get_all_boat_moves,
    get_valid_successors,
    is_goal_state,
    is_valid_state,
    is_valid_transition,
    simulate_sequence,
)


def test_initial_and_goal_states():
    config = ProblemConfig()
    assert config.initial_state == (3, 3, 0)
    assert config.goal_state == (0, 0, 1)
    assert is_valid_state(config.initial_state, config)
    assert is_valid_state(config.goal_state, config)
    assert is_goal_state((0, 0, 1), config)
    assert not is_goal_state((3, 3, 0), config)


def test_invalid_states():
    config = ProblemConfig()
    assert not is_valid_state((2, 3, 0), config)
    assert not is_valid_state((1, 2, 1), config)
    assert not is_valid_state((2, 1, 0), config)
    assert not is_valid_state((1, 0, 0), config)
    assert not is_valid_state((-1, 3, 0), config)
    assert not is_valid_state((3, 3, 2), config)


def test_invalid_boat_moves():
    config = ProblemConfig()
    start = config.initial_state
    assert not is_valid_transition(start, (0, 0), config)
    assert not is_valid_transition(start, (2, 1), config)
    assert not is_valid_transition(start, (3, 0), config)
    assert not is_valid_transition(start, (1, 0), config)


def test_valid_successors_from_start():
    config = ProblemConfig()
    successors = get_valid_successors(config.initial_state, config)
    moves = {move for move, _ in successors}
    assert moves == {(0, 1), (0, 2), (1, 1)}


def test_boat_moves_generation():
    config = ProblemConfig(boat_capacity=2)
    assert set(get_all_boat_moves(config)) == {(0, 1), (0, 2), (1, 0), (1, 1), (2, 0)}


def test_known_optimal_solution_sequence():
    config = ProblemConfig()
    optimal_moves = [
        (0, 2),
        (0, 1),
        (0, 2),
        (0, 1),
        (2, 0),
        (1, 1),
        (2, 0),
        (0, 1),
        (0, 2),
        (0, 1),
        (0, 2),
    ]
    result = simulate_sequence(optimal_moves, config)
    assert result["reached_goal"] is True
    assert result["valid_solution"] is True
    assert result["violations"] == 0
    assert result["effective_moves"] == 11
    assert len(result["steps"]) == 12
    assert apply_move((3, 3, 0), (0, 2)) == (3, 1, 1)