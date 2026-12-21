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
| load (s) | 1.679 | 2.898 | 3.331 | 10.63 | 18.243 | 0.856 |
| answered | 102 | 101 | 98 | 102 | 102 | 101 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 0 | 1 |
| **geometric mean** | **6.8 ms** | **111.8 ms** | **22.0 ms** | **129.7 ms** | **108.8 ms** | **6.3 ms** |
| join | 8.1 ms | 95.7 ms | 35.6 ms | 98.1 ms | 63.5 ms | 7.2 ms |
| optional | 11.6 ms | 432.8 ms | 29.6 ms | 450.3 ms | 321.4 ms | 6.2 ms |
| minus | 11.2 ms | 252.3 ms | 27.2 ms | 209.4 ms | 124.2 ms | 4.6 ms |
| exists | 11.5 ms | 818.7 ms | 17.9 ms | 269.8 ms | 267.8 ms | 4.5 ms |
| union | 7.2 ms | 616.7 ms | 12.5 ms | 458.7 ms | 121.6 ms | 3.7 ms |
| group by / distinct | 6.5 ms | 26.1 ms | 10.5 ms | 56.3 ms | 67.7 ms | 6.8 ms |
| property path | 11.8 ms | 59.0 ms | 36.5 ms | 75.6 ms | 54.2 ms | 10.8 ms |
| regex / string | 8.0 ms | 68.5 ms | 67.2 ms | 88.6 ms | 169.2 ms | 9.3 ms |
| result size | 41.7 ms | 138.3 ms | 256.0 ms | 256.0 ms | 192.2 ms | 57.9 ms |
| numeric | 1.5 ms | 3.3 ms | 6.9 ms | 9.2 ms | 10.8 ms | 2.8 ms |
| filter / language | 2.0 ms | 582.6 ms | 13.9 ms | 185.4 ms | 105.1 ms | 4.8 ms |
| date | 1.2 ms | 2.7 ms | 3.8 ms | 8.9 ms | 12.9 ms | 3.6 ms |
| count | 1.0 ms | 938.2 ms | 3.0 ms | 1.40 s | 582.3 ms | 3.8 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 5.0 ms | 106.1 ms | 34.0 ms | 125.7 ms | 108.7 ms | 12.6 ms |
| join-2-large-small | 3.4 ms | 39.4 ms | 18.1 ms | 24.2 ms | 34.2 ms | 6.4 ms |
| join-2-large-large | 22.1 ms | 457.9 ms | 23.0 ms | 521.4 ms | 134.2 ms | 13.5 ms |
| join-2-largest-result | 13.2 ms | 438.4 ms | 17.5 ms | 451.5 ms | 78.1 ms | 7.5 ms |
| join-2-large-large-with-large-result | 11.2 ms | 448.7 ms | 17.4 ms | 431.0 ms | 72.7 ms | 7.3 ms |
| join-2-large-large-with-small-result | 8.4 ms | 134.1 ms | 17.6 ms | 111.6 ms | 72.9 ms | 3.7 ms |
| join-3-star-largest-sum-of-join-sizes | 19.7 ms | 668.2 ms | 28.4 ms | 390.0 ms | 144.8 ms | 19.8 ms |
| join-3-chain-largest-sum-of-join-sizes | 16.6 ms | 613.7 ms | 36.3 ms | 279.9 ms | 279.7 ms | 9.5 ms |
| join-xlarge-star-on-small-predicates | 3.7 ms | 13.7 ms | 188.3 ms | 15.3 ms | 39.2 ms | 3.1 ms |
| join-xlarge-chain-on-small-predicates | 2.7 ms | 4.5 ms | 1.81 s | 19.1 ms | 32.6 ms | 2.9 ms |
| optional-join-small-large | 3.6 ms | 7.2 ms | 23.3 ms | 79.4 ms | 34.7 ms | 5.5 ms |
| optional-join-large-small | 3.5 ms | 2.17 s | 44.7 ms | 5.76 s | 1.37 s | 5.3 ms |
| optional-join-large-large | 23.6 ms | 2.23 s | 37.1 ms | 2.10 s | 1.34 s | 8.5 ms |
| optional-join-2-large-large-with-large-result | 15.7 ms | 444.5 ms | 19.8 ms | 247.5 ms | 296.4 ms | 7.8 ms |
| optional-join-2-large-large-with-small-join-result-1 | 7.3 ms | 164.9 ms | 19.5 ms | 109.8 ms | 67.5 ms | 4.1 ms |
| optional-join-2-large-large-with-small-join-result-2 | 6.9 ms | 369.4 ms | 24.0 ms | 225.5 ms | 202.6 ms | 3.8 ms |
| optional-join-3-star-1 | 18.7 ms | 1.28 s | 32.7 ms | 753.5 ms | 813.6 ms | 14.6 ms |
| optional-join-3-star-2 | 19.8 ms | 503.1 ms | 28.9 ms | 434.4 ms | 386.4 ms | 5.6 ms |
| optional-join-3-chain-1 | 21.5 ms | 621.0 ms | 34.5 ms | 342.8 ms | 379.0 ms | 5.3 ms |
| optional-join-3-chain-2 | 24.0 ms | 606.7 ms | 43.8 ms | 520.4 ms | 380.7 ms | 6.2 ms |
| minus-join-small-large | 3.6 ms | 489.0 ms | 23.4 ms | 364.4 ms | 148.1 ms | 3.8 ms |
| minus-join-large-small | 3.3 ms | 169.5 ms | 44.6 ms | 289.1 ms | 274.2 ms | 3.6 ms |
| minus-join-large-large | 24.6 ms | 220.8 ms | 38.7 ms | 378.0 ms | 239.7 ms | 4.8 ms |
| minus-join-2-large-large-with-large-result | 16.8 ms | 481.3 ms | 23.0 ms | 343.8 ms | 122.3 ms | 5.0 ms |
| minus-join-2-large-large-with-small-join-result-1 | 6.5 ms | 52.0 ms | 12.0 ms | 53.4 ms | 32.6 ms | 3.0 ms |
| minus-join-2-large-large-with-small-join-result-2 | 8.6 ms | 32.3 ms | 15.3 ms | 53.2 ms | 44.4 ms | 2.9 ms |
| minus-join-3-star-1 | 16.2 ms | 540.8 ms | 28.6 ms | 210.0 ms | 156.5 ms | 8.6 ms |
| minus-join-3-star-2 | 18.2 ms | 435.6 ms | 26.6 ms | 178.3 ms | 125.2 ms | 5.5 ms |
| minus-join-3-chain-1 | 17.8 ms | 793.7 ms | 38.3 ms | 418.7 ms | 172.0 ms | 5.2 ms |
| minus-join-3-chain-2 | 22.3 ms | 376.8 ms | 44.7 ms | 266.0 ms | 150.0 ms | 6.0 ms |
| exists-join-small-large | 3.8 ms | 9.8 ms | 15.8 ms | 18.4 ms | 71.5 ms | 3.8 ms |
| exists-join-large-small | 3.6 ms | 2.15 s | 20.2 ms | 2.69 s | 1.66 s | 3.6 ms |
| exists-join-large-large | 22.8 ms | 2.16 s | 22.6 ms | 2.51 s | 1.42 s | 5.1 ms |
| exists-join-2-large-large-with-large-result | 15.3 ms | 373.0 ms | 12.2 ms | 166.4 ms | 206.1 ms | 5.3 ms |
| exists-join-2-large-large-with-small-join-result-1 | 6.3 ms | 132.7 ms | 7.9 ms | 48.8 ms | 71.2 ms | 3.0 ms |
| exists-join-2-large-large-with-small-join-result-2 | 8.2 ms | 366.4 ms | 8.3 ms | 134.3 ms | 177.2 ms | 3.1 ms |
| exists-join-3-star-1 | 19.9 ms | 1.23 s | 34.3 ms | 593.9 ms | 234.3 ms | 5.4 ms |
| exists-join-3-star-2 | 21.5 ms | 665.5 ms | 21.0 ms | 309.4 ms | 253.3 ms | 5.9 ms |
| exists-join-3-chain-1 | 17.7 ms | 553.7 ms | 25.3 ms | 247.9 ms | 248.1 ms | 5.3 ms |
| exists-join-3-chain-2 | 21.0 ms | timeout | 31.6 ms | 330.7 ms | 293.1 ms | 6.4 ms |
| union-no-constraint | 2.6 ms | 198.8 ms | 6.3 ms | 159.8 ms | 117.8 ms | 2.3 ms |
| union-constraint-from-star | 20.9 ms | 542.2 ms | 14.4 ms | 1.50 s | 95.1 ms | 4.7 ms |
| union-constraint-small-join | 7.2 ms | 586.2 ms | 16.9 ms | 134.8 ms | 43.6 ms | 2.9 ms |
| union-constraint-large-join | 19.7 ms | 674.2 ms | 14.4 ms | 2.61 s | 222.9 ms | 4.6 ms |
| union-constraint-filter-restrictive | 2.6 ms | 2.09 s | 13.9 ms | 240.3 ms | 244.0 ms | 4.9 ms |
| multicolumn-join-small | 9.7 ms | 9.3 ms | 11.5 ms | 17.7 ms | 15.1 ms | 7.1 ms |
| multicolumn-join-large | 5.4 ms | 49.3 ms | 13.7 ms | 40.7 ms | 26.6 ms | 7.0 ms |
| group-by-count-object-high-multiplicity | 2.2 ms | 11.0 ms | 6.4 ms | 124.0 ms | 97.6 ms | 5.0 ms |
| group-by-count-object-low-multiplicity | 11.4 ms | 111.2 ms | 11.9 ms | 412.6 ms | 299.1 ms | 10.7 ms |
| group-by-count-object-wrong-sort-order | 6.7 ms | 186.8 ms | 21.4 ms | 151.9 ms | 181.6 ms | 19.4 ms |
| group-by-complex-aggregate | 28.4 ms | 501.7 ms | 31.8 ms | 253.3 ms | 464.9 ms | 28.1 ms |
| group-by-implicit-numeric-baseline | 2.4 ms | 3.0 ms | 6.8 ms | 6.7 ms | 7.9 ms | 3.3 ms |
| group-by-implicit-numeric-sum | 2.4 ms | 2.6 ms | 7.4 ms | 5.8 ms | 21.4 ms | 3.7 ms |
| group-by-implicit-numeric-min | 2.4 ms | 3.5 ms | 7.4 ms | 9.7 ms | 10.8 ms | 3.1 ms |
| group-by-implicit-numeric-max | 2.3 ms | 3.1 ms | 6.9 ms | 4.7 ms | 11.0 ms | 3.1 ms |
| group-by-implicit-numeric-avg | 2.3 ms | 3.1 ms | 7.1 ms | 12.3 ms | 14.0 ms | 3.3 ms |
| group-by-implicit-string-baseline | 2.1 ms | 43.7 ms | 4.9 ms | 766.2 ms | 70.0 ms | 2.6 ms |
| group-by-implicit-string-min | 51.6 ms | 89.9 ms | ~~6.5 ms~~ wrong | 115.1 ms | 165.9 ms | 21.3 ms |
| group-by-implicit-string-max | 29.9 ms | 61.5 ms | 6.7 ms | 111.5 ms | 99.8 ms | 13.8 ms |
| group-by-string-groupconcat | 91.7 ms | 111.0 ms | 191.4 ms | 185.3 ms | 416.6 ms | 36.3 ms |
| distinct-count-object-high-multiplicity | 2.0 ms | 11.0 ms | 4.8 ms | 13.5 ms | 39.1 ms | 2.4 ms |
| distinct-count-object-low-multiplicity | 4.1 ms | 28.5 ms | 6.3 ms | 92.9 ms | 100.0 ms | 2.0 ms |
| distinct-count-object-wrong-sort-order | 13.5 ms | 184.5 ms | 11.3 ms | 104.3 ms | 151.4 ms | 12.5 ms |
| transitive-path-plus | 16.0 ms | 147.7 ms | 105.5 ms | 372.2 ms | 232.3 ms | 13.3 ms |
| transitive-path-plus-fixed-subject | 2.8 ms | 2.7 ms | 5.1 ms | 4.9 ms | 8.3 ms | 3.0 ms |
| transitive-path-large-join-and-plus | 15.3 ms | 193.7 ms | 62.8 ms | 151.5 ms | 70.7 ms | 19.2 ms |
| transitive-path-small-join-and-plus | 27.7 ms | 154.4 ms | 52.3 ms | 118.0 ms | 63.4 ms | 17.5 ms |
| regex-3-contains | 8.5 ms | 68.0 ms | 151.1 ms | 68.2 ms | 246.5 ms | 10.1 ms |
| regex-3-fixed | 9.0 ms | 63.4 ms | 153.2 ms | 109.5 ms | 101.9 ms | 7.3 ms |
| regex-3 | 10.1 ms | 94.6 ms | 153.3 ms | 97.3 ms | 119.4 ms | 8.0 ms |
| regex-prefix-1 | 5.2 ms | 65.5 ms | 17.2 ms | 82.7 ms | 120.8 ms | 6.8 ms |
| regex-prefix-2 | 6.9 ms | 68.8 ms | 4.9 ms | 74.1 ms | 96.0 ms | 6.2 ms |
| regex-prefix-3 | 6.7 ms | 66.4 ms | 4.8 ms | 78.4 ms | 119.7 ms | 6.4 ms |
| strlen | 7.0 ms | 63.3 ms | 149.5 ms | 70.4 ms | 177.1 ms | 6.2 ms |
| strbefore | 9.6 ms | 67.1 ms | 161.4 ms | 115.0 ms | 270.6 ms | 29.7 ms |
| strafter | 9.0 ms | 67.9 ms | 161.8 ms | 79.9 ms | 239.7 ms | 28.8 ms |
| strstarts | 8.4 ms | 66.9 ms | 152.7 ms | 115.1 ms | 238.0 ms | 7.6 ms |
| strends | 9.6 ms | 66.6 ms | 149.9 ms | 102.1 ms | 285.6 ms | 7.4 ms |
| result-size-tiny | 2.4 ms | 2.7 ms | 5.5 ms | 5.5 ms | 6.6 ms | 3.2 ms |
| result-size-small | 4.0 ms | 6.8 ms | 13.5 ms | 25.1 ms | 25.8 ms | 5.2 ms |
| result-size-medium | 88.8 ms | 475.8 ms | 844.5 ms | 682.4 ms | 408.1 ms | 162.0 ms |
| result-size-large | 337.2 ms | 2.48 s | 4.17 s | 3.44 s | 1.92 s | 536.2 ms |
| result-size-xlarge | 433.3 ms | 2.38 s | 4.23 s | 3.40 s | 1.98 s | 449.5 ms |
| numeric-baseline | 1.8 ms | 3.3 ms | 7.9 ms | 9.6 ms | 10.5 ms | 3.4 ms |
| numeric-abs | 2.2 ms | 3.4 ms | 7.3 ms | 12.5 ms | 14.8 ms | 3.6 ms |
| numeric-ceil | 1.7 ms | 3.7 ms | 6.4 ms | 8.6 ms | 11.1 ms | 2.6 ms |
| numeric-floor | 1.3 ms | 3.2 ms | 6.4 ms | 8.7 ms | 10.0 ms | 2.4 ms |
| numeric-round | 1.2 ms | 3.2 ms | 7.7 ms | 7.1 ms | 10.3 ms | 2.4 ms |
| numeric-add | 1.1 ms | 3.2 ms | 6.2 ms | 8.7 ms | 15.5 ms | 2.4 ms |
| numeric-greater | 1.3 ms | 3.2 ms | ~~7.3 ms~~ wrong | 9.9 ms | 6.1 ms | ~~2.4 ms~~ wrong |
| filter-few-results | 1.2 ms | 1.66 s | 17.5 ms | 68.8 ms | 112.3 ms | 4.0 ms |
| filter-many-results | 1.1 ms | 1.71 s | 38.3 ms | 704.7 ms | 150.0 ms | 4.5 ms |
| filter-language-en | 6.1 ms | 69.4 ms | 4.0 ms | 131.5 ms | 69.0 ms | 6.0 ms |
| date-year | 1.0 ms | 2.7 ms | 4.1 ms | 12.6 ms | 15.1 ms | 3.7 ms |
| date-month | 1.3 ms | 2.3 ms | 3.8 ms | 7.1 ms | 13.0 ms | 3.7 ms |
| date-day | 1.3 ms | 3.1 ms | 3.4 ms | 8.0 ms | 10.9 ms | 3.4 ms |
| number-of-triples | 1.0 ms | 451.7 ms | 2.7 ms | 737.7 ms | 424.8 ms | 3.0 ms |
| number-of-subjects | 1.0 ms | 594.3 ms | 2.7 ms | 961.5 ms | 517.8 ms | 4.6 ms |
| number-of-predicates | 1.0 ms | 494.8 ms | 2.9 ms | 1.23 s | 458.9 ms | 3.0 ms |
| number-of-objects | 1.0 ms | 652.7 ms | ~~2.7 ms~~ wrong | 3.38 s | 1.47 s | 7.1 ms |
| number-of-literals | 1.0 ms | 3.06 s | ~~22.2 ms~~ wrong | 1.85 s | 704.6 ms | 3.2 ms |
| number-of-blank-nodes | 1.1 ms | 2.57 s | 3.8 ms | 1.35 s | 373.0 ms | 3.0 ms |

</details>

Queries where engines disagree (row count, or the value of a one-row answer):

- group-by-complex-aggregate: no majority (tripletrail: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, oxigraph: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, qlever: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, jena: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, graphdb: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, maplib: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http)
- group-by-implicit-string-min: qlever differ (qlever: ['-1']; majority: ['"466,885 ""Snarvei"""'])
- group-by-implicit-string-max: no majority (tripletrail: ['Landsomfattende LPS - korrigert fra associated positioning system'], oxigraph: ['Øysteinstul track 2 (SP2-O)'], qlever: ['YTTERHEI'], jena: ['Landsomfattende LPS - korrigert fra associated positioning system'], graphdb: ['Landsomfattende LPS - korrigert fra associated positioning system'], maplib: ['Øysteinstul track 2 (SP2-O)'])
- numeric-greater: qlever, maplib differ (qlever: ['958'], maplib: ['958']; majority: ['None'])
- number-of-objects: qlever differ (qlever: ['467289']; majority: ['467302'])
- number-of-literals: qlever differ (qlever: ['281721']; majority: ['311870'])
