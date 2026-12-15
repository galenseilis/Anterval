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

## Mathematical attribution

The bounds combine two classical results:

- The Brunk inequalities provide bounds for the minimum and maximum
  observations.
- The Boyd-Hawkins inequalities provide bounds for the interior
  order statistics.

The standard deviation uses divisor n (population standard deviation).

Reference:

Jensen, S. T., and Styan, G. P. H. (1999).
Some comments and a bibliography on the Laguerre-Samuelson inequality
with extensions and applications in statistics and matrix theory.

Full reference:

Jensen, S. T., and Styan, G. P. H. (2001).
Some comments and a bibliography on the Laguerre-Samuelson inequality
with extensions and applications in statistics and matrix theory.
\n