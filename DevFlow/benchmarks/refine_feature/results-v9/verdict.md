# Fixed graph against the skill, and against itself without tracker context

Measured before the last change that stops "out of scope" from counting as a contradiction.


### All scenarios

| Measure | Graph | Skill | Graph - skill (95 % interval) |
| --- | --- | --- | --- |
| coverage | 0.966 | 0.883 | +0.083 [+0.008, +0.153] |
| invented | 0.667 | 1.958 | -1.292 [-1.792, -0.792] |
| clarity | 4.125 | 4.292 | -0.167 [-0.500, +0.167] |
| testable | 3.958 | 4.042 | -0.083 [-0.292, +0.083] |
| complete | 4.208 | 4.000 | +0.208 [-0.167, +0.542] |
| ready | 0.333 | 0.708 | -0.375 [-0.667, -0.083] |
| cost | 0.311 | 0.356 | -0.045 [-0.117, +0.028] |
| seconds | 151.412 | 155.604 | -4.192 [-40.292, +31.163] |
| turn_seconds | 27.580 | 30.043 | -2.463 [-5.251, +0.058] |
| interactions | 4.542 | 4.125 | +0.417 [-0.708, +1.583] |
| questions | 18.542 | 17.125 | +1.417 [-3.208, +5.458] |

### Holdout scenarios only

| Measure | Graph | Skill | Graph - skill (95 % interval) |
| --- | --- | --- | --- |
| coverage | 0.978 | 0.869 | +0.109 [+0.041, +0.164] |
| invented | 0.375 | 1.375 | -1.000 [-1.750, -0.250] |
| clarity | 4.125 | 4.500 | -0.375 [-0.750, +0.000] |
| testable | 4.000 | 4.125 | -0.125 [-0.500, +0.000] |
| complete | 4.500 | 4.000 | +0.500 [+0.000, +1.000] |
| ready | 0.250 | 0.875 | -0.625 [-1.000, -0.250] |
| cost | 0.348 | 0.304 | +0.044 [-0.032, +0.103] |
| seconds | 168.150 | 129.912 | +38.238 [-4.400, +69.638] |
| turn_seconds | 29.108 | 31.497 | -2.390 [-7.976, +2.372] |
| interactions | 5.000 | 3.125 | +1.875 [+0.875, +3.250] |
| questions | 18.875 | 13.250 | +5.625 [+2.500, +9.625] |

### Per scenario: coverage, invented, cost (graph / skill)

- complex (4 runs): coverage 1.00/0.83, invented 0.50/1.50, ready 0.25/0.50, cost 0.29/0.43
- holdout1 (4 runs): coverage 0.98/0.88, invented 0.25/1.75, ready 0.00/0.75, cost 0.39/0.36
- holdout2 (4 runs): coverage 0.98/0.86, invented 0.50/1.00, ready 0.50/1.00, cost 0.30/0.25
- normal (4 runs): coverage 0.94/1.00, invented 0.75/2.25, ready 0.25/0.75, cost 0.30/0.39
- simple (4 runs): coverage 1.00/0.86, invented 0.25/1.50, ready 1.00/1.00, cost 0.17/0.24
- unseen (4 runs): coverage 0.90/0.88, invented 1.75/3.75, ready 0.00/0.25, cost 0.41/0.47

### Blind head-to-head (judgements won)

- fidelity: {'graph': 32, 'skill': 10, 'tie': 6} (holdout: {'graph': 12, 'skill': 4, 'tie': 0})
- clarity: {'graph': 14, 'skill': 30, 'tie': 4} (holdout: {'graph': 3, 'skill': 12, 'tie': 1})
- usefulness: {'graph': 22, 'skill': 23, 'tie': 3} (holdout: {'graph': 11, 'skill': 4, 'tie': 1})
- overall: {'graph': 29, 'skill': 19, 'tie': 0} (holdout: {'graph': 12, 'skill': 4, 'tie': 0})

### Behaviour probes (passed)

- contradiction graph: 3/3
- contradiction skill: 3/3
- partial graph: 3/3
- partial skill: 3/3
- reject graph: 3/3
- reject skill: 3/3

## With context (Graph) against title only (Skill column)

Columns: Graph = graph, Skill = titleonly

### All scenarios

| Measure | Graph | Skill | Graph - skill (95 % interval) |
| --- | --- | --- | --- |
| coverage | 0.966 | 0.960 | +0.006 [-0.036, +0.055] |
| invented | 0.667 | 0.500 | +0.167 [-0.333, +0.750] |
| clarity | 4.125 | 3.958 | +0.167 [-0.125, +0.458] |
| testable | 3.958 | 3.917 | +0.042 [-0.167, +0.292] |
| complete | 4.208 | 3.917 | +0.292 [-0.083, +0.750] |
| ready | 0.333 | 0.458 | -0.125 [-0.458, +0.208] |
| cost | 0.311 | 0.244 | +0.067 [+0.015, +0.118] |
| seconds | 151.412 | 119.404 | +32.008 [+9.217, +55.413] |
| turn_seconds | 27.580 | 25.542 | +2.038 [-1.356, +5.866] |
| interactions | 4.542 | 3.750 | +0.792 [-0.375, +1.792] |
| questions | 18.542 | 16.458 | +2.083 [-0.625, +4.792] |

## Sensitivity

```
unsupported graph total 1 runs affected 1
unsupported skill total 12 runs affected 5
missed_facts graph total 10 runs affected 6
missed_facts skill total 13 runs affected 6

without pairs with a wrong PO answer: 18 pairs
coverage [0.964, 0.88] +0.077 [-0.020, +0.172]
invented [0.444, 1.667] -1.431 [-2.167, -0.792]

also without pairs with 3+ missed facts: 17 pairs
coverage [0.967, 0.888] +0.072 [-0.023, +0.168]
invented [0.471, 1.706] -1.458 [-2.208, -0.833]

head-to-head share for graph minus skill, per scenario then bootstrap
fidelity +0.458 [+0.021, +0.833] {'complex': 0.5, 'holdout1': 1, 'holdout2': 0, 'normal': 0.75, 'simple': 0.62, 'unseen': -0.12}
clarity -0.333 [-0.667, +0.021] {'complex': -0.12, 'holdout1': -0.5, 'holdout2': -0.62, 'normal': -0.12, 'simple': -0.38, 'unseen': -0.25}
usefulness -0.021 [-0.625, +0.562] {'complex': -1, 'holdout1': 0.88, 'holdout2': 0, 'normal': 0, 'simple': 0.75, 'unseen': -0.75}
overall +0.208 [-0.292, +0.708] {'complex': -0.25, 'holdout1': 1, 'holdout2': 0, 'normal': 0.5, 'simple': 0.5, 'unseen': -0.5}

stories
graph words 1054 stories with Spanish questions 0 ready 8 of 24
skill words 1045 stories with Spanish questions 0 ready 17 of 24
complex skill-1 yes-close ready
complex skill-3 close-now not ready
complex skill-4 yes-close not ready
holdout1 skill-3 close-now not ready
normal skill-1 close-now not ready
unseen skill-1 close-now not ready
unseen skill-2 close-now not ready
unseen skill-3 close-now not ready
unseen skill-4 yes-close ready
```
