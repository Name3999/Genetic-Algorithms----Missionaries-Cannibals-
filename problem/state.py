from dataclasses import dataclass
from typing import Any, Optional, TypedDict

State = tuple[int, int, int]
Move = tuple[int, int]


@dataclass(frozen=True)
class ProblemConfig:
    missionaries: int = 3
    cannibals: int = 3
    boat_capacity: int = 2

    @property
    def initial_state(self) -> State:
        return (self.missionaries, self.cannibals, 0)

    @property
    def goal_state(self) -> State:
        return (0, 0, 1)


class StepRecord(TypedDict):
    state: list[int]
    move: Optional[list[int]]


class AlgorithmResult(TypedDict):
    solved: bool
    algorithm: str
    steps: list[StepRecord]
    moves: int
    explored_states: int
    execution_time_ms: float
    metadata: dict[str, Any]