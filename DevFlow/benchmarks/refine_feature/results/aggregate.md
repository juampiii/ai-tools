| Scenario | Variant | Run | Closed | Interactions | Calls | Seconds | In tokens | Out tokens | Cost ($) | Facts | Invented | Clarity | Testable | Complete |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | graph | 1 | yes | 4 | 9 | 123.8 | 40453 | 11128 | 0.1909 | 7/7 | 0 | 4 | 4 | 4 |
| simple | graph | 2 | yes | 3 | 8 | 92.0 | 32028 | 8336 | 0.1452 | 7/7 | 0 | 5 | 4 | 4 |
| simple | skill | 1 | yes | 1 | 2 | 68.2 | 266466 | 6629 | 0.1836 | 7/7 | 2 | 5 | 5 | 5 |
| simple | skill | 2 | yes | 2 | 3 | 86.8 | 410266 | 8378 | 0.2334 | 6/7 | 2 | 4 | 4 | 4 |
| normal | graph | 1 | yes | 4 | 9 | 143.7 | 43103 | 13416 | 0.2248 | 5/9 | 0 | 4 | 4 | 3 |
| normal | graph | 2 | yes | 3 | 8 | 112.2 | 36174 | 10975 | 0.1778 | 6/9 | 1 | 4 | 4 | 4 |
| normal | skill | 1 | yes | 2 | 3 | 137.9 | 560888 | 13012 | 0.3053 | 8/9 | 0 | 4 | 5 | 4 |
| normal | skill | 2 | yes | 3 | 4 | 156.9 | 485963 | 15800 | 0.3083 | 8/9 | 0 | 4 | 4 | 4 |
| complex | graph | 1 | yes | 3 | 8 | 136.6 | 45965 | 14113 | 0.2211 | 11/13 | 0 | 4 | 4 | 4 |
| complex | graph | 2 | yes | 3 | 9 | 108.1 | 35013 | 10786 | 0.1666 | 10/13 | 0 | 4 | 4 | 4 |
| complex | skill | 1 | no | 6 | 6 | 235.7 | 870525 | 23408 | 0.5025 | 11/13 | 0 | 4 | 4 | 4 |
| complex | skill | 2 | yes | 4 | 5 | 195.6 | 674284 | 18197 | 0.3724 | 11/13 | 0 | 4 | 4 | 4 |

| Scenario | Variant | Runs | Closed | Avg cost ($) | Avg seconds | Avg in+out tokens | Avg facts covered | Avg invented |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | graph | 2 | 2/2 | 0.168 | 108 | 45972 | 100% | 0.0 |
| simple | skill | 2 | 2/2 | 0.209 | 78 | 345870 | 93% | 2.0 |
| normal | graph | 2 | 2/2 | 0.201 | 128 | 51834 | 61% | 0.5 |
| normal | skill | 2 | 2/2 | 0.307 | 147 | 537832 | 89% | 0.0 |
| complex | graph | 2 | 2/2 | 0.194 | 122 | 52938 | 81% | 0.0 |
| complex | skill | 2 | 1/2 | 0.437 | 216 | 793207 | 85% | 0.0 |
