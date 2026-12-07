# Sparqloscope results

One cold run per query after an engine restart (QLever's cache cleared before each query), at the client, HTTP included. Failed and timed-out queries count as 2 x the timeout in the geometric means, as on the QLever evaluation site. A query whose answer (row count, or the value of a one-row answer) differs from the majority is wrong: it is left out of that engine's geometric means, counted in the wrong row, marked in the per-query table and listed in the last section. The majority is at least two engines, and more than half of those that answered.

## bsbm-2785 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 0.558 | 1.321 | 1.641 | 4.898 | 12.527 | 0.382 |
| answered | 102 | 101 | 98 | 102 | 102 | 101 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 0 | 1 |
| **geometric mean** | **2.3 ms** | **58.2 ms** | **6.1 ms** | **89.8 ms** | **49.1 ms** | **2.4 ms** |
| join | 2.4 ms | 44.2 ms | 7.2 ms | 66.7 ms | 33.2 ms | 2.3 ms |
| optional | 2.6 ms | 149.2 ms | 7.8 ms | 179.5 ms | 70.6 ms | 1.6 ms |
| minus | 2.2 ms | 78.9 ms | 6.0 ms | 77.3 ms | 40.1 ms | 1.6 ms |
| exists | 2.4 ms | 324.2 ms | 6.4 ms | 114.5 ms | 140.4 ms | 1.6 ms |
| union | 2.2 ms | 207.6 ms | 5.7 ms | 136.7 ms | 44.7 ms | 1.7 ms |
| group by / distinct | 2.4 ms | 32.6 ms | 3.6 ms | 74.6 ms | 43.5 ms | 3.4 ms |
| property path | 1.7 ms | 22.1 ms | 3.4 ms | 41.7 ms | 12.7 ms | 2.8 ms |
| regex / string | 1.6 ms | 9.3 ms | 16.4 ms | 22.9 ms | 22.9 ms | 1.9 ms |
| result size | 11.7 ms | 47.6 ms | 76.8 ms | 150.0 ms | 77.4 ms | 14.8 ms |
| numeric | 3.3 ms | 13.7 ms | 2.9 ms | 59.9 ms | 22.6 ms | 3.0 ms |
| filter / language | 1.2 ms | 143.4 ms | 3.0 ms | 72.2 ms | 20.0 ms | 2.9 ms |
| date | 3.2 ms | 25.0 ms | 3.2 ms | 142.1 ms | 99.3 ms | 3.0 ms |
| count | 0.8 ms | 406.1 ms | 2.1 ms | 965.4 ms | 387.2 ms | 1.5 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 3.0 ms | 7.9 ms | 9.4 ms | 87.5 ms | 126.9 ms | 4.6 ms |
| join-2-large-small | 1.4 ms | 3.8 ms | 5.8 ms | 15.2 ms | 14.8 ms | 1.8 ms |
| join-2-large-large | 4.0 ms | 399.8 ms | 8.3 ms | 483.0 ms | 127.0 ms | 2.6 ms |
| join-2-largest-result | 2.6 ms | 174.2 ms | 5.1 ms | 248.1 ms | 42.1 ms | 1.5 ms |
| join-2-large-large-with-large-result | 3.2 ms | 175.5 ms | 4.9 ms | 250.8 ms | 37.5 ms | 1.4 ms |
| join-2-large-large-with-small-result | 2.4 ms | 78.8 ms | 7.9 ms | 89.7 ms | 32.7 ms | 1.3 ms |
| join-3-star-largest-sum-of-join-sizes | 3.7 ms | 490.8 ms | 8.2 ms | 461.5 ms | 60.2 ms | 2.6 ms |
| join-3-chain-largest-sum-of-join-sizes | 3.1 ms | 282.5 ms | 7.4 ms | 146.9 ms | 56.4 ms | 4.0 ms |
| join-xlarge-star-on-small-predicates | 1.1 ms | 4.7 ms | 10.6 ms | 7.5 ms | 11.6 ms | 1.1 ms |
| join-xlarge-chain-on-small-predicates | 1.0 ms | 1.7 ms | 9.4 ms | 7.0 ms | 8.1 ms | 1.0 ms |
| optional-join-small-large | 1.3 ms | 3.9 ms | 7.5 ms | 34.8 ms | 11.5 ms | 1.2 ms |
| optional-join-large-small | 1.3 ms | 289.9 ms | 7.1 ms | 1.05 s | 127.9 ms | 1.2 ms |
| optional-join-large-large | 3.9 ms | 323.2 ms | 6.6 ms | 279.0 ms | 116.0 ms | 2.2 ms |
| optional-join-2-large-large-with-large-result | 1.9 ms | 173.3 ms | 5.0 ms | 121.6 ms | 70.9 ms | 1.5 ms |
| optional-join-2-large-large-with-small-join-result-1 | 3.2 ms | 79.1 ms | 10.9 ms | 63.2 ms | 27.0 ms | 1.6 ms |
| optional-join-2-large-large-with-small-join-result-2 | 2.3 ms | 77.4 ms | 9.3 ms | 66.4 ms | 56.6 ms | 1.4 ms |
| optional-join-3-star-1 | 8.0 ms | 611.4 ms | 10.3 ms | 383.1 ms | 157.9 ms | 2.0 ms |
| optional-join-3-star-2 | 4.4 ms | 271.1 ms | 7.7 ms | 413.4 ms | 144.2 ms | 1.8 ms |
| optional-join-3-chain-1 | 2.6 ms | 291.0 ms | 8.0 ms | 190.2 ms | 85.6 ms | 1.9 ms |
| optional-join-3-chain-2 | 1.7 ms | 292.2 ms | 7.7 ms | 220.9 ms | 85.7 ms | 1.9 ms |
| minus-join-small-large | 1.3 ms | 61.5 ms | 5.1 ms | 63.5 ms | 52.7 ms | 1.2 ms |
| minus-join-large-small | 1.3 ms | 20.2 ms | 6.0 ms | 53.0 ms | 59.6 ms | 1.1 ms |
| minus-join-large-large | 3.2 ms | 102.8 ms | 5.6 ms | 74.5 ms | 33.8 ms | 1.8 ms |
| minus-join-2-large-large-with-large-result | 1.8 ms | 66.8 ms | 3.8 ms | 61.0 ms | 30.0 ms | 1.4 ms |
| minus-join-2-large-large-with-small-join-result-1 | 1.6 ms | 15.8 ms | 5.7 ms | 28.6 ms | 23.3 ms | 1.6 ms |
| minus-join-2-large-large-with-small-join-result-2 | 1.8 ms | 13.8 ms | 5.5 ms | 30.6 ms | 13.6 ms | 1.3 ms |
| minus-join-3-star-1 | 4.7 ms | 403.7 ms | 8.7 ms | 203.8 ms | 77.8 ms | 2.0 ms |
| minus-join-3-star-2 | 4.3 ms | 227.6 ms | 6.7 ms | 141.2 ms | 46.7 ms | 1.8 ms |
| minus-join-3-chain-1 | 3.0 ms | 207.7 ms | 7.3 ms | 125.2 ms | 41.8 ms | 1.8 ms |
| minus-join-3-chain-2 | 1.4 ms | 262.3 ms | 6.4 ms | 157.1 ms | 71.0 ms | 1.9 ms |
| exists-join-small-large | 1.3 ms | 3.9 ms | 4.4 ms | 14.8 ms | 26.0 ms | 1.2 ms |
| exists-join-large-small | 1.2 ms | 289.4 ms | 5.6 ms | 168.9 ms | 266.3 ms | 1.2 ms |
| exists-join-large-large | 3.1 ms | 318.3 ms | 7.5 ms | 157.6 ms | 235.2 ms | 2.0 ms |
| exists-join-2-large-large-with-large-result | 1.8 ms | 160.7 ms | 3.9 ms | 104.1 ms | 127.4 ms | 1.4 ms |
| exists-join-2-large-large-with-small-join-result-1 | 1.6 ms | 80.9 ms | 6.8 ms | 48.4 ms | 50.1 ms | 1.8 ms |
| exists-join-2-large-large-with-small-join-result-2 | 1.8 ms | 77.7 ms | 5.6 ms | 43.2 ms | 50.9 ms | 1.5 ms |
| exists-join-3-star-1 | 5.6 ms | 579.4 ms | 9.3 ms | 278.3 ms | 221.6 ms | 1.6 ms |
| exists-join-3-star-2 | 4.1 ms | 591.6 ms | 8.4 ms | 258.7 ms | 239.6 ms | 1.7 ms |
| exists-join-3-chain-1 | 2.4 ms | 283.2 ms | 7.1 ms | 156.4 ms | 269.7 ms | 2.4 ms |
| exists-join-3-chain-2 | 4.0 ms | timeout | 7.9 ms | 403.5 ms | 393.9 ms | 1.9 ms |
| union-no-constraint | 0.8 ms | 42.0 ms | 2.5 ms | 95.0 ms | 28.5 ms | 0.9 ms |
| union-constraint-from-star | 6.3 ms | 326.9 ms | 5.8 ms | 631.6 ms | 62.8 ms | 1.5 ms |
| union-constraint-small-join | 2.2 ms | 152.7 ms | 13.8 ms | 71.2 ms | 27.5 ms | 1.3 ms |
| union-constraint-large-join | 4.4 ms | 309.9 ms | 6.3 ms | 302.8 ms | 60.9 ms | 1.5 ms |
| union-constraint-filter-restrictive | 0.9 ms | 592.7 ms | 4.5 ms | 36.9 ms | 59.6 ms | 4.3 ms |
| multicolumn-join-small | 0.9 ms | 8.0 ms | 5.3 ms | 9.1 ms | 8.3 ms | 4.0 ms |
| multicolumn-join-large | 9.6 ms | 209.5 ms | 6.9 ms | 67.5 ms | 55.4 ms | 7.3 ms |
| group-by-count-object-high-multiplicity | 1.0 ms | 14.6 ms | 2.9 ms | 150.3 ms | 48.6 ms | 3.0 ms |
| group-by-count-object-low-multiplicity | 3.2 ms | 49.4 ms | 2.6 ms | 697.1 ms | 116.9 ms | 3.8 ms |
| group-by-count-object-wrong-sort-order | 4.1 ms | 212.2 ms | 6.1 ms | 183.4 ms | 41.2 ms | 3.9 ms |
| group-by-complex-aggregate | 6.0 ms | 374.4 ms | 7.3 ms | 256.5 ms | 204.1 ms | 10.9 ms |
| group-by-implicit-numeric-baseline | 0.9 ms | 13.1 ms | 2.3 ms | 23.2 ms | 14.9 ms | 1.2 ms |
| group-by-implicit-numeric-sum | 2.1 ms | 12.7 ms | 2.5 ms | 35.0 ms | 40.0 ms | 3.1 ms |
| group-by-implicit-numeric-min | 2.2 ms | 11.9 ms | 2.4 ms | 34.7 ms | 36.2 ms | 2.9 ms |
| group-by-implicit-numeric-max | 1.9 ms | 12.1 ms | 2.3 ms | 17.1 ms | 21.9 ms | 2.6 ms |
| group-by-implicit-numeric-avg | 2.3 ms | 12.6 ms | 2.5 ms | 24.9 ms | 23.3 ms | 3.0 ms |
| group-by-implicit-string-baseline | 0.8 ms | 7.5 ms | 2.0 ms | 279.5 ms | 10.3 ms | 1.6 ms |
| group-by-implicit-string-min | 1.6 ms | 46.9 ms | 2.2 ms | 66.5 ms | 85.2 ms | 4.6 ms |
| group-by-implicit-string-max | 1.6 ms | 47.0 ms | 2.1 ms | 47.8 ms | 70.5 ms | 5.1 ms |
| group-by-string-groupconcat | 31.2 ms | 147.1 ms | 74.5 ms | 131.1 ms | 142.8 ms | 19.4 ms |
| distinct-count-object-high-multiplicity | 1.8 ms | 12.4 ms | 2.9 ms | 18.8 ms | 32.4 ms | 1.7 ms |
| distinct-count-object-low-multiplicity | 1.7 ms | 15.1 ms | 3.2 ms | 71.0 ms | 22.0 ms | 1.2 ms |
| distinct-count-object-wrong-sort-order | 5.3 ms | 203.0 ms | 4.4 ms | 101.2 ms | 50.6 ms | 5.2 ms |
| transitive-path-plus | 0.9 ms | 2.6 ms | 2.9 ms | 18.6 ms | 15.7 ms | 1.8 ms |
| transitive-path-plus-fixed-subject | 0.8 ms | 1.7 ms | 2.7 ms | 3.2 ms | 6.2 ms | 1.6 ms |
| transitive-path-large-join-and-plus | 2.6 ms | 227.5 ms | 4.2 ms | 237.6 ms | 20.7 ms | 4.9 ms |
| transitive-path-small-join-and-plus | 4.2 ms | 228.4 ms | 4.2 ms | 218.1 ms | 13.1 ms | 4.2 ms |
| regex-3-contains | 2.3 ms | 14.0 ms | 16.5 ms | 81.3 ms | 35.5 ms | 2.5 ms |
| regex-3-fixed | 2.9 ms | 9.8 ms | 16.7 ms | 30.9 ms | 23.0 ms | 2.3 ms |
| regex-3 | 3.2 ms | 9.0 ms | 16.3 ms | 23.8 ms | 19.1 ms | 2.4 ms |
| regex-prefix-1 | 1.2 ms | 8.5 ms | ~~2.6 ms~~ wrong | 16.4 ms | 19.2 ms | 1.8 ms |
| regex-prefix-2 | 1.1 ms | 8.4 ms | ~~2.4 ms~~ wrong | 16.3 ms | 17.3 ms | 1.8 ms |
| regex-prefix-3 | 1.0 ms | 8.4 ms | ~~2.5 ms~~ wrong | 15.0 ms | 16.4 ms | 1.8 ms |
| strlen | 1.4 ms | 8.4 ms | 15.6 ms | 14.3 ms | 18.7 ms | 1.7 ms |
| strbefore | 1.5 ms | 8.9 ms | 17.0 ms | 24.3 ms | 37.6 ms | 2.0 ms |
| strafter | 1.5 ms | 9.9 ms | 17.1 ms | 20.4 ms | 23.9 ms | 2.0 ms |
| strstarts | 1.4 ms | 8.7 ms | 16.0 ms | 24.3 ms | 30.1 ms | 1.7 ms |
| strends | 1.2 ms | 8.8 ms | 15.7 ms | 22.0 ms | 21.7 ms | 1.7 ms |
| result-size-tiny | 1.0 ms | 1.0 ms | 2.2 ms | 4.5 ms | 4.4 ms | 1.2 ms |
| result-size-small | 1.6 ms | 5.9 ms | 8.1 ms | 20.9 ms | 13.2 ms | 2.1 ms |
| result-size-medium | 47.6 ms | 347.5 ms | 544.6 ms | 861.7 ms | 406.2 ms | 80.4 ms |
| result-size-large | 45.4 ms | 344.5 ms | 535.4 ms | 967.8 ms | 347.9 ms | 61.0 ms |
| result-size-xlarge | 65.3 ms | 346.8 ms | 525.2 ms | 970.6 ms | 342.4 ms | 58.5 ms |
| numeric-baseline | 4.0 ms | 14.7 ms | 3.7 ms | 55.9 ms | 17.7 ms | 4.0 ms |
| numeric-abs | 3.2 ms | 13.6 ms | 3.4 ms | 60.5 ms | 32.6 ms | 3.2 ms |
| numeric-ceil | 2.8 ms | 13.3 ms | 2.9 ms | 56.4 ms | 23.5 ms | 2.8 ms |
| numeric-floor | 2.7 ms | 13.0 ms | 2.7 ms | 53.8 ms | 23.2 ms | 3.0 ms |
| numeric-round | 5.3 ms | 13.6 ms | 2.7 ms | 55.9 ms | 22.3 ms | 2.6 ms |
| numeric-add | 3.3 ms | 15.1 ms | 2.5 ms | 68.7 ms | 40.8 ms | 2.5 ms |
| numeric-greater | 2.5 ms | 12.5 ms | ~~3.1 ms~~ wrong | 70.3 ms | 10.6 ms | ~~2.6 ms~~ wrong |
| filter-few-results | 1.2 ms | 245.3 ms | 3.1 ms | 32.0 ms | 17.5 ms | 3.1 ms |
| filter-many-results | 0.9 ms | 249.0 ms | 3.8 ms | 200.5 ms | 34.7 ms | 3.2 ms |
| filter-language-en | 1.4 ms | 48.3 ms | 2.3 ms | 58.6 ms | 13.1 ms | 2.4 ms |
| date-year | 3.6 ms | 26.3 ms | 3.3 ms | 150.8 ms | 88.4 ms | 3.0 ms |
| date-month | 3.1 ms | 24.3 ms | 3.2 ms | 138.4 ms | 105.4 ms | 2.8 ms |
| date-day | 3.0 ms | 24.4 ms | 3.1 ms | 137.5 ms | 105.2 ms | 3.1 ms |
| number-of-triples | 1.0 ms | 205.2 ms | 1.5 ms | 756.7 ms | 430.7 ms | 1.4 ms |
| number-of-subjects | 0.8 ms | 241.2 ms | 1.4 ms | 799.3 ms | 483.8 ms | 1.7 ms |
| number-of-predicates | 0.8 ms | 231.1 ms | 1.5 ms | 672.4 ms | 430.0 ms | 1.2 ms |
| number-of-objects | 0.8 ms | 279.6 ms | 1.4 ms | 2.70 s | 454.6 ms | 2.7 ms |
| number-of-literals | 0.8 ms | 1.12 s | 9.7 ms | 1.22 s | 404.7 ms | 1.1 ms |
| number-of-blank-nodes | 0.7 ms | 1.25 s | 1.8 ms | 605.3 ms | 204.5 ms | 1.1 ms |

</details>

Queries where engines disagree (row count, or the value of a one-row answer):

- regex-prefix-1: qlever differ (qlever: ['669']; majority: ['0'])
- regex-prefix-2: qlever differ (qlever: ['259']; majority: ['0'])
- regex-prefix-3: qlever differ (qlever: ['54']; majority: ['0'])
- numeric-greater: qlever, maplib differ (qlever: ['53840'], maplib: ['53840']; majority: ['None'])

## rinf-0076 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 1.117 | 2.903 | 3.379 | 10.457 | 15.041 | 0.784 |
| answered | 102 | 101 | 98 | 102 | 102 | 101 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 0 | 1 |
| **geometric mean** | **6.9 ms** | **108.7 ms** | **23.6 ms** | **136.8 ms** | **102.5 ms** | **6.1 ms** |
| join | 6.5 ms | 81.8 ms | 37.8 ms | 91.1 ms | 60.1 ms | 6.9 ms |
| optional | 11.6 ms | 434.9 ms | 31.1 ms | 451.1 ms | 183.8 ms | 6.4 ms |
| minus | 10.8 ms | 237.3 ms | 27.6 ms | 232.8 ms | 86.6 ms | 4.5 ms |
| exists | 11.7 ms | 831.3 ms | 20.1 ms | 522.8 ms | 613.4 ms | 7.0 ms |
| union | 6.6 ms | 610.4 ms | 20.2 ms | 568.7 ms | 184.4 ms | 3.7 ms |
| group by / distinct | 7.5 ms | 25.2 ms | 10.6 ms | 71.7 ms | 55.5 ms | 6.9 ms |
| property path | 10.8 ms | 64.3 ms | 42.3 ms | 72.7 ms | 78.5 ms | 9.0 ms |
| regex / string | 10.9 ms | 73.4 ms | 65.8 ms | 84.0 ms | 166.8 ms | 7.4 ms |
| result size | 40.9 ms | 161.0 ms | 251.6 ms | 227.4 ms | 214.6 ms | 54.6 ms |
| numeric | 1.6 ms | 2.6 ms | 6.3 ms | 7.0 ms | 9.5 ms | 2.7 ms |
| filter / language | 2.2 ms | 571.9 ms | 15.8 ms | 187.0 ms | 102.7 ms | 4.3 ms |
| date | 1.1 ms | 2.6 ms | 4.3 ms | 8.7 ms | 9.9 ms | 2.3 ms |
| count | 1.0 ms | 944.2 ms | 4.2 ms | 845.2 ms | 325.5 ms | 2.6 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 5.3 ms | 40.3 ms | 33.1 ms | 166.9 ms | 160.8 ms | 11.9 ms |
| join-2-large-small | 3.0 ms | 14.0 ms | 22.2 ms | 27.0 ms | 20.6 ms | 6.5 ms |
| join-2-large-large | 25.5 ms | 447.3 ms | 23.9 ms | 540.8 ms | 115.3 ms | 10.8 ms |
| join-2-largest-result | 12.1 ms | 429.9 ms | 20.8 ms | 452.6 ms | 85.0 ms | 8.9 ms |
| join-2-large-large-with-large-result | 5.9 ms | 432.3 ms | 20.7 ms | 385.7 ms | 75.1 ms | 7.1 ms |
| join-2-large-large-with-small-result | 6.6 ms | 128.0 ms | 17.7 ms | 112.5 ms | 73.0 ms | 3.6 ms |
| join-3-star-largest-sum-of-join-sizes | 18.2 ms | 660.3 ms | 30.8 ms | 385.1 ms | 134.3 ms | 15.4 ms |
| join-3-chain-largest-sum-of-join-sizes | 13.8 ms | 610.4 ms | 37.9 ms | 287.3 ms | 126.1 ms | 12.2 ms |
| join-xlarge-star-on-small-predicates | 3.2 ms | 16.0 ms | 189.7 ms | 14.2 ms | 39.7 ms | 3.2 ms |
| join-xlarge-chain-on-small-predicates | 3.1 ms | 5.3 ms | 1.56 s | 10.3 ms | 33.3 ms | 3.0 ms |
| optional-join-small-large | 3.4 ms | 7.5 ms | 22.8 ms | 97.1 ms | 37.2 ms | 5.4 ms |
| optional-join-large-small | 3.6 ms | 2.32 s | 43.9 ms | 5.73 s | 650.7 ms | 5.5 ms |
| optional-join-large-large | 24.1 ms | 2.28 s | 38.9 ms | 2.05 s | 651.3 ms | 9.6 ms |
| optional-join-2-large-large-with-large-result | 17.2 ms | 468.3 ms | 18.6 ms | 237.6 ms | 145.7 ms | 8.5 ms |
| optional-join-2-large-large-with-small-join-result-1 | 7.4 ms | 132.9 ms | 21.3 ms | 109.1 ms | 34.9 ms | 4.2 ms |
| optional-join-2-large-large-with-small-join-result-2 | 7.8 ms | 365.0 ms | 24.6 ms | 214.1 ms | 105.9 ms | 3.9 ms |
| optional-join-3-star-1 | 15.1 ms | 1.27 s | 40.7 ms | 742.1 ms | 491.2 ms | 14.1 ms |
| optional-join-3-star-2 | 18.8 ms | 505.6 ms | 32.4 ms | 446.8 ms | 325.4 ms | 6.2 ms |
| optional-join-3-chain-1 | 20.6 ms | 659.6 ms | 37.4 ms | 339.1 ms | 176.3 ms | 5.0 ms |
| optional-join-3-chain-2 | 26.2 ms | 635.0 ms | 45.3 ms | 491.2 ms | 183.6 ms | 6.8 ms |
| minus-join-small-large | 3.3 ms | 458.6 ms | 22.1 ms | 323.1 ms | 202.8 ms | 3.6 ms |
| minus-join-large-small | 3.1 ms | 134.5 ms | 43.7 ms | 255.0 ms | 123.9 ms | 3.6 ms |
| minus-join-large-large | 23.9 ms | 205.6 ms | 38.5 ms | 368.8 ms | 134.3 ms | 4.5 ms |
| minus-join-2-large-large-with-large-result | 14.3 ms | 397.9 ms | 20.9 ms | 292.9 ms | 107.3 ms | 4.7 ms |
| minus-join-2-large-large-with-small-join-result-1 | 5.9 ms | 53.0 ms | 12.1 ms | 71.2 ms | 20.3 ms | 3.0 ms |
| minus-join-2-large-large-with-small-join-result-2 | 6.2 ms | 31.6 ms | 15.4 ms | 49.5 ms | 48.3 ms | 2.9 ms |
| minus-join-3-star-1 | 20.5 ms | 531.9 ms | 34.4 ms | 235.7 ms | 77.6 ms | 8.7 ms |
| minus-join-3-star-2 | 20.3 ms | 415.0 ms | 30.0 ms | 382.2 ms | 82.0 ms | 5.3 ms |
| minus-join-3-chain-1 | 17.8 ms | 799.3 ms | 39.9 ms | 683.7 ms | 107.5 ms | 5.1 ms |
| minus-join-3-chain-2 | 22.9 ms | 379.9 ms | 43.0 ms | 241.9 ms | 98.2 ms | 5.8 ms |
| exists-join-small-large | 3.5 ms | 10.4 ms | 16.9 ms | 32.2 ms | 42.1 ms | 5.5 ms |
| exists-join-large-small | 3.2 ms | 2.20 s | 21.5 ms | 1.49 s | 3.78 s | 5.3 ms |
| exists-join-large-large | 24.0 ms | 2.24 s | 21.1 ms | 2.68 s | 4.09 s | 9.1 ms |
| exists-join-2-large-large-with-large-result | 16.6 ms | 376.1 ms | 14.0 ms | 375.1 ms | 552.0 ms | 9.4 ms |
| exists-join-2-large-large-with-small-join-result-1 | 6.6 ms | 134.4 ms | 7.5 ms | 156.2 ms | 190.0 ms | 4.2 ms |
| exists-join-2-large-large-with-small-join-result-2 | 13.3 ms | 361.3 ms | 9.3 ms | 346.2 ms | 547.3 ms | 4.2 ms |
| exists-join-3-star-1 | 15.0 ms | 1.24 s | 36.7 ms | 1.63 s | 656.2 ms | 8.6 ms |
| exists-join-3-star-2 | 18.5 ms | 675.8 ms | 21.3 ms | 714.8 ms | 675.9 ms | 8.9 ms |
| exists-join-3-chain-1 | 17.2 ms | 555.7 ms | 33.8 ms | 647.3 ms | 639.7 ms | 8.4 ms |
| exists-join-3-chain-2 | 25.2 ms | timeout | 53.4 ms | 775.3 ms | 712.2 ms | 10.5 ms |
| union-no-constraint | 2.4 ms | 195.2 ms | 9.2 ms | 302.7 ms | 209.6 ms | 2.4 ms |
| union-constraint-from-star | 22.7 ms | 564.5 ms | 26.4 ms | 2.52 s | 260.7 ms | 4.6 ms |
| union-constraint-small-join | 9.3 ms | 562.3 ms | 21.9 ms | 139.3 ms | 63.3 ms | 2.8 ms |
| union-constraint-large-join | 10.2 ms | 676.8 ms | 27.4 ms | 2.56 s | 290.2 ms | 4.6 ms |
| union-constraint-filter-restrictive | 2.4 ms | 2.02 s | 23.1 ms | 218.7 ms | 212.4 ms | 4.8 ms |
| multicolumn-join-small | 2.6 ms | 9.1 ms | 14.8 ms | 10.4 ms | 20.9 ms | 6.0 ms |
| multicolumn-join-large | 5.0 ms | 48.3 ms | 12.3 ms | 40.4 ms | 26.8 ms | 5.9 ms |
| group-by-count-object-high-multiplicity | 2.4 ms | 11.2 ms | 6.6 ms | 118.9 ms | 72.2 ms | 5.2 ms |
| group-by-count-object-low-multiplicity | 8.1 ms | 78.3 ms | 10.7 ms | 391.2 ms | 160.9 ms | 10.7 ms |
| group-by-count-object-wrong-sort-order | 12.5 ms | 177.8 ms | 22.8 ms | 277.7 ms | 101.5 ms | 16.4 ms |
| group-by-complex-aggregate | 30.0 ms | 489.2 ms | 28.9 ms | 372.8 ms | 253.0 ms | 28.8 ms |
| group-by-implicit-numeric-baseline | 3.3 ms | 2.8 ms | 6.5 ms | 7.5 ms | 6.6 ms | 3.0 ms |
| group-by-implicit-numeric-sum | 2.4 ms | 2.5 ms | 7.2 ms | 10.6 ms | 18.9 ms | 3.4 ms |
| group-by-implicit-numeric-min | 2.4 ms | 3.2 ms | 6.9 ms | 10.6 ms | 15.6 ms | 2.9 ms |
| group-by-implicit-numeric-max | 2.2 ms | 3.1 ms | 7.0 ms | 40.1 ms | 10.4 ms | 2.8 ms |
| group-by-implicit-numeric-avg | 2.2 ms | 3.1 ms | 7.2 ms | 15.1 ms | 18.8 ms | 2.9 ms |
| group-by-implicit-string-baseline | 2.2 ms | 47.4 ms | 5.0 ms | 790.2 ms | 57.9 ms | 2.1 ms |
| group-by-implicit-string-min | 51.1 ms | 91.4 ms | ~~6.8 ms~~ wrong | 116.9 ms | 174.2 ms | 21.8 ms |
| group-by-implicit-string-max | 53.6 ms | 62.9 ms | 6.6 ms | 104.5 ms | 152.3 ms | 15.3 ms |
| group-by-string-groupconcat | 76.1 ms | 105.7 ms | 189.0 ms | 186.4 ms | 310.1 ms | 42.4 ms |
| distinct-count-object-high-multiplicity | 4.1 ms | 11.1 ms | 5.8 ms | 12.1 ms | 22.8 ms | 3.7 ms |
| distinct-count-object-low-multiplicity | 6.1 ms | 28.8 ms | 8.2 ms | 80.6 ms | 57.6 ms | 3.1 ms |
| distinct-count-object-wrong-sort-order | 12.1 ms | 179.9 ms | 10.9 ms | 113.6 ms | 112.8 ms | 12.8 ms |
| transitive-path-plus | 21.6 ms | 174.2 ms | 107.9 ms | 349.0 ms | 211.7 ms | 21.9 ms |
| transitive-path-plus-fixed-subject | 2.5 ms | 2.8 ms | 5.8 ms | 4.5 ms | 9.6 ms | 2.6 ms |
| transitive-path-large-join-and-plus | 16.9 ms | 191.9 ms | 93.1 ms | 156.8 ms | 178.4 ms | 10.7 ms |
| transitive-path-small-join-and-plus | 15.0 ms | 182.7 ms | 55.1 ms | 114.0 ms | 105.0 ms | 11.1 ms |
| regex-3-contains | 7.4 ms | 73.5 ms | 151.3 ms | 68.1 ms | 212.0 ms | 7.9 ms |
| regex-3-fixed | 7.1 ms | 92.8 ms | 184.5 ms | 111.9 ms | 146.3 ms | 4.0 ms |
| regex-3 | 8.0 ms | 95.1 ms | 181.8 ms | 94.4 ms | 140.0 ms | 6.5 ms |
| regex-prefix-1 | 6.7 ms | 65.8 ms | 6.3 ms | 81.9 ms | 120.8 ms | 5.0 ms |
| regex-prefix-2 | 6.5 ms | 63.1 ms | 4.6 ms | 73.0 ms | 149.1 ms | 4.8 ms |
| regex-prefix-3 | 6.3 ms | 63.9 ms | 4.6 ms | 73.4 ms | 122.2 ms | 4.8 ms |
| strlen | 19.6 ms | 62.9 ms | 177.8 ms | 70.3 ms | 164.9 ms | 5.0 ms |
| strbefore | 17.4 ms | 99.0 ms | 189.2 ms | 89.1 ms | 218.9 ms | 25.5 ms |
| strafter | 18.5 ms | 70.0 ms | 161.3 ms | 76.4 ms | 206.8 ms | 26.9 ms |
| strstarts | 17.0 ms | 67.6 ms | 181.1 ms | 94.6 ms | 181.2 ms | 6.9 ms |
| strends | 20.9 ms | 65.4 ms | 150.2 ms | 103.2 ms | 214.9 ms | 6.5 ms |
| result-size-tiny | 2.4 ms | 2.7 ms | 4.9 ms | 4.7 ms | 6.6 ms | 2.8 ms |
| result-size-small | 3.7 ms | 13.5 ms | 14.1 ms | 22.3 ms | 28.2 ms | 4.4 ms |
| result-size-medium | 80.9 ms | 505.9 ms | 842.7 ms | 619.3 ms | 472.2 ms | 156.4 ms |
| result-size-large | 390.1 ms | 2.45 s | 4.12 s | 3.08 s | 2.22 s | 555.4 ms |
| result-size-xlarge | 404.3 ms | 2.39 s | 4.15 s | 3.08 s | 2.32 s | 447.6 ms |
| numeric-baseline | 2.0 ms | 3.4 ms | 6.0 ms | 8.6 ms | 10.4 ms | 3.6 ms |
| numeric-abs | 1.9 ms | 3.1 ms | 9.7 ms | 10.4 ms | 9.5 ms | 3.6 ms |
| numeric-ceil | 1.6 ms | 2.6 ms | 5.6 ms | 6.4 ms | 12.1 ms | 2.4 ms |
| numeric-floor | 2.4 ms | 2.3 ms | 5.6 ms | 5.8 ms | 6.4 ms | 2.2 ms |
| numeric-round | 1.4 ms | 2.3 ms | 5.7 ms | 5.3 ms | 10.8 ms | 2.3 ms |
| numeric-add | 1.3 ms | 2.4 ms | 6.0 ms | 6.2 ms | 8.3 ms | 2.4 ms |
| numeric-greater | 1.1 ms | 2.3 ms | ~~7.2 ms~~ wrong | 7.4 ms | 10.3 ms | ~~2.4 ms~~ wrong |
| filter-few-results | 1.2 ms | 1.64 s | 17.8 ms | 73.9 ms | 151.5 ms | 3.6 ms |
| filter-many-results | 1.1 ms | 1.65 s | 39.3 ms | 681.7 ms | 223.5 ms | 4.0 ms |
| filter-language-en | 8.1 ms | 69.0 ms | 5.6 ms | 129.9 ms | 32.0 ms | 5.4 ms |
| date-year | 1.2 ms | 2.7 ms | 4.6 ms | 16.2 ms | 8.1 ms | 2.4 ms |
| date-month | 1.1 ms | 2.3 ms | 4.2 ms | 4.8 ms | 11.7 ms | 2.3 ms |
| date-day | 1.2 ms | 2.8 ms | 4.1 ms | 8.5 ms | 10.2 ms | 2.2 ms |
| number-of-triples | 1.0 ms | 467.1 ms | 3.5 ms | 726.7 ms | 340.9 ms | 1.8 ms |
| number-of-subjects | 1.1 ms | 589.0 ms | 3.7 ms | 800.3 ms | 435.3 ms | 3.6 ms |
| number-of-predicates | 1.0 ms | 523.5 ms | 5.1 ms | 417.7 ms | 353.2 ms | 1.8 ms |
| number-of-objects | 1.0 ms | 664.3 ms | ~~3.7 ms~~ wrong | 2.24 s | 430.6 ms | 7.6 ms |
| number-of-literals | 1.1 ms | 2.90 s | ~~14.5 ms~~ wrong | 964.3 ms | 251.3 ms | 2.0 ms |
| number-of-blank-nodes | 1.0 ms | 2.55 s | 4.8 ms | 694.5 ms | 209.8 ms | 1.7 ms |

</details>

Queries where engines disagree (row count, or the value of a one-row answer):

- group-by-complex-aggregate: no majority (tripletrail: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, oxigraph: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, qlever: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, jena: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, graphdb: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, maplib: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http)
- group-by-implicit-string-min: qlever differ (qlever: ['-1']; majority: ['"466,885 ""Snarvei"""'])
- group-by-implicit-string-max: no majority (tripletrail: ['Landsomfattende LPS - korrigert fra associated positioning system'], oxigraph: ['Øysteinstul track 2 (SP2-O)'], qlever: ['YTTERHEI'], jena: ['Landsomfattende LPS - korrigert fra associated positioning system'], graphdb: ['Landsomfattende LPS - korrigert fra associated positioning system'], maplib: ['Øysteinstul track 2 (SP2-O)'])
- numeric-greater: qlever, maplib differ (qlever: ['958'], maplib: ['958']; majority: ['None'])
- number-of-objects: qlever differ (qlever: ['467289']; majority: ['467302'])
- number-of-literals: qlever differ (qlever: ['281721']; majority: ['311870'])
