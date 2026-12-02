# Sparqloscope results

One cold run per query after an engine restart (QLever's cache cleared before each query), at the client, HTTP included. Failed and timed-out queries count as 2 x the timeout in the geometric means, as on the QLever evaluation site. A query whose answer (row count, or the value of a one-row answer) differs from the majority is wrong: it is left out of that engine's geometric means, counted in the wrong row, marked in the per-query table and listed in the last section. The majority is at least two engines, and more than half of those that answered.

## bsbm-2785 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 0.612 | 1.813 | 2.246 | 5.923 | 12.486 | 0.437 |
| answered | 102 | 101 | 98 | 102 | 102 | 101 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 0 | 1 |
| **geometric mean** | **5.0 ms** | **76.4 ms** | **13.8 ms** | **116.0 ms** | **62.1 ms** | **4.2 ms** |
| join | 6.2 ms | 62.2 ms | 19.6 ms | 79.1 ms | 40.0 ms | 3.9 ms |
| optional | 6.6 ms | 170.4 ms | 21.9 ms | 233.8 ms | 86.7 ms | 3.2 ms |
| minus | 4.6 ms | 85.7 ms | 15.9 ms | 99.1 ms | 43.1 ms | 3.0 ms |
| exists | 4.0 ms | 377.6 ms | 17.7 ms | 150.3 ms | 168.0 ms | 2.1 ms |
| union | 3.8 ms | 267.7 ms | 16.0 ms | 173.1 ms | 62.6 ms | 2.0 ms |
| group by / distinct | 6.8 ms | 44.7 ms | 9.1 ms | 96.9 ms | 51.4 ms | 7.1 ms |
| property path | 4.4 ms | 29.1 ms | 8.1 ms | 64.5 ms | 15.5 ms | 6.0 ms |
| regex / string | 3.9 ms | 13.5 ms | 24.1 ms | 33.4 ms | 38.2 ms | 4.5 ms |
| result size | 26.9 ms | 66.6 ms | 113.1 ms | 163.2 ms | 102.0 ms | 28.7 ms |
| numeric | 6.4 ms | 24.4 ms | 5.6 ms | 84.8 ms | 42.3 ms | 4.4 ms |
| filter / language | 1.6 ms | 163.5 ms | 5.8 ms | 90.7 ms | 26.9 ms | 3.6 ms |
| date | 7.1 ms | 33.2 ms | 6.8 ms | 173.6 ms | 72.8 ms | 4.3 ms |
| count | 1.0 ms | 511.1 ms | 3.0 ms | 1.10 s | 444.6 ms | 2.5 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 5.2 ms | 18.5 ms | 23.2 ms | 114.2 ms | 154.5 ms | 6.0 ms |
| join-2-large-small | 3.0 ms | 7.7 ms | 15.6 ms | 29.3 ms | 18.0 ms | 2.3 ms |
| join-2-large-large | 12.6 ms | 473.5 ms | 22.2 ms | 569.6 ms | 172.5 ms | 5.2 ms |
| join-2-largest-result | 7.9 ms | 192.6 ms | 13.3 ms | 307.0 ms | 43.4 ms | 2.6 ms |
| join-2-large-large-with-large-result | 9.5 ms | 186.7 ms | 13.2 ms | 264.7 ms | 43.4 ms | 2.5 ms |
| join-2-large-large-with-small-result | 5.7 ms | 116.8 ms | 22.7 ms | 100.0 ms | 59.8 ms | 2.0 ms |
| join-3-star-largest-sum-of-join-sizes | 11.3 ms | 548.0 ms | 23.2 ms | 525.0 ms | 75.1 ms | 5.6 ms |
| join-3-chain-largest-sum-of-join-sizes | 8.6 ms | 327.1 ms | 21.3 ms | 182.6 ms | 60.0 ms | 10.1 ms |
| join-xlarge-star-on-small-predicates | 2.7 ms | 5.9 ms | 25.5 ms | 8.5 ms | 10.5 ms | 1.9 ms |
| join-xlarge-chain-on-small-predicates | 2.6 ms | 2.9 ms | 21.9 ms | 7.4 ms | 12.1 ms | 1.5 ms |
| optional-join-small-large | 3.1 ms | 4.1 ms | 20.0 ms | 87.0 ms | 15.0 ms | 2.2 ms |
| optional-join-large-small | 3.0 ms | 335.9 ms | 19.6 ms | 1.35 s | 174.2 ms | 2.1 ms |
| optional-join-large-large | 11.3 ms | 378.1 ms | 20.8 ms | 322.5 ms | 114.8 ms | 4.3 ms |
| optional-join-2-large-large-with-large-result | 6.0 ms | 200.9 ms | 14.0 ms | 169.0 ms | 76.3 ms | 3.0 ms |
| optional-join-2-large-large-with-small-join-result-1 | 4.8 ms | 91.2 ms | 26.2 ms | 91.8 ms | 55.7 ms | 3.1 ms |
| optional-join-2-large-large-with-small-join-result-2 | 5.4 ms | 86.3 ms | 26.7 ms | 66.4 ms | 60.8 ms | 2.6 ms |
| optional-join-3-star-1 | 22.9 ms | 699.9 ms | 31.7 ms | 421.4 ms | 184.4 ms | 4.7 ms |
| optional-join-3-star-2 | 13.7 ms | 308.7 ms | 20.8 ms | 471.0 ms | 174.8 ms | 3.9 ms |
| optional-join-3-chain-1 | 6.4 ms | 345.5 ms | 21.8 ms | 235.0 ms | 105.9 ms | 4.1 ms |
| optional-join-3-chain-2 | 4.7 ms | 337.8 ms | 21.7 ms | 267.0 ms | 90.7 ms | 3.8 ms |
| minus-join-small-large | 2.7 ms | 60.8 ms | 11.8 ms | 68.5 ms | 59.0 ms | 1.9 ms |
| minus-join-large-small | 2.8 ms | 25.8 ms | 15.3 ms | 48.8 ms | 86.0 ms | 1.8 ms |
| minus-join-large-large | 9.4 ms | 89.8 ms | 15.3 ms | 123.1 ms | 35.1 ms | 3.7 ms |
| minus-join-2-large-large-with-large-result | 4.5 ms | 66.3 ms | 9.6 ms | 80.7 ms | 25.9 ms | 2.6 ms |
| minus-join-2-large-large-with-small-join-result-1 | 4.1 ms | 18.5 ms | 15.1 ms | 47.8 ms | 13.9 ms | 2.9 ms |
| minus-join-2-large-large-with-small-join-result-2 | 4.4 ms | 16.5 ms | 15.1 ms | 43.4 ms | 13.1 ms | 2.4 ms |
| minus-join-3-star-1 | 12.2 ms | 445.5 ms | 25.9 ms | 291.2 ms | 102.1 ms | 4.3 ms |
| minus-join-3-star-2 | 12.8 ms | 238.0 ms | 19.5 ms | 169.1 ms | 76.8 ms | 3.6 ms |
| minus-join-3-chain-1 | 3.0 ms | 233.1 ms | 18.6 ms | 144.3 ms | 44.1 ms | 4.0 ms |
| minus-join-3-chain-2 | 1.8 ms | 303.7 ms | 18.0 ms | 186.0 ms | 75.5 ms | 4.1 ms |
| exists-join-small-large | 1.2 ms | 4.9 ms | 11.2 ms | 33.6 ms | 35.9 ms | 1.6 ms |
| exists-join-large-small | 1.2 ms | 337.6 ms | 15.0 ms | 205.5 ms | 295.8 ms | 1.5 ms |
| exists-join-large-large | 3.7 ms | 374.7 ms | 20.6 ms | 203.8 ms | 264.0 ms | 2.7 ms |
| exists-join-2-large-large-with-large-result | 6.5 ms | 179.8 ms | 11.4 ms | 128.8 ms | 144.3 ms | 1.8 ms |
| exists-join-2-large-large-with-small-join-result-1 | 3.4 ms | 117.4 ms | 14.6 ms | 61.9 ms | 56.8 ms | 2.0 ms |
| exists-join-2-large-large-with-small-join-result-2 | 3.2 ms | 86.8 ms | 14.7 ms | 62.5 ms | 58.9 ms | 1.7 ms |
| exists-join-3-star-1 | 15.5 ms | 667.1 ms | 27.7 ms | 321.6 ms | 280.6 ms | 2.0 ms |
| exists-join-3-star-2 | 6.0 ms | 656.1 ms | 23.8 ms | 296.2 ms | 296.4 ms | 2.2 ms |
| exists-join-3-chain-1 | 8.3 ms | 330.1 ms | 22.2 ms | 194.8 ms | 299.9 ms | 3.0 ms |
| exists-join-3-chain-2 | 3.2 ms | timeout | 23.6 ms | 450.1 ms | 530.7 ms | 2.5 ms |
| union-no-constraint | 1.2 ms | 81.4 ms | 6.7 ms | 132.6 ms | 108.1 ms | 1.2 ms |
| union-constraint-from-star | 9.9 ms | 384.7 ms | 15.9 ms | 780.7 ms | 67.7 ms | 2.0 ms |
| union-constraint-small-join | 4.0 ms | 178.6 ms | 41.0 ms | 102.9 ms | 26.8 ms | 1.6 ms |
| union-constraint-large-join | 10.7 ms | 371.6 ms | 18.0 ms | 328.8 ms | 66.3 ms | 2.0 ms |
| union-constraint-filter-restrictive | 1.5 ms | 661.6 ms | 13.3 ms | 44.4 ms | 73.6 ms | 4.3 ms |
| multicolumn-join-small | 2.6 ms | 14.2 ms | 14.8 ms | 8.8 ms | 7.7 ms | 6.0 ms |
| multicolumn-join-large | 22.0 ms | 273.3 ms | 24.8 ms | 72.2 ms | 70.0 ms | 13.6 ms |
| group-by-count-object-high-multiplicity | 3.0 ms | 18.8 ms | 7.9 ms | 169.7 ms | 57.2 ms | 4.7 ms |
| group-by-count-object-low-multiplicity | 13.9 ms | 53.5 ms | 7.3 ms | 898.5 ms | 152.1 ms | 9.2 ms |
| group-by-count-object-wrong-sort-order | 13.0 ms | 247.7 ms | 19.3 ms | 195.7 ms | 41.2 ms | 9.4 ms |
| group-by-complex-aggregate | 9.4 ms | 446.6 ms | 23.3 ms | 280.9 ms | 282.3 ms | 16.6 ms |
| group-by-implicit-numeric-baseline | 2.2 ms | 16.8 ms | 6.1 ms | 51.9 ms | 15.0 ms | 3.2 ms |
| group-by-implicit-numeric-sum | 8.6 ms | 40.8 ms | 7.1 ms | 39.6 ms | 52.8 ms | 6.8 ms |
| group-by-implicit-numeric-min | 5.6 ms | 32.3 ms | 6.7 ms | 36.6 ms | 45.1 ms | 6.1 ms |
| group-by-implicit-numeric-max | 5.0 ms | 16.3 ms | 6.4 ms | 22.8 ms | 25.1 ms | 5.9 ms |
| group-by-implicit-numeric-avg | 6.5 ms | 16.9 ms | 6.8 ms | 52.1 ms | 26.4 ms | 7.6 ms |
| group-by-implicit-string-baseline | 2.2 ms | 9.8 ms | 4.8 ms | 372.2 ms | 11.5 ms | 2.9 ms |
| group-by-implicit-string-min | 5.1 ms | 52.4 ms | 6.3 ms | 66.1 ms | 91.4 ms | 8.9 ms |
| group-by-implicit-string-max | 4.5 ms | 50.6 ms | 5.7 ms | 61.8 ms | 88.1 ms | 9.8 ms |
| group-by-string-groupconcat | 57.7 ms | 159.1 ms | 115.8 ms | 126.1 ms | 183.1 ms | 35.5 ms |
| distinct-count-object-high-multiplicity | 6.6 ms | 17.5 ms | 5.4 ms | 47.1 ms | 33.8 ms | 4.1 ms |
| distinct-count-object-low-multiplicity | 5.3 ms | 20.6 ms | 6.0 ms | 67.1 ms | 35.1 ms | 2.9 ms |
| distinct-count-object-wrong-sort-order | 12.4 ms | 250.8 ms | 9.2 ms | 133.7 ms | 49.9 ms | 9.6 ms |
| transitive-path-plus | 2.5 ms | 3.7 ms | 5.8 ms | 44.1 ms | 16.0 ms | 3.9 ms |
| transitive-path-plus-fixed-subject | 2.5 ms | 2.5 ms | 5.8 ms | 6.2 ms | 7.3 ms | 3.6 ms |
| transitive-path-large-join-and-plus | 7.8 ms | 280.0 ms | 11.4 ms | 283.6 ms | 22.4 ms | 9.6 ms |
| transitive-path-small-join-and-plus | 7.6 ms | 275.3 ms | 11.4 ms | 223.8 ms | 21.9 ms | 9.3 ms |
| regex-3-contains | 5.0 ms | 29.1 ms | 33.9 ms | 125.7 ms | 43.1 ms | 5.4 ms |
| regex-3-fixed | 5.0 ms | 25.1 ms | 23.7 ms | 27.6 ms | 46.1 ms | 4.7 ms |
| regex-3 | 5.5 ms | 12.1 ms | 22.7 ms | 40.2 ms | 31.4 ms | 5.4 ms |
| regex-prefix-1 | 2.9 ms | 11.7 ms | ~~4.7 ms~~ wrong | 24.8 ms | 26.2 ms | 4.3 ms |
| regex-prefix-2 | 2.8 ms | 11.5 ms | ~~4.6 ms~~ wrong | 24.8 ms | 42.5 ms | 4.3 ms |
| regex-prefix-3 | 2.8 ms | 11.3 ms | ~~4.5 ms~~ wrong | 22.0 ms | 43.2 ms | 4.2 ms |
| strlen | 3.6 ms | 11.2 ms | 22.0 ms | 20.6 ms | 50.4 ms | 3.9 ms |
| strbefore | 3.9 ms | 11.9 ms | 24.1 ms | 38.9 ms | 55.6 ms | 4.7 ms |
| strafter | 5.5 ms | 11.9 ms | 23.3 ms | 33.4 ms | 35.2 ms | 4.8 ms |
| strstarts | 4.0 ms | 11.6 ms | 22.6 ms | 41.0 ms | 33.8 ms | 4.2 ms |
| strends | 3.9 ms | 11.5 ms | 22.2 ms | 27.7 ms | 25.4 ms | 4.1 ms |
| result-size-tiny | 2.5 ms | 2.2 ms | 4.0 ms | 7.1 ms | 4.2 ms | 2.9 ms |
| result-size-small | 4.8 ms | 7.8 ms | 13.0 ms | 36.8 ms | 21.9 ms | 5.0 ms |
| result-size-medium | 136.9 ms | 417.5 ms | 739.2 ms | 641.8 ms | 545.3 ms | 138.3 ms |
| result-size-large | 96.3 ms | 443.1 ms | 696.6 ms | 837.1 ms | 510.9 ms | 99.0 ms |
| result-size-xlarge | 88.4 ms | 417.2 ms | 689.2 ms | 823.0 ms | 429.0 ms | 97.0 ms |
| numeric-baseline | 7.4 ms | 18.3 ms | 4.2 ms | 86.4 ms | 42.1 ms | 5.9 ms |
| numeric-abs | 6.3 ms | 41.6 ms | 8.6 ms | 89.8 ms | 66.8 ms | 5.3 ms |
| numeric-ceil | 7.1 ms | 40.3 ms | 6.3 ms | 84.3 ms | 30.0 ms | 3.6 ms |
| numeric-floor | 6.9 ms | 28.4 ms | 5.1 ms | 82.1 ms | 58.9 ms | 4.1 ms |
| numeric-round | 7.0 ms | 17.7 ms | 5.2 ms | 82.6 ms | 51.2 ms | 3.6 ms |
| numeric-add | 8.1 ms | 19.4 ms | 5.1 ms | 93.4 ms | 71.0 ms | 4.2 ms |
| numeric-greater | 3.6 ms | 17.5 ms | ~~6.1 ms~~ wrong | 76.1 ms | 13.5 ms | ~~4.6 ms~~ wrong |
| filter-few-results | 1.2 ms | 277.5 ms | 5.9 ms | 50.5 ms | 20.8 ms | 2.9 ms |
| filter-many-results | 1.1 ms | 284.4 ms | 8.6 ms | 186.3 ms | 60.8 ms | 4.0 ms |
| filter-language-en | 2.9 ms | 55.4 ms | 3.9 ms | 79.4 ms | 15.4 ms | 4.1 ms |
| date-year | 7.2 ms | 35.0 ms | 6.5 ms | 167.0 ms | 92.2 ms | 4.3 ms |
| date-month | 6.8 ms | 32.6 ms | 7.3 ms | 172.6 ms | 64.3 ms | 4.5 ms |
| date-day | 7.2 ms | 32.2 ms | 6.5 ms | 181.3 ms | 65.1 ms | 4.1 ms |
| number-of-triples | 1.0 ms | 273.5 ms | 1.9 ms | 861.4 ms | 415.4 ms | 1.8 ms |
| number-of-subjects | 1.0 ms | 309.9 ms | 2.2 ms | 893.7 ms | 546.2 ms | 3.2 ms |
| number-of-predicates | 1.0 ms | 323.2 ms | 2.0 ms | 778.5 ms | 499.3 ms | 1.8 ms |
| number-of-objects | 1.0 ms | 341.0 ms | 1.8 ms | 3.13 s | 534.9 ms | 7.5 ms |
| number-of-literals | 1.1 ms | 1.28 s | 23.3 ms | 1.34 s | 485.3 ms | 1.9 ms |
| number-of-blank-nodes | 1.1 ms | 1.50 s | 2.3 ms | 696.8 ms | 262.6 ms | 1.7 ms |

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
