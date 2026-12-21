# Sparqloscope results

One cold run per query after an engine restart (QLever's cache cleared before each query), at the client, HTTP included. Failed and timed-out queries count as 2 x the timeout in the geometric means, as on the QLever evaluation site. A query whose answer (row count, or the value of a one-row answer) differs from the majority is wrong: it is left out of that engine's geometric means, counted in the wrong row, marked in the per-query table and listed in the last section. The majority is at least two engines, and more than half of those that answered.

## bsbm-2785 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 0.594 | 1.84 | 2.217 | 6.128 | 15.418 | 0.479 |
| answered | 102 | 101 | 98 | 102 | 102 | 101 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 0 | 1 |
| **geometric mean** | **5.3 ms** | **77.8 ms** | **13.8 ms** | **117.3 ms** | **74.0 ms** | **3.9 ms** |
| join | 6.6 ms | 59.2 ms | 20.2 ms | 84.3 ms | 40.6 ms | 2.7 ms |
| optional | 6.5 ms | 185.4 ms | 21.3 ms | 225.7 ms | 147.7 ms | 2.1 ms |
| minus | 6.4 ms | 87.5 ms | 15.8 ms | 98.0 ms | 65.3 ms | 2.2 ms |
| exists | 6.1 ms | 369.1 ms | 16.9 ms | 141.1 ms | 296.6 ms | 2.3 ms |
| union | 6.1 ms | 279.6 ms | 16.4 ms | 178.4 ms | 66.1 ms | 2.3 ms |
| group by / distinct | 6.0 ms | 43.7 ms | 9.1 ms | 97.4 ms | 59.6 ms | 7.1 ms |
| property path | 2.4 ms | 29.2 ms | 5.7 ms | 76.6 ms | 14.0 ms | 6.2 ms |
| regex / string | 3.7 ms | 14.8 ms | 23.6 ms | 37.9 ms | 35.9 ms | 4.7 ms |
| result size | 24.8 ms | 69.5 ms | 108.4 ms | 151.9 ms | 106.8 ms | 28.5 ms |
| numeric | 5.6 ms | 24.7 ms | 5.9 ms | 79.6 ms | 55.6 ms | 5.6 ms |
| filter / language | 1.7 ms | 191.5 ms | 7.1 ms | 97.7 ms | 29.1 ms | 3.9 ms |
| date | 8.3 ms | 33.5 ms | 5.6 ms | 161.3 ms | 128.0 ms | 4.4 ms |
| count | 1.1 ms | 506.0 ms | 3.6 ms | 1.10 s | 264.2 ms | 2.3 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 5.1 ms | 18.8 ms | 23.7 ms | 86.9 ms | 90.0 ms | 4.8 ms |
| join-2-large-small | 3.3 ms | 7.6 ms | 16.4 ms | 36.7 ms | 24.2 ms | 1.8 ms |
| join-2-large-large | 16.8 ms | 479.8 ms | 21.0 ms | 590.5 ms | 158.9 ms | 2.9 ms |
| join-2-largest-result | 10.5 ms | 226.6 ms | 13.8 ms | 303.0 ms | 46.4 ms | 1.8 ms |
| join-2-large-large-with-large-result | 8.9 ms | 192.3 ms | 13.7 ms | 296.4 ms | 43.1 ms | 1.8 ms |
| join-2-large-large-with-small-result | 6.0 ms | 90.0 ms | 22.4 ms | 97.5 ms | 46.4 ms | 1.5 ms |
| join-3-star-largest-sum-of-join-sizes | 12.8 ms | 559.0 ms | 22.8 ms | 513.8 ms | 90.1 ms | 2.9 ms |
| join-3-chain-largest-sum-of-join-sizes | 7.3 ms | 324.6 ms | 20.7 ms | 184.5 ms | 62.3 ms | 5.1 ms |
| join-xlarge-star-on-small-predicates | 3.1 ms | 6.2 ms | 29.4 ms | 8.7 ms | 16.6 ms | 1.5 ms |
| join-xlarge-chain-on-small-predicates | 2.7 ms | 3.1 ms | 27.3 ms | 8.2 ms | 9.3 ms | 1.4 ms |
| optional-join-small-large | 3.3 ms | 8.1 ms | 20.3 ms | 80.1 ms | 25.7 ms | 1.6 ms |
| optional-join-large-small | 3.6 ms | 364.2 ms | 19.7 ms | 1.33 s | 157.4 ms | 1.5 ms |
| optional-join-large-large | 11.3 ms | 376.1 ms | 18.8 ms | 333.7 ms | 277.6 ms | 2.6 ms |
| optional-join-2-large-large-with-large-result | 5.9 ms | 197.7 ms | 13.9 ms | 145.8 ms | 191.9 ms | 1.9 ms |
| optional-join-2-large-large-with-small-join-result-1 | 4.8 ms | 93.0 ms | 26.1 ms | 68.6 ms | 58.9 ms | 2.0 ms |
| optional-join-2-large-large-with-small-join-result-2 | 5.9 ms | 90.1 ms | 25.7 ms | 70.9 ms | 54.7 ms | 1.7 ms |
| optional-join-3-star-1 | 17.7 ms | 722.0 ms | 28.3 ms | 422.4 ms | 409.3 ms | 2.8 ms |
| optional-join-3-star-2 | 12.4 ms | 296.9 ms | 20.9 ms | 488.1 ms | 348.0 ms | 2.4 ms |
| optional-join-3-chain-1 | 6.4 ms | 336.1 ms | 22.0 ms | 241.9 ms | 232.5 ms | 2.5 ms |
| optional-join-3-chain-2 | 4.3 ms | 359.5 ms | 21.0 ms | 272.3 ms | 214.6 ms | 2.7 ms |
| minus-join-small-large | 2.9 ms | 60.8 ms | 13.6 ms | 80.4 ms | 71.9 ms | 1.7 ms |
| minus-join-large-small | 2.8 ms | 26.9 ms | 15.6 ms | 60.0 ms | 70.2 ms | 1.7 ms |
| minus-join-large-large | 12.6 ms | 91.6 ms | 14.0 ms | 115.1 ms | 72.5 ms | 2.5 ms |
| minus-join-2-large-large-with-large-result | 4.7 ms | 68.9 ms | 10.0 ms | 61.1 ms | 30.6 ms | 2.0 ms |
| minus-join-2-large-large-with-small-join-result-1 | 4.0 ms | 18.3 ms | 14.7 ms | 43.0 ms | 18.1 ms | 2.1 ms |
| minus-join-2-large-large-with-small-join-result-2 | 4.7 ms | 16.4 ms | 14.9 ms | 38.1 ms | 18.4 ms | 1.8 ms |
| minus-join-3-star-1 | 14.7 ms | 451.7 ms | 23.6 ms | 252.1 ms | 180.0 ms | 2.7 ms |
| minus-join-3-star-2 | 11.7 ms | 240.0 ms | 18.5 ms | 209.9 ms | 135.5 ms | 2.4 ms |
| minus-join-3-chain-1 | 9.2 ms | 261.0 ms | 17.3 ms | 158.2 ms | 109.2 ms | 2.5 ms |
| minus-join-3-chain-2 | 8.0 ms | 299.2 ms | 19.2 ms | 174.5 ms | 141.6 ms | 2.6 ms |
| exists-join-small-large | 2.9 ms | 5.0 ms | 12.4 ms | 15.9 ms | 52.4 ms | 1.7 ms |
| exists-join-large-small | 3.1 ms | 336.4 ms | 15.4 ms | 200.0 ms | 733.2 ms | 1.7 ms |
| exists-join-large-large | 16.3 ms | 406.1 ms | 20.7 ms | 209.7 ms | 758.9 ms | 2.8 ms |
| exists-join-2-large-large-with-large-result | 5.1 ms | 177.2 ms | 10.0 ms | 130.0 ms | 441.3 ms | 2.1 ms |
| exists-join-2-large-large-with-small-join-result-1 | 4.2 ms | 90.8 ms | 12.6 ms | 70.2 ms | 156.7 ms | 2.3 ms |
| exists-join-2-large-large-with-small-join-result-2 | 4.4 ms | 86.3 ms | 14.5 ms | 65.1 ms | 183.1 ms | 2.0 ms |
| exists-join-3-star-1 | 13.7 ms | 657.5 ms | 25.2 ms | 321.8 ms | 694.5 ms | 2.3 ms |
| exists-join-3-star-2 | 12.8 ms | 646.7 ms | 24.8 ms | 304.2 ms | 513.9 ms | 2.4 ms |
| exists-join-3-chain-1 | 6.6 ms | 324.8 ms | 19.7 ms | 169.2 ms | 191.1 ms | 3.2 ms |
| exists-join-3-chain-2 | 4.1 ms | timeout | 21.2 ms | 476.1 ms | 209.4 ms | 2.6 ms |
| union-no-constraint | 2.3 ms | 84.8 ms | 7.1 ms | 117.1 ms | 62.2 ms | 1.5 ms |
| union-constraint-from-star | 11.4 ms | 411.3 ms | 16.4 ms | 648.1 ms | 72.5 ms | 2.2 ms |
| union-constraint-small-join | 5.5 ms | 179.1 ms | 40.5 ms | 103.6 ms | 53.0 ms | 1.8 ms |
| union-constraint-large-join | 20.1 ms | 404.3 ms | 17.6 ms | 330.9 ms | 67.6 ms | 2.3 ms |
| union-constraint-filter-restrictive | 2.9 ms | 676.2 ms | 14.4 ms | 69.5 ms | 78.2 ms | 4.8 ms |
| multicolumn-join-small | 2.6 ms | 7.8 ms | 15.4 ms | 15.3 ms | 9.6 ms | 3.9 ms |
| multicolumn-join-large | 19.5 ms | 255.4 ms | 23.3 ms | 75.5 ms | 74.9 ms | 11.7 ms |
| group-by-count-object-high-multiplicity | 2.7 ms | 19.0 ms | 8.0 ms | 199.5 ms | 86.4 ms | 4.6 ms |
| group-by-count-object-low-multiplicity | 10.1 ms | 55.7 ms | 8.1 ms | 894.5 ms | 120.8 ms | 7.5 ms |
| group-by-count-object-wrong-sort-order | 11.0 ms | 252.5 ms | 19.0 ms | 183.8 ms | 55.3 ms | 8.3 ms |
| group-by-complex-aggregate | 15.8 ms | 452.6 ms | 22.0 ms | 247.6 ms | 246.9 ms | 16.1 ms |
| group-by-implicit-numeric-baseline | 2.3 ms | 17.3 ms | 6.7 ms | 64.9 ms | 53.0 ms | 3.1 ms |
| group-by-implicit-numeric-sum | 6.7 ms | 16.8 ms | 7.4 ms | 24.9 ms | 61.3 ms | 7.1 ms |
| group-by-implicit-numeric-min | 6.7 ms | 16.4 ms | 7.0 ms | 39.5 ms | 49.0 ms | 4.7 ms |
| group-by-implicit-numeric-max | 4.0 ms | 17.4 ms | 7.1 ms | 25.9 ms | 28.4 ms | 6.0 ms |
| group-by-implicit-numeric-avg | 7.8 ms | 16.6 ms | 7.1 ms | 42.3 ms | 30.1 ms | 7.0 ms |
| group-by-implicit-string-baseline | 1.2 ms | 9.8 ms | 4.9 ms | 384.5 ms | 11.9 ms | 2.8 ms |
| group-by-implicit-string-min | 3.7 ms | 53.9 ms | 5.6 ms | 89.2 ms | 94.5 ms | 11.0 ms |
| group-by-implicit-string-max | 3.8 ms | 51.3 ms | 5.5 ms | 64.6 ms | 87.3 ms | 9.1 ms |
| group-by-string-groupconcat | 58.1 ms | 168.4 ms | 112.1 ms | 155.8 ms | 266.1 ms | 40.1 ms |
| distinct-count-object-high-multiplicity | 4.6 ms | 17.3 ms | 5.4 ms | 28.5 ms | 38.2 ms | 4.7 ms |
| distinct-count-object-low-multiplicity | 5.3 ms | 46.8 ms | 6.3 ms | 80.7 ms | 26.5 ms | 3.1 ms |
| distinct-count-object-wrong-sort-order | 8.0 ms | 287.1 ms | 8.4 ms | 145.4 ms | 48.9 ms | 13.4 ms |
| transitive-path-plus | 1.5 ms | 4.2 ms | 4.7 ms | 46.5 ms | 18.8 ms | 4.2 ms |
| transitive-path-plus-fixed-subject | 1.2 ms | 2.3 ms | 4.6 ms | 6.5 ms | 7.2 ms | 3.6 ms |
| transitive-path-large-join-and-plus | 6.0 ms | 275.7 ms | 7.0 ms | 301.9 ms | 19.6 ms | 10.1 ms |
| transitive-path-small-join-and-plus | 3.0 ms | 272.9 ms | 6.9 ms | 380.7 ms | 14.3 ms | 9.6 ms |
| regex-3-contains | 5.2 ms | 29.6 ms | 25.3 ms | 106.7 ms | 76.0 ms | 5.7 ms |
| regex-3-fixed | 4.4 ms | 26.1 ms | 23.6 ms | 50.7 ms | 25.3 ms | 5.1 ms |
| regex-3 | 4.8 ms | 21.5 ms | 22.9 ms | 29.9 ms | 22.7 ms | 5.5 ms |
| regex-prefix-1 | 2.6 ms | 12.1 ms | ~~5.0 ms~~ wrong | 31.9 ms | 20.8 ms | 4.4 ms |
| regex-prefix-2 | 2.7 ms | 11.7 ms | ~~4.7 ms~~ wrong | 21.1 ms | 21.2 ms | 4.3 ms |
| regex-prefix-3 | 2.8 ms | 11.6 ms | ~~4.7 ms~~ wrong | 30.4 ms | 21.0 ms | 4.4 ms |
| strlen | 3.6 ms | 11.6 ms | 22.6 ms | 27.0 ms | 49.3 ms | 4.3 ms |
| strbefore | 3.8 ms | 13.1 ms | 24.6 ms | 40.7 ms | 71.7 ms | 5.0 ms |
| strafter | 4.1 ms | 12.6 ms | 24.4 ms | 37.5 ms | 41.7 ms | 4.8 ms |
| strstarts | 4.1 ms | 12.2 ms | 23.5 ms | 42.3 ms | 53.0 ms | 4.1 ms |
| strends | 3.7 ms | 12.0 ms | 22.4 ms | 40.4 ms | 40.0 ms | 4.1 ms |
| result-size-tiny | 2.1 ms | 2.5 ms | 3.8 ms | 5.5 ms | 7.7 ms | 3.0 ms |
| result-size-small | 4.4 ms | 7.0 ms | 12.0 ms | 24.6 ms | 18.5 ms | 5.1 ms |
| result-size-medium | 86.6 ms | 452.1 ms | 705.3 ms | 846.9 ms | 534.1 ms | 148.4 ms |
| result-size-large | 102.0 ms | 456.5 ms | 695.7 ms | 855.3 ms | 442.7 ms | 101.5 ms |
| result-size-xlarge | 113.3 ms | 442.2 ms | 665.0 ms | 827.1 ms | 412.5 ms | 82.4 ms |
| numeric-baseline | 3.9 ms | 42.9 ms | 4.5 ms | 85.9 ms | 58.8 ms | 5.9 ms |
| numeric-abs | 6.4 ms | 43.0 ms | 6.4 ms | 91.8 ms | 79.5 ms | 6.2 ms |
| numeric-ceil | 6.2 ms | 29.5 ms | 6.2 ms | 72.4 ms | 59.5 ms | 5.6 ms |
| numeric-floor | 6.2 ms | 17.4 ms | 6.2 ms | 78.1 ms | 61.2 ms | 5.2 ms |
| numeric-round | 6.3 ms | 18.0 ms | 6.1 ms | 60.7 ms | 63.4 ms | 5.3 ms |
| numeric-add | 7.2 ms | 18.9 ms | 6.1 ms | 78.9 ms | 101.3 ms | 5.7 ms |
| numeric-greater | 3.7 ms | 17.5 ms | ~~6.9 ms~~ wrong | 94.7 ms | 15.0 ms | ~~6.7 ms~~ wrong |
| filter-few-results | 1.4 ms | 283.3 ms | 7.9 ms | 52.8 ms | 20.9 ms | 4.1 ms |
| filter-many-results | 1.2 ms | 293.4 ms | 10.1 ms | 210.5 ms | 57.8 ms | 4.3 ms |
| filter-language-en | 2.9 ms | 84.5 ms | 4.4 ms | 83.9 ms | 20.4 ms | 3.4 ms |
| date-year | 8.5 ms | 34.6 ms | 5.8 ms | 194.3 ms | 132.0 ms | 4.5 ms |
| date-month | 7.3 ms | 33.4 ms | 6.1 ms | 147.0 ms | 120.6 ms | 4.4 ms |
| date-day | 9.2 ms | 32.6 ms | 5.1 ms | 147.1 ms | 131.7 ms | 4.3 ms |
| number-of-triples | 1.3 ms | 271.8 ms | 2.5 ms | 812.4 ms | 354.5 ms | 1.9 ms |
| number-of-subjects | 1.1 ms | 310.4 ms | 2.5 ms | 851.0 ms | 305.2 ms | 2.8 ms |
| number-of-predicates | 1.3 ms | 296.0 ms | 2.4 ms | 757.4 ms | 284.8 ms | 1.5 ms |
| number-of-objects | 1.0 ms | 347.0 ms | 2.4 ms | 3.19 s | 299.9 ms | 5.9 ms |
| number-of-literals | 1.1 ms | 1.30 s | 14.5 ms | 1.52 s | 293.1 ms | 1.8 ms |
| number-of-blank-nodes | 1.2 ms | 1.49 s | 4.0 ms | 701.0 ms | 125.6 ms | 1.8 ms |

</details>

Queries where engines disagree (row count, or the value of a one-row answer):

- regex-prefix-1: qlever differ (qlever: ['669']; majority: ['0'])
- regex-prefix-2: qlever differ (qlever: ['259']; majority: ['0'])
- regex-prefix-3: qlever differ (qlever: ['54']; majority: ['0'])
- numeric-greater: qlever, maplib differ (qlever: ['53840'], maplib: ['53840']; majority: ['None'])

## rinf-0076 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 1.082 | 2.11 | 2.462 | 9.019 | 17.11 | 0.735 |
| answered | 102 | 101 | 98 | 102 | 102 | 101 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 0 | 1 |
| **geometric mean** | **3.0 ms** | **81.1 ms** | **10.5 ms** | **108.9 ms** | **77.5 ms** | **3.3 ms** |
| join | 2.9 ms | 56.6 ms | 14.6 ms | 67.7 ms | 41.6 ms | 2.9 ms |
| optional | 4.3 ms | 356.7 ms | 11.4 ms | 397.6 ms | 133.4 ms | 3.2 ms |
| minus | 3.8 ms | 214.7 ms | 11.0 ms | 193.1 ms | 76.3 ms | 2.9 ms |
| exists | 3.8 ms | 710.1 ms | 10.4 ms | 330.8 ms | 545.0 ms | 3.0 ms |
| union | 2.8 ms | 502.8 ms | 6.8 ms | 177.2 ms | 134.2 ms | 2.2 ms |
| group by / distinct | 3.1 ms | 17.1 ms | 4.1 ms | 46.5 ms | 40.1 ms | 3.1 ms |
| property path | 3.9 ms | 45.7 ms | 26.4 ms | 68.8 ms | 64.6 ms | 6.5 ms |
| regex / string | 2.8 ms | 52.8 ms | 41.0 ms | 87.9 ms | 134.5 ms | 4.7 ms |
| result size | 22.5 ms | 103.6 ms | 192.3 ms | 289.3 ms | 156.5 ms | 34.0 ms |
| numeric | 1.3 ms | 1.7 ms | 3.1 ms | 4.2 ms | 6.5 ms | 2.3 ms |
| filter / language | 1.4 ms | 502.6 ms | 8.0 ms | 151.5 ms | 61.1 ms | 3.0 ms |
| date | 0.9 ms | 1.4 ms | 1.6 ms | 7.3 ms | 5.7 ms | 1.4 ms |
| count | 0.8 ms | 740.4 ms | 1.3 ms | 1.63 s | 269.9 ms | 1.3 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 3.2 ms | 13.2 ms | 13.0 ms | 92.0 ms | 141.2 ms | 5.7 ms |
| join-2-large-small | 1.4 ms | 5.3 ms | 8.5 ms | 15.3 ms | 16.6 ms | 2.6 ms |
| join-2-large-large | 7.8 ms | 368.2 ms | 8.3 ms | 438.4 ms | 104.4 ms | 4.8 ms |
| join-2-largest-result | 3.4 ms | 359.5 ms | 6.6 ms | 385.0 ms | 67.9 ms | 2.7 ms |
| join-2-large-large-with-large-result | 4.1 ms | 359.5 ms | 6.1 ms | 359.1 ms | 69.5 ms | 2.5 ms |
| join-2-large-large-with-small-result | 2.7 ms | 101.3 ms | 5.9 ms | 102.2 ms | 29.3 ms | 1.4 ms |
| join-3-star-largest-sum-of-join-sizes | 11.6 ms | 581.6 ms | 10.1 ms | 363.7 ms | 104.8 ms | 6.9 ms |
| join-3-chain-largest-sum-of-join-sizes | 4.7 ms | 520.2 ms | 13.0 ms | 228.2 ms | 98.2 ms | 4.4 ms |
| join-xlarge-star-on-small-predicates | 1.2 ms | 11.3 ms | 115.2 ms | 12.3 ms | 17.8 ms | 1.3 ms |
| join-xlarge-chain-on-small-predicates | 1.5 ms | 3.2 ms | 1.45 s | 8.8 ms | 15.0 ms | 1.2 ms |
| optional-join-small-large | 1.4 ms | 6.6 ms | 10.2 ms | 53.1 ms | 14.2 ms | 2.2 ms |
| optional-join-large-small | 1.3 ms | 1.76 s | 15.8 ms | 4.58 s | 626.4 ms | 2.2 ms |
| optional-join-large-large | 7.9 ms | 1.86 s | 15.8 ms | 2.01 s | 608.9 ms | 3.9 ms |
| optional-join-2-large-large-with-large-result | 5.1 ms | 359.0 ms | 7.7 ms | 208.2 ms | 112.5 ms | 3.4 ms |
| optional-join-2-large-large-with-small-join-result-1 | 5.0 ms | 113.2 ms | 7.3 ms | 112.3 ms | 35.3 ms | 1.7 ms |
| optional-join-2-large-large-with-small-join-result-2 | 3.2 ms | 295.6 ms | 8.1 ms | 221.6 ms | 77.2 ms | 1.7 ms |
| optional-join-3-star-1 | 6.3 ms | 1.08 s | 12.8 ms | 667.8 ms | 344.3 ms | 6.2 ms |
| optional-join-3-star-2 | 6.2 ms | 443.4 ms | 10.2 ms | 368.9 ms | 146.0 ms | 4.6 ms |
| optional-join-3-chain-1 | 5.7 ms | 522.7 ms | 13.1 ms | 317.6 ms | 147.3 ms | 3.4 ms |
| optional-join-3-chain-2 | 7.4 ms | 509.5 ms | 19.1 ms | 497.0 ms | 144.9 ms | 5.8 ms |
| minus-join-small-large | 1.4 ms | 417.3 ms | 8.8 ms | 323.3 ms | 125.2 ms | 2.4 ms |
| minus-join-large-small | 1.2 ms | 119.0 ms | 16.7 ms | 224.9 ms | 122.0 ms | 2.1 ms |
| minus-join-large-large | 7.8 ms | 218.3 ms | 15.3 ms | 285.4 ms | 99.9 ms | 3.3 ms |
| minus-join-2-large-large-with-large-result | 5.1 ms | 397.2 ms | 10.9 ms | 316.4 ms | 64.4 ms | 3.2 ms |
| minus-join-2-large-large-with-small-join-result-1 | 2.7 ms | 46.7 ms | 4.9 ms | 61.3 ms | 18.3 ms | 1.7 ms |
| minus-join-2-large-large-with-small-join-result-2 | 2.2 ms | 26.3 ms | 7.2 ms | 54.9 ms | 19.0 ms | 1.7 ms |
| minus-join-3-star-1 | 7.1 ms | 464.1 ms | 9.8 ms | 201.1 ms | 118.4 ms | 6.2 ms |
| minus-join-3-star-2 | 5.8 ms | 352.2 ms | 9.4 ms | 164.7 ms | 89.3 ms | 3.6 ms |
| minus-join-3-chain-1 | 5.5 ms | 717.4 ms | 16.6 ms | 432.4 ms | 159.2 ms | 3.5 ms |
| minus-join-3-chain-2 | 7.4 ms | 335.4 ms | 20.3 ms | 227.9 ms | 115.9 ms | 4.0 ms |
| exists-join-small-large | 1.2 ms | 8.0 ms | 7.0 ms | 15.1 ms | 29.2 ms | 2.2 ms |
| exists-join-large-small | 1.2 ms | 1.77 s | 8.3 ms | 2.27 s | 3.72 s | 2.1 ms |
| exists-join-large-large | 7.2 ms | 1.78 s | 10.3 ms | 2.35 s | 3.72 s | 3.8 ms |
| exists-join-2-large-large-with-large-result | 4.4 ms | 309.0 ms | 7.6 ms | 316.0 ms | 505.4 ms | 4.1 ms |
| exists-join-2-large-large-with-small-join-result-1 | 2.6 ms | 130.0 ms | 5.2 ms | 111.4 ms | 177.0 ms | 1.8 ms |
| exists-join-2-large-large-with-small-join-result-2 | 2.3 ms | 312.7 ms | 4.9 ms | 304.2 ms | 475.4 ms | 2.1 ms |
| exists-join-3-star-1 | 8.7 ms | 1.08 s | 22.4 ms | 966.6 ms | 611.6 ms | 3.7 ms |
| exists-join-3-star-2 | 5.8 ms | 555.5 ms | 13.9 ms | 270.2 ms | 589.4 ms | 4.0 ms |
| exists-join-3-chain-1 | 5.6 ms | 476.5 ms | 15.0 ms | 228.5 ms | 594.0 ms | 3.6 ms |
| exists-join-3-chain-2 | 7.3 ms | timeout | 27.1 ms | 305.0 ms | 626.2 ms | 4.5 ms |
| union-no-constraint | 0.9 ms | 146.1 ms | 3.0 ms | 95.2 ms | 163.8 ms | 1.1 ms |
| union-constraint-from-star | 7.6 ms | 466.6 ms | 9.5 ms | 860.9 ms | 202.3 ms | 3.1 ms |
| union-constraint-small-join | 3.7 ms | 450.2 ms | 7.5 ms | 40.2 ms | 34.7 ms | 1.5 ms |
| union-constraint-large-join | 6.6 ms | 557.4 ms | 8.3 ms | 861.9 ms | 238.2 ms | 2.9 ms |
| union-constraint-filter-restrictive | 1.0 ms | 1.88 s | 8.1 ms | 61.5 ms | 158.8 ms | 3.8 ms |
| multicolumn-join-small | 1.0 ms | 7.7 ms | 5.1 ms | 6.7 ms | 11.8 ms | 4.1 ms |
| multicolumn-join-large | 2.7 ms | 37.9 ms | 3.9 ms | 17.5 ms | 24.3 ms | 3.4 ms |
| group-by-count-object-high-multiplicity | 0.9 ms | 8.8 ms | 2.3 ms | 89.7 ms | 45.8 ms | 2.2 ms |
| group-by-count-object-low-multiplicity | 4.0 ms | 71.5 ms | 3.7 ms | 351.3 ms | 134.6 ms | 4.6 ms |
| group-by-count-object-wrong-sort-order | 3.8 ms | 151.4 ms | 8.0 ms | 123.3 ms | 95.2 ms | 6.4 ms |
| group-by-complex-aggregate | 11.6 ms | 425.7 ms | 9.1 ms | 199.8 ms | 229.7 ms | 12.3 ms |
| group-by-implicit-numeric-baseline | 1.0 ms | 1.9 ms | 2.4 ms | 7.5 ms | 8.2 ms | 1.4 ms |
| group-by-implicit-numeric-sum | 1.0 ms | 1.5 ms | 2.6 ms | 5.8 ms | 10.2 ms | 1.6 ms |
| group-by-implicit-numeric-min | 1.1 ms | 1.2 ms | 2.4 ms | 5.4 ms | 6.6 ms | 1.2 ms |
| group-by-implicit-numeric-max | 0.9 ms | 1.2 ms | 2.4 ms | 3.4 ms | 5.8 ms | 1.2 ms |
| group-by-implicit-numeric-avg | 1.1 ms | 1.9 ms | 2.4 ms | 6.8 ms | 9.9 ms | 1.3 ms |
| group-by-implicit-string-baseline | 0.9 ms | 18.2 ms | 1.7 ms | 586.6 ms | 28.1 ms | 1.0 ms |
| group-by-implicit-string-min | 18.4 ms | 70.6 ms | ~~2.3 ms~~ wrong | 118.3 ms | 118.4 ms | 9.2 ms |
| group-by-implicit-string-max | 20.2 ms | 53.8 ms | 2.4 ms | 107.4 ms | 111.9 ms | 5.6 ms |
| group-by-string-groupconcat | 50.7 ms | 92.5 ms | 138.3 ms | 184.1 ms | 244.8 ms | 25.9 ms |
| distinct-count-object-high-multiplicity | 1.5 ms | 7.8 ms | 2.4 ms | 11.7 ms | 26.7 ms | 1.9 ms |
| distinct-count-object-low-multiplicity | 2.5 ms | 21.6 ms | 2.8 ms | 93.9 ms | 45.7 ms | 1.5 ms |
| distinct-count-object-wrong-sort-order | 7.0 ms | 150.5 ms | 6.1 ms | 72.3 ms | 92.6 ms | 6.1 ms |
| transitive-path-plus | 6.9 ms | 129.3 ms | 89.8 ms | 322.4 ms | 171.8 ms | 10.0 ms |
| transitive-path-plus-fixed-subject | 0.9 ms | 1.6 ms | 2.4 ms | 5.0 ms | 8.0 ms | 2.0 ms |
| transitive-path-large-join-and-plus | 5.9 ms | 163.6 ms | 51.8 ms | 139.0 ms | 127.3 ms | 9.6 ms |
| transitive-path-small-join-and-plus | 6.0 ms | 133.1 ms | 43.3 ms | 99.3 ms | 99.6 ms | 9.1 ms |
| regex-3-contains | 2.6 ms | 60.4 ms | 116.5 ms | 75.1 ms | 158.0 ms | 6.2 ms |
| regex-3-fixed | 2.8 ms | 50.8 ms | 116.9 ms | 109.1 ms | 112.6 ms | 3.4 ms |
| regex-3 | 3.3 ms | 49.3 ms | 117.5 ms | 106.1 ms | 113.5 ms | 4.6 ms |
| regex-prefix-1 | 2.1 ms | 58.6 ms | 2.4 ms | 81.8 ms | 104.4 ms | 3.6 ms |
| regex-prefix-2 | 2.5 ms | 51.7 ms | 2.2 ms | 84.8 ms | 105.2 ms | 2.9 ms |
| regex-prefix-3 | 2.5 ms | 49.9 ms | 2.8 ms | 78.3 ms | 108.3 ms | 2.9 ms |
| strlen | 2.6 ms | 49.2 ms | 113.7 ms | 74.7 ms | 147.4 ms | 3.2 ms |
| strbefore | 3.8 ms | 55.4 ms | 122.6 ms | 84.9 ms | 176.2 ms | 13.8 ms |
| strafter | 3.4 ms | 54.1 ms | 123.5 ms | 88.9 ms | 165.0 ms | 13.4 ms |
| strstarts | 2.7 ms | 50.6 ms | 116.2 ms | 90.5 ms | 168.7 ms | 3.7 ms |
| strends | 3.1 ms | 52.0 ms | 114.1 ms | 100.0 ms | 150.1 ms | 3.5 ms |
| result-size-tiny | 1.0 ms | 1.3 ms | 4.1 ms | 5.1 ms | 5.9 ms | 1.4 ms |
| result-size-small | 1.5 ms | 5.7 ms | 9.0 ms | 19.2 ms | 14.0 ms | 2.1 ms |
| result-size-medium | 43.5 ms | 390.8 ms | 639.4 ms | 869.0 ms | 343.8 ms | 97.3 ms |
| result-size-large | 247.2 ms | 2.04 s | 3.32 s | 4.95 s | 2.04 s | 453.8 ms |
| result-size-xlarge | 369.5 ms | 2.06 s | 3.34 s | 4.76 s | 1.63 s | 364.8 ms |
| numeric-baseline | 2.0 ms | 2.8 ms | 3.5 ms | 5.5 ms | 7.5 ms | 3.3 ms |
| numeric-abs | 2.1 ms | 2.0 ms | 3.4 ms | 7.0 ms | 8.8 ms | 3.4 ms |
| numeric-ceil | 1.6 ms | 2.0 ms | 3.1 ms | 4.9 ms | 8.8 ms | 1.7 ms |
| numeric-floor | 1.1 ms | 1.3 ms | 3.3 ms | 3.4 ms | 5.4 ms | 3.5 ms |
| numeric-round | 1.0 ms | 1.7 ms | 2.7 ms | 2.9 ms | 4.1 ms | 1.5 ms |
| numeric-add | 1.2 ms | 1.5 ms | 2.6 ms | 3.4 ms | 6.1 ms | 1.5 ms |
| numeric-greater | 0.8 ms | 1.3 ms | ~~2.8 ms~~ wrong | 3.7 ms | 6.6 ms | ~~1.4 ms~~ wrong |
| filter-few-results | 0.9 ms | 1.41 s | 9.6 ms | 38.6 ms | 75.7 ms | 2.7 ms |
| filter-many-results | 0.9 ms | 1.45 s | 21.3 ms | 721.9 ms | 119.1 ms | 2.9 ms |
| filter-language-en | 3.2 ms | 62.2 ms | 2.5 ms | 124.8 ms | 25.3 ms | 3.6 ms |
| date-year | 0.9 ms | 1.8 ms | 1.8 ms | 13.6 ms | 6.5 ms | 1.5 ms |
| date-month | 0.8 ms | 1.3 ms | 1.7 ms | 5.8 ms | 4.6 ms | 1.3 ms |
| date-day | 0.9 ms | 1.1 ms | 1.5 ms | 5.0 ms | 6.1 ms | 1.3 ms |
| number-of-triples | 0.8 ms | 341.7 ms | 1.3 ms | 1.38 s | 328.9 ms | 1.1 ms |
| number-of-subjects | 0.8 ms | 440.8 ms | 1.2 ms | 1.77 s | 373.4 ms | 2.0 ms |
| number-of-predicates | 1.0 ms | 380.3 ms | 1.2 ms | 1.08 s | 304.4 ms | 1.0 ms |
| number-of-objects | 0.8 ms | 533.0 ms | ~~1.2 ms~~ wrong | 3.05 s | 348.8 ms | 2.5 ms |
| number-of-literals | 0.8 ms | 2.52 s | ~~5.1 ms~~ wrong | 1.80 s | 200.3 ms | 1.1 ms |
| number-of-blank-nodes | 0.8 ms | 2.14 s | 1.6 ms | 1.30 s | 148.0 ms | 1.0 ms |

</details>

Queries where engines disagree (row count, or the value of a one-row answer):

- group-by-complex-aggregate: no majority (tripletrail: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, oxigraph: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, qlever: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, jena: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, graphdb: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, maplib: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http)
- group-by-implicit-string-min: qlever differ (qlever: ['-1']; majority: ['"466,885 ""Snarvei"""'])
- group-by-implicit-string-max: no majority (tripletrail: ['Landsomfattende LPS - korrigert fra associated positioning system'], oxigraph: ['Øysteinstul track 2 (SP2-O)'], qlever: ['YTTERHEI'], jena: ['Landsomfattende LPS - korrigert fra associated positioning system'], graphdb: ['Landsomfattende LPS - korrigert fra associated positioning system'], maplib: ['Øysteinstul track 2 (SP2-O)'])
- numeric-greater: qlever, maplib differ (qlever: ['958'], maplib: ['958']; majority: ['None'])
- number-of-objects: qlever differ (qlever: ['467289']; majority: ['467302'])
- number-of-literals: qlever differ (qlever: ['281721']; majority: ['311870'])
