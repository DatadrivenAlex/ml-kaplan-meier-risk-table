from collections import defaultdict
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class RiskRow:
    time: float
    at_risk: int
    events: int
    censored: int
    survival: float


def risk_table(observations):
    grouped = defaultdict(lambda: [0, 0])
    at_risk = 0
    for time, event in observations:
        if isinstance(time, bool) or not isfinite(time) or time < 0 or not isinstance(event, bool):
            raise ValueError('expected a finite nonnegative duration and a boolean event flag')
        grouped[time][0 if event else 1] += 1
        at_risk += 1
    survival = 1.0
    rows = []
    for time, (events, censored) in sorted(grouped.items()):
        survival *= (at_risk - events) / at_risk
        rows.append(RiskRow(time, at_risk, events, censored, survival))
        at_risk -= events + censored
    return rows
