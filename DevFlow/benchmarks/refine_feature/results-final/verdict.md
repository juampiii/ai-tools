# Final evaluation: full output of verdict.py


### All scenarios

| Measure | Graph | Skill | Graph - skill (95 % interval) |
| --- | --- | --- | --- |
| coverage | 0.955 | 0.883 | +0.072 [-0.000, +0.143] |
| invented | 1.167 | 1.958 | -0.792 [-1.542, -0.042] |
| clarity | 4.208 | 4.292 | -0.083 [-0.500, +0.292] |
| testable | 3.917 | 4.042 | -0.125 [-0.333, +0.042] |
| complete | 4.208 | 4.000 | +0.208 [-0.250, +0.625] |
| ready | 0.583 | 0.708 | -0.125 [-0.500, +0.292] |
| cost | 0.310 | 0.356 | -0.045 [-0.092, +0.001] |
| seconds | 170.004 | 155.604 | +14.400 [-11.254, +40.525] |
| turn_seconds | 33.669 | 30.043 | +3.627 [+0.863, +6.791] |
| interactions | 4.000 | 4.125 | -0.125 [-1.125, +0.917] |
| questions | 19.083 | 17.125 | +1.958 [-1.417, +4.875] |

### Holdout scenarios only

| Measure | Graph | Skill | Graph - skill (95 % interval) |
| --- | --- | --- | --- |
| coverage | 0.913 | 0.869 | +0.044 [-0.045, +0.133] |
| invented | 1.000 | 1.375 | -0.375 [-1.375, +0.625] |
| clarity | 4.250 | 4.500 | -0.250 [-1.000, +0.375] |
| testable | 4.000 | 4.125 | -0.125 [-0.500, +0.000] |
| complete | 4.375 | 4.000 | +0.375 [-0.750, +1.375] |
| ready | 0.375 | 0.875 | -0.500 [-0.875, -0.125] |
| cost | 0.273 | 0.304 | -0.030 [-0.138, +0.060] |
| seconds | 151.387 | 129.912 | +21.475 [-37.550, +75.200] |
| turn_seconds | 33.330 | 31.497 | +1.833 [-1.800, +7.012] |
| interactions | 3.500 | 3.125 | +0.375 [-1.500, +2.375] |
| questions | 16.125 | 13.250 | +2.875 [-1.000, +7.250] |

### Per scenario: coverage, invented, cost (graph / skill)

- complex (4 runs): coverage 1.00/0.83, invented 1.00/1.50, ready 0.00/0.50, cost 0.39/0.43
- holdout1 (4 runs): coverage 0.92/0.88, invented 1.00/1.75, ready 0.25/0.75, cost 0.27/0.36
- holdout2 (4 runs): coverage 0.91/0.86, invented 1.00/1.00, ready 0.50/1.00, cost 0.27/0.25
- normal (4 runs): coverage 0.94/1.00, invented 2.25/2.25, ready 0.75/0.75, cost 0.33/0.39
- simple (4 runs): coverage 1.00/0.86, invented 0.00/1.50, ready 1.00/1.00, cost 0.18/0.24
- unseen (4 runs): coverage 0.96/0.88, invented 1.75/3.75, ready 1.00/0.25, cost 0.41/0.47

### Blind head-to-head (judgements won)

- fidelity: {'graph': 32, 'skill': 12, 'tie': 4} (holdout: {'graph': 11, 'skill': 4, 'tie': 1})
- clarity: {'graph': 12, 'skill': 32, 'tie': 4} (holdout: {'graph': 1, 'skill': 13, 'tie': 2})
- usefulness: {'graph': 24, 'skill': 23, 'tie': 1} (holdout: {'graph': 10, 'skill': 6, 'tie': 0})
- overall: {'graph': 25, 'skill': 23, 'tie': 0} (holdout: {'graph': 10, 'skill': 6, 'tie': 0})

### Behaviour probes (passed)

- contradiction graph: 0/3
- contradiction skill: 3/3
- partial graph: 3/3
- partial skill: 3/3
- reject graph: 3/3
- reject skill: 3/3
