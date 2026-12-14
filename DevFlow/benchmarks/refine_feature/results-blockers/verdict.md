# Verdict: separating blocking and minor gaps

Against the criteria in criteria.md the change is **not** a success: the ready rate rose but
its interval includes zero (criterion 1), and coverage fell by 0.071, more than the 0.05
allowed (criterion 2). Criteria 3 and 4 hold. In the tables, the 'Graph' column is
graphnew and the 'Skill' column is the variant named above each table.

Columns: Graph = graphnew, Skill = graphold

### All scenarios

| Measure | Graph | Skill | Graph - skill (95 % interval) |
| --- | --- | --- | --- |
| coverage | 0.829 | 0.900 | -0.071 [-0.157, +0.010] |
| invented | 0.389 | 0.778 | -0.389 [-1.056, +0.278] |
| clarity | 4.056 | 4.111 | -0.056 [-0.556, +0.444] |
| testable | 3.944 | 3.944 | +0.000 [-0.167, +0.167] |
| complete | 3.444 | 3.944 | -0.500 [-1.167, +0.167] |
| ready | 0.889 | 0.611 | +0.278 [-0.111, +0.667] |
| cost | 0.158 | 0.268 | -0.110 [-0.169, -0.049] |
| seconds | 90.150 | 144.911 | -54.761 [-88.533, -20.450] |
| turn_seconds | 32.355 | 29.530 | +2.825 [-1.522, +7.231] |
| interactions | 1.889 | 3.944 | -2.056 [-3.333, -0.778] |
| questions | 8.944 | 16.556 | -7.611 [-10.944, -4.333] |

Columns: Graph = graphnew, Skill = skill

### All scenarios

| Measure | Graph | Skill | Graph - skill (95 % interval) |
| --- | --- | --- | --- |
| coverage | 0.829 | 0.876 | -0.047 [-0.130, +0.023] |
| invented | 0.389 | 1.389 | -1.000 [-1.778, -0.111] |
| clarity | 4.056 | 4.167 | -0.111 [-0.444, +0.222] |
| testable | 3.944 | 4.000 | -0.056 [-0.222, +0.000] |
| complete | 3.444 | 3.833 | -0.389 [-0.944, +0.167] |
| ready | 0.889 | 0.556 | +0.333 [+0.056, +0.611] |
| cost | 0.158 | 0.399 | -0.240 [-0.295, -0.183] |
| seconds | 90.150 | 188.233 | -98.083 [-127.772, -65.100] |
| turn_seconds | 32.355 | 31.355 | +1.000 [-3.550, +4.962] |
| interactions | 1.889 | 5.056 | -3.167 [-4.056, -2.111] |
| questions | 8.944 | 19.944 | -11.000 [-14.611, -7.556] |

## Ready stories and product owner audit

```
graphold runs 18 errors 0 | ready 11 coverage of ready 0.914 invented of ready 0.91 lowest coverage of ready 0.67 | PO unsupported 0 missed 16
   ready per scenario {'holdout3': 3, 'holdout4': 0, 'holdout5': 2, 'holdout6': 1, 'holdout7': 3, 'holdout8': 2}
graphnew runs 18 errors 0 | ready 16 coverage of ready 0.818 invented of ready 0.44 lowest coverage of ready 0.64 | PO unsupported 0 missed 17
   ready per scenario {'holdout3': 3, 'holdout4': 3, 'holdout5': 3, 'holdout6': 2, 'holdout7': 3, 'holdout8': 2}
skill runs 18 errors 0 | ready 10 coverage of ready 0.855 invented of ready 1.2 lowest coverage of ready 0.5 | PO unsupported 11 missed 11
   ready per scenario {'holdout3': 2, 'holdout4': 1, 'holdout5': 3, 'holdout6': 1, 'holdout7': 2, 'holdout8': 1}
```
