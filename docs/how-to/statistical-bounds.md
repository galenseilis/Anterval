# Constructing Statistical Bounds

Anterval provides functions for constructing intervals from statistical
summary information.

## Brunk-Boyd-Hawkins Bounds

The Brunk-Boyd-Hawkins bounds provide position-specific bounds for
observations in a sorted sample when the arithmetic mean and population
standard deviation (using divisor n) are known.

```python
from anterval.bounds import brunk_boyd_hawkins

bounds = brunk_boyd_hawkins(
    mean=83 / 30,
    stddev=(2021 / 870) ** 0.5,
    n=30,
)

for i, interval in enumerate(bounds, start=1):
    print(f"Observation {i}: {interval}")
```

The function returns one closed interval for each order statistic.
These intervals describe the mathematically possible range of each
observation given the supplied summary statistics.
