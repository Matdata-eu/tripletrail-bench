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
| load (s) | 1.152 | 3.196 | 3.683 | 10.238 | 16.555 | 0.851 |
| answered | 102 | 101 | 98 | 102 | 101 | 99 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 1 | 3 |
| **geometric mean** | **7.3 ms** | **109.5 ms** | **22.4 ms** | **149.6 ms** | **95.3 ms** | **15.0 ms** |
| join | 7.2 ms | 79.6 ms | 37.5 ms | 101.2 ms | 70.3 ms | 16.0 ms |
| optional | 12.7 ms | 432.1 ms | 27.0 ms | 466.3 ms | 176.8 ms | 14.9 ms |
| minus | 11.4 ms | 249.9 ms | 28.8 ms | 255.6 ms | 99.6 ms | 12.8 ms |
| exists | 11.6 ms | 842.4 ms | 19.3 ms | 545.6 ms | 344.9 ms | 20.4 ms |
| union | 7.3 ms | 601.7 ms | 19.0 ms | 321.8 ms | 162.6 ms | 10.9 ms |
| group by / distinct | 8.2 ms | 26.1 ms | 11.8 ms | 69.2 ms | 45.2 ms | 11.0 ms |
| property path | 11.1 ms | 62.3 ms | 39.3 ms | 112.6 ms | 53.8 ms | 52.3 ms |
| regex / string | 13.7 ms | 73.0 ms | 59.9 ms | 89.7 ms | 136.6 ms | 10.2 ms |
| result size | 44.3 ms | 142.8 ms | 256.3 ms | 273.9 ms | 254.9 ms | 112.4 ms |
| numeric | 1.4 ms | 2.8 ms | 6.0 ms | 14.0 ms | 8.8 ms | 5.5 ms |
| filter / language | 1.9 ms | 566.4 ms | 9.3 ms | 187.3 ms | 190.0 ms | 6.0 ms |
| date | 1.1 ms | 2.9 ms | 3.3 ms | 11.8 ms | 8.7 ms | 4.6 ms |
| count | 1.0 ms | 923.8 ms | 3.4 ms | 902.5 ms | 435.0 ms | 45.2 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 5.4 ms | 33.6 ms | 34.1 ms | 99.8 ms | 208.4 ms | 17.0 ms |
| join-2-large-small | 3.7 ms | 13.7 ms | 22.8 ms | 44.2 ms | 21.3 ms | 12.4 ms |
| join-2-large-large | 23.8 ms | 447.3 ms | 24.3 ms | 520.7 ms | 142.8 ms | 14.0 ms |
| join-2-largest-result | 9.9 ms | 439.2 ms | 20.8 ms | 423.9 ms | 116.1 ms | 16.9 ms |
| join-2-large-large-with-large-result | 11.8 ms | 432.7 ms | 20.3 ms | 424.9 ms | 104.0 ms | 18.3 ms |
| join-2-large-large-with-small-result | 8.2 ms | 128.6 ms | 17.7 ms | 140.6 ms | 61.6 ms | 9.0 ms |
| join-3-star-largest-sum-of-join-sizes | 21.4 ms | 695.4 ms | 30.7 ms | 413.5 ms | 164.1 ms | 22.2 ms |
| join-3-chain-largest-sum-of-join-sizes | 13.0 ms | 610.8 ms | 39.4 ms | 280.2 ms | 129.1 ms | 23.5 ms |
| join-xlarge-star-on-small-predicates | 3.3 ms | 14.4 ms | 184.0 ms | 30.7 ms | 41.1 ms | 39.6 ms |
| join-xlarge-chain-on-small-predicates | 3.2 ms | 4.8 ms | 1.53 s | 14.0 ms | 29.5 ms | 26.2 ms |
| optional-join-small-large | 3.5 ms | 7.3 ms | 27.0 ms | 85.8 ms | 23.1 ms | 9.7 ms |
| optional-join-large-small | 3.8 ms | 2.20 s | 25.1 ms | 5.69 s | 694.0 ms | 11.8 ms |
| optional-join-large-large | 30.3 ms | 2.26 s | 29.8 ms | 2.00 s | 640.8 ms | 15.2 ms |
| optional-join-2-large-large-with-large-result | 16.4 ms | 442.7 ms | 14.2 ms | 250.4 ms | 155.5 ms | 14.4 ms |
| optional-join-2-large-large-with-small-join-result-1 | 9.6 ms | 134.7 ms | 17.0 ms | 135.5 ms | 64.4 ms | 10.0 ms |
| optional-join-2-large-large-with-small-join-result-2 | 8.7 ms | 367.1 ms | 17.4 ms | 251.7 ms | 106.1 ms | 10.3 ms |
| optional-join-3-star-1 | 15.8 ms | 1.28 s | 39.2 ms | 760.0 ms | 366.5 ms | 19.2 ms |
| optional-join-3-star-2 | 18.6 ms | 532.4 ms | 32.2 ms | 424.4 ms | 174.0 ms | 18.9 ms |
| optional-join-3-chain-1 | 24.7 ms | 655.8 ms | 37.7 ms | 369.3 ms | 195.0 ms | 23.0 ms |
| optional-join-3-chain-2 | 27.8 ms | 635.8 ms | 50.7 ms | 490.2 ms | 219.7 ms | 24.9 ms |
| minus-join-small-large | 3.3 ms | 480.4 ms | 18.0 ms | 304.5 ms | 145.5 ms | 13.5 ms |
| minus-join-large-small | 3.3 ms | 144.6 ms | 41.2 ms | 272.5 ms | 151.0 ms | 11.5 ms |
| minus-join-large-large | 23.8 ms | 243.2 ms | 39.1 ms | 346.1 ms | 154.7 ms | 12.8 ms |
| minus-join-2-large-large-with-large-result | 15.0 ms | 442.9 ms | 26.0 ms | 313.9 ms | 113.4 ms | 11.0 ms |
| minus-join-2-large-large-with-small-join-result-1 | 7.4 ms | 49.8 ms | 14.3 ms | 59.5 ms | 47.0 ms | 8.6 ms |
| minus-join-2-large-large-with-small-join-result-2 | 7.5 ms | 33.3 ms | 17.6 ms | 57.4 ms | 54.5 ms | 10.2 ms |
| minus-join-3-star-1 | 19.1 ms | 533.2 ms | 34.8 ms | 212.6 ms | 102.4 ms | 17.0 ms |
| minus-join-3-star-2 | 21.2 ms | 433.0 ms | 31.4 ms | 411.9 ms | 61.2 ms | 14.5 ms |
| minus-join-3-chain-1 | 18.2 ms | 804.5 ms | 42.1 ms | 866.2 ms | 145.8 ms | 14.8 ms |
| minus-join-3-chain-2 | 23.8 ms | 412.4 ms | 45.3 ms | 510.6 ms | 106.5 ms | 17.5 ms |
| exists-join-small-large | 3.2 ms | 10.0 ms | 17.3 ms | 22.7 ms | 54.1 ms | 12.8 ms |
| exists-join-large-small | 3.3 ms | 2.16 s | 20.6 ms | 2.64 s | 1.77 s | 15.5 ms |
| exists-join-large-large | 27.8 ms | 2.18 s | 17.4 ms | 2.70 s | 1.84 s | 22.2 ms |
| exists-join-2-large-large-with-large-result | 17.0 ms | 383.3 ms | 13.1 ms | 393.9 ms | 252.4 ms | 21.6 ms |
| exists-join-2-large-large-with-small-join-result-1 | 7.7 ms | 134.0 ms | 8.0 ms | 161.9 ms | 113.5 ms | 11.5 ms |
| exists-join-2-large-large-with-small-join-result-2 | 6.0 ms | 396.0 ms | 8.4 ms | 353.8 ms | 381.7 ms | 13.3 ms |
| exists-join-3-star-1 | 17.1 ms | 1.27 s | 34.7 ms | 1.63 s | 285.3 ms | 29.4 ms |
| exists-join-3-star-2 | 20.2 ms | 705.2 ms | 21.5 ms | 725.9 ms | 273.1 ms | 27.0 ms |
| exists-join-3-chain-1 | 19.1 ms | 579.5 ms | 34.3 ms | 683.6 ms | 472.1 ms | 32.2 ms |
| exists-join-3-chain-2 | 28.0 ms | timeout | 51.9 ms | 789.4 ms | 336.3 ms | 33.1 ms |
| union-no-constraint | 2.5 ms | 195.7 ms | 7.9 ms | 336.9 ms | 190.8 ms | 10.9 ms |
| union-constraint-from-star | 23.4 ms | 540.2 ms | 25.3 ms | 1.58 s | 234.0 ms | 14.3 ms |
| union-constraint-small-join | 6.8 ms | 568.7 ms | 22.2 ms | 72.6 ms | 56.1 ms | 10.7 ms |
| union-constraint-large-join | 21.7 ms | 655.3 ms | 25.8 ms | 951.0 ms | 279.3 ms | 13.7 ms |
| union-constraint-filter-restrictive | 2.4 ms | 2.00 s | 21.6 ms | 93.7 ms | ~~295.5 ms~~ wrong | 6.7 ms |
| multicolumn-join-small | 2.5 ms | 9.3 ms | 13.7 ms | 14.8 ms | 24.7 ms | 9.2 ms |
| multicolumn-join-large | 5.9 ms | 47.1 ms | 11.8 ms | 26.8 ms | 48.8 ms | 6.9 ms |
| group-by-count-object-high-multiplicity | 2.9 ms | 11.1 ms | 6.3 ms | 82.7 ms | 61.1 ms | 6.2 ms |
| group-by-count-object-low-multiplicity | 10.6 ms | 108.4 ms | 14.1 ms | 340.5 ms | 121.1 ms | 10.9 ms |
| group-by-count-object-wrong-sort-order | 12.8 ms | 179.4 ms | 23.9 ms | 152.9 ms | 54.0 ms | 45.2 ms |
| group-by-complex-aggregate | 34.1 ms | 521.4 ms | 29.9 ms | 256.3 ms | 194.2 ms | 49.8 ms |
| group-by-implicit-numeric-baseline | 2.5 ms | 3.4 ms | 7.4 ms | 11.2 ms | 7.7 ms | 6.8 ms |
| group-by-implicit-numeric-sum | 2.5 ms | 2.6 ms | 9.5 ms | 10.0 ms | 12.9 ms | 5.5 ms |
| group-by-implicit-numeric-min | 2.5 ms | 2.5 ms | 7.8 ms | 18.5 ms | 13.8 ms | 5.1 ms |
| group-by-implicit-numeric-max | 2.5 ms | 3.4 ms | 7.7 ms | 8.3 ms | 9.1 ms | 4.6 ms |
| group-by-implicit-numeric-avg | 2.5 ms | 3.4 ms | 7.7 ms | 17.8 ms | 12.5 ms | 5.0 ms |
| group-by-implicit-string-baseline | 2.4 ms | 47.9 ms | 5.6 ms | 845.6 ms | 46.7 ms | 6.5 ms |
| group-by-implicit-string-min | 48.6 ms | 78.4 ms | ~~7.3 ms~~ wrong | 141.5 ms | 179.6 ms | ~~6.8 ms~~ wrong |
| group-by-implicit-string-max | 32.5 ms | 63.9 ms | 7.3 ms | 120.1 ms | 144.0 ms | 6.7 ms |
| group-by-string-groupconcat | 86.7 ms | 109.4 ms | 193.1 ms | 178.7 ms | 271.5 ms | 51.0 ms |
| distinct-count-object-high-multiplicity | 4.1 ms | 11.1 ms | 4.8 ms | 32.9 ms | 24.1 ms | 8.2 ms |
| distinct-count-object-low-multiplicity | 12.6 ms | 28.7 ms | 8.5 ms | 88.4 ms | 64.7 ms | 8.9 ms |
| distinct-count-object-wrong-sort-order | 17.5 ms | 183.7 ms | 18.4 ms | 109.3 ms | 50.2 ms | 37.4 ms |
| transitive-path-plus | 18.5 ms | 187.1 ms | 127.1 ms | 372.4 ms | 135.9 ms | 65.4 ms |
| transitive-path-plus-fixed-subject | 2.8 ms | 2.8 ms | 5.0 ms | 17.0 ms | 13.8 ms | 22.5 ms |
| transitive-path-large-join-and-plus | 17.6 ms | 191.9 ms | 65.0 ms | 189.8 ms | 82.4 ms | 97.2 ms |
| transitive-path-small-join-and-plus | 16.8 ms | 152.8 ms | 58.2 ms | 134.2 ms | 54.1 ms | ~~80.9 ms~~ wrong |
| regex-3-contains | 12.9 ms | 70.2 ms | 147.7 ms | 67.3 ms | 148.6 ms | 8.1 ms |
| regex-3-fixed | 10.2 ms | 64.8 ms | 150.9 ms | 130.8 ms | 136.0 ms | 7.6 ms |
| regex-3 | 10.1 ms | 64.6 ms | 150.6 ms | 88.4 ms | 143.0 ms | 9.1 ms |
| regex-prefix-1 | 7.6 ms | 93.7 ms | 5.4 ms | 88.5 ms | 109.0 ms | 7.9 ms |
| regex-prefix-2 | 7.7 ms | 67.2 ms | 5.0 ms | 76.9 ms | 113.7 ms | 7.4 ms |
| regex-prefix-3 | 7.4 ms | 64.9 ms | 4.8 ms | 79.8 ms | 113.1 ms | 7.4 ms |
| strlen | 21.4 ms | 62.1 ms | 147.7 ms | 67.1 ms | 145.8 ms | 7.8 ms |
| strbefore | 22.9 ms | 98.8 ms | 157.3 ms | 103.1 ms | 188.8 ms | 31.1 ms |
| strafter | 22.5 ms | 68.9 ms | 160.7 ms | 96.2 ms | 146.5 ms | 30.0 ms |
| strstarts | 22.0 ms | 64.9 ms | 149.3 ms | 107.4 ms | 140.2 ms | 8.5 ms |
| strends | 23.1 ms | 96.1 ms | 147.3 ms | 100.2 ms | 135.0 ms | 8.3 ms |
| result-size-tiny | 2.8 ms | 2.0 ms | 5.6 ms | 7.7 ms | 6.8 ms | 5.6 ms |
| result-size-small | 4.2 ms | 10.6 ms | 13.5 ms | 24.5 ms | 31.7 ms | 9.9 ms |
| result-size-medium | 92.9 ms | 476.7 ms | 829.8 ms | 692.8 ms | 501.4 ms | 281.6 ms |
| result-size-large | 400.7 ms | 2.46 s | 4.19 s | 3.47 s | 3.15 s | 1.13 s |
| result-size-xlarge | 383.3 ms | 2.43 s | 4.19 s | 3.40 s | 3.17 s | 1.01 s |
| numeric-baseline | 1.8 ms | 3.7 ms | 4.5 ms | 14.4 ms | 9.8 ms | 7.2 ms |
| numeric-abs | 2.0 ms | 3.6 ms | 4.9 ms | 18.4 ms | 18.7 ms | 5.6 ms |
| numeric-ceil | 1.6 ms | 2.6 ms | 7.3 ms | 13.3 ms | 6.9 ms | 4.9 ms |
| numeric-floor | 1.5 ms | 2.5 ms | 6.7 ms | 12.9 ms | 6.0 ms | 6.7 ms |
| numeric-round | 1.1 ms | 2.4 ms | 10.1 ms | 12.1 ms | 5.5 ms | 4.8 ms |
| numeric-add | 1.0 ms | 2.6 ms | 4.3 ms | 13.0 ms | 8.9 ms | 4.3 ms |
| numeric-greater | 1.2 ms | 2.7 ms | ~~3.8 ms~~ wrong | 14.6 ms | 11.4 ms | ~~5.2 ms~~ wrong |
| filter-few-results | 1.1 ms | 1.63 s | 8.9 ms | 72.9 ms | 206.3 ms | 5.3 ms |
| filter-many-results | 1.3 ms | 1.64 s | 24.2 ms | 715.5 ms | 291.4 ms | 5.7 ms |
| filter-language-en | 4.8 ms | 68.0 ms | 3.7 ms | 126.0 ms | 114.1 ms | 7.1 ms |
| date-year | 1.2 ms | 4.1 ms | 3.1 ms | 12.3 ms | 8.7 ms | 5.3 ms |
| date-month | 1.1 ms | 2.5 ms | 3.0 ms | 9.2 ms | 7.9 ms | 5.0 ms |
| date-day | 1.1 ms | 2.5 ms | 3.7 ms | 14.3 ms | 9.6 ms | 3.6 ms |
| number-of-triples | 1.0 ms | 460.0 ms | 2.7 ms | 744.8 ms | 400.2 ms | 2.6 ms |
| number-of-subjects | 1.1 ms | 572.7 ms | 3.4 ms | 939.2 ms | 437.5 ms | 91.3 ms |
| number-of-predicates | 0.9 ms | 502.2 ms | 3.1 ms | 497.9 ms | 412.3 ms | 95.6 ms |
| number-of-objects | 0.9 ms | 635.2 ms | ~~3.2 ms~~ wrong | 2.24 s | 592.5 ms | 368.6 ms |
| number-of-literals | 1.0 ms | 2.91 s | ~~13.0 ms~~ wrong | 992.0 ms | 572.9 ms | 44.3 ms |
| number-of-blank-nodes | 0.9 ms | 2.54 s | 4.5 ms | 699.2 ms | 276.5 ms | 22.9 ms |

</details>

Queries where engines disagree (row count, or the value of a one-row answer):

- union-constraint-filter-restrictive: graphdb differ (graphdb: ['598471']; majority: ['0'])
- group-by-complex-aggregate: no majority (tripletrail: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, oxigraph: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, qlever: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, jena: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, graphdb: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, maplib: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http)
- group-by-implicit-string-min: qlever, maplib differ (qlever: ['-1'], maplib: ['None']; majority: ['"466,885 ""Snarvei"""'])
- group-by-implicit-string-max: no majority (tripletrail: ['Landsomfattende LPS - korrigert fra associated positioning system'], oxigraph: ['Øysteinstul track 2 (SP2-O)'], qlever: ['YTTERHEI'], jena: ['Landsomfattende LPS - korrigert fra associated positioning system'], graphdb: ['Landsomfattende LPS - korrigert fra associated positioning system'], maplib: ['None'])
- transitive-path-small-join-and-plus: maplib differ (maplib: ['5076']; majority: ['20057'])
- numeric-greater: qlever, maplib differ (qlever: ['958'], maplib: ['958']; majority: ['None'])
- number-of-objects: qlever differ (qlever: ['467289']; majority: ['467302'])
- number-of-literals: qlever differ (qlever: ['281721']; majority: ['311870'])
