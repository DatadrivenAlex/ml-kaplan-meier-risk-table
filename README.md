# Kaplan–Meier risk table

Estimate a survival curve from synthetic event times and right-censored observations.

This is a small educational Python lab using synthetic examples. It does not call a live model or an external service and is not a production integration.

## Quick example

```python
from lab import risk_table
for row in risk_table([(1, True), (2, False), (3, True)]):
    print(row.time, row.at_risk, row.survival)
```

## Design and scope

Each pair contains an observed duration and an event flag. At each distinct duration, tied events are evaluated over the entire risk set, including observations censored at that duration; all tied exits are removed before the next row. The curve starts at 1.0 before the first event. This lab does not implement left truncation, competing risks or confidence intervals and does not extrapolate beyond follow-up.

## Run the tests

No third-party Python dependencies. From the repository root:

```sh
python -m unittest discover -v
python demo.py
```
