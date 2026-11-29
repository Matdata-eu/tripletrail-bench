# Sparqloscope results

One cold run per query after an engine restart (QLever's cache cleared before each query), at the client, HTTP included. Failed and timed-out queries count as 2 x the timeout in the geometric means, as on the QLever evaluation site. A query whose answer (row count, or the value of a one-row answer) differs from the majority is wrong: it is left out of that engine's geometric means, counted in the wrong row, marked in the per-query table and listed in the last section. The majority is at least two engines, and more than half of those that answered.

## bsbm-2785 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 0.569 | 1.505 | 1.891 | 5.778 | 12.396 | 0.428 |
| answered | 102 | 101 | 98 | 102 | 101 | 99 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 1 | 3 |
| **geometric mean** | **2.6 ms** | **64.0 ms** | **7.1 ms** | **101.3 ms** | **57.8 ms** | **5.7 ms** |
| join | 2.8 ms | 45.6 ms | 8.9 ms | 78.7 ms | 40.3 ms | 5.4 ms |
| optional | 2.6 ms | 155.0 ms | 9.5 ms | 194.9 ms | 81.4 ms | 5.7 ms |
| minus | 2.3 ms | 87.1 ms | 6.8 ms | 74.9 ms | 36.5 ms | 4.5 ms |
| exists | 2.4 ms | 344.2 ms | 7.4 ms | 120.7 ms | 150.4 ms | 8.0 ms |
| union | 2.4 ms | 225.8 ms | 6.4 ms | 184.8 ms | 105.1 ms | 4.6 ms |
| group by / distinct | 2.8 ms | 35.6 ms | 4.2 ms | 89.9 ms | 52.7 ms | 4.7 ms |
| property path | 1.9 ms | 26.2 ms | 3.8 ms | 52.8 ms | 13.3 ms | 11.3 ms |
| regex / string | 1.9 ms | 11.4 ms | 23.9 ms | 23.7 ms | 31.1 ms | 3.2 ms |
| result size | 14.3 ms | 51.4 ms | 100.6 ms | 159.5 ms | 115.3 ms | 32.5 ms |
| numeric | 3.6 ms | 15.2 ms | 3.1 ms | 72.1 ms | 32.2 ms | 3.9 ms |
| filter / language | 1.3 ms | 160.6 ms | 3.1 ms | 84.8 ms | 36.8 ms | 2.9 ms |
| date | 3.3 ms | 28.9 ms | 3.5 ms | 167.6 ms | 101.7 ms | 3.1 ms |
| count | 1.0 ms | 452.9 ms | 2.2 ms | 1.11 s | 218.6 ms | 13.1 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 4.0 ms | 8.6 ms | 11.6 ms | 84.4 ms | 179.5 ms | 9.4 ms |
| join-2-large-small | 1.7 ms | 3.0 ms | 7.0 ms | 15.9 ms | 16.0 ms | 4.9 ms |
| join-2-large-large | 5.9 ms | 426.1 ms | 9.1 ms | 577.3 ms | 152.2 ms | 5.2 ms |
| join-2-largest-result | 3.9 ms | 176.0 ms | 6.2 ms | 289.7 ms | 64.0 ms | 6.1 ms |
| join-2-large-large-with-large-result | 3.2 ms | 169.5 ms | 6.0 ms | 273.3 ms | 45.4 ms | 6.1 ms |
| join-2-large-large-with-small-result | 3.0 ms | 91.6 ms | 9.6 ms | 105.2 ms | 42.4 ms | 3.8 ms |
| join-3-star-largest-sum-of-join-sizes | 3.8 ms | 547.7 ms | 10.4 ms | 543.3 ms | 95.2 ms | 8.5 ms |
| join-3-chain-largest-sum-of-join-sizes | 2.8 ms | 303.1 ms | 9.1 ms | 159.1 ms | 71.7 ms | 5.9 ms |
| join-xlarge-star-on-small-predicates | 1.2 ms | 5.5 ms | 12.0 ms | 12.7 ms | 11.5 ms | 6.2 ms |
| join-xlarge-chain-on-small-predicates | 1.1 ms | 1.9 ms | 11.4 ms | 9.4 ms | 7.9 ms | 3.1 ms |
| optional-join-small-large | 1.5 ms | 3.1 ms | 9.3 ms | 49.4 ms | 16.5 ms | 4.1 ms |
| optional-join-large-small | 1.4 ms | 310.8 ms | 8.7 ms | 1.39 s | 204.7 ms | 4.5 ms |
| optional-join-large-large | 4.3 ms | 352.1 ms | 8.3 ms | 289.7 ms | 135.4 ms | 4.9 ms |
| optional-join-2-large-large-with-large-result | 2.1 ms | 186.5 ms | 6.7 ms | 129.6 ms | 102.2 ms | 6.1 ms |
| optional-join-2-large-large-with-small-join-result-1 | 1.7 ms | 85.2 ms | 10.5 ms | 68.3 ms | 32.7 ms | 4.4 ms |
| optional-join-2-large-large-with-small-join-result-2 | 2.0 ms | 82.5 ms | 10.5 ms | 60.0 ms | 30.7 ms | 4.4 ms |
| optional-join-3-star-1 | 6.6 ms | 627.0 ms | 13.3 ms | 391.0 ms | 174.1 ms | 8.6 ms |
| optional-join-3-star-2 | 5.2 ms | 291.7 ms | 10.9 ms | 402.6 ms | 168.1 ms | 11.0 ms |
| optional-join-3-chain-1 | 3.4 ms | 312.6 ms | 9.7 ms | 195.7 ms | 97.1 ms | 5.8 ms |
| optional-join-3-chain-2 | 1.7 ms | 314.2 ms | 8.8 ms | 242.7 ms | 95.8 ms | 5.8 ms |
| minus-join-small-large | 1.4 ms | 56.5 ms | 5.8 ms | 56.6 ms | 37.1 ms | 3.4 ms |
| minus-join-large-small | 1.4 ms | 23.2 ms | 6.6 ms | 48.8 ms | 35.0 ms | 4.5 ms |
| minus-join-large-large | 3.8 ms | 132.7 ms | 6.7 ms | 85.7 ms | 40.5 ms | 4.5 ms |
| minus-join-2-large-large-with-large-result | 1.7 ms | 73.4 ms | 4.4 ms | 53.6 ms | 23.9 ms | 3.8 ms |
| minus-join-2-large-large-with-small-join-result-1 | 1.7 ms | 19.1 ms | 6.3 ms | 28.4 ms | 16.8 ms | 3.5 ms |
| minus-join-2-large-large-with-small-join-result-2 | 1.8 ms | 16.3 ms | 6.3 ms | 24.4 ms | 12.3 ms | 3.2 ms |
| minus-join-3-star-1 | 4.5 ms | 446.4 ms | 10.9 ms | 209.7 ms | 79.1 ms | 6.6 ms |
| minus-join-3-star-2 | 4.8 ms | 241.6 ms | 8.8 ms | 147.4 ms | 66.2 ms | 7.6 ms |
| minus-join-3-chain-1 | 2.7 ms | 215.8 ms | 7.3 ms | 127.8 ms | 51.3 ms | 5.5 ms |
| minus-join-3-chain-2 | 2.1 ms | 273.5 ms | 7.2 ms | 159.8 ms | 59.7 ms | 4.2 ms |
| exists-join-small-large | 1.3 ms | 4.2 ms | 4.8 ms | 17.4 ms | 18.0 ms | 5.3 ms |
| exists-join-large-small | 1.1 ms | 307.1 ms | 6.8 ms | 177.7 ms | 370.4 ms | 6.6 ms |
| exists-join-large-large | 3.7 ms | 355.6 ms | 8.4 ms | 170.5 ms | 297.3 ms | 8.4 ms |
| exists-join-2-large-large-with-large-result | 2.0 ms | 168.7 ms | 4.6 ms | 104.5 ms | 156.4 ms | 10.6 ms |
| exists-join-2-large-large-with-small-join-result-1 | 1.6 ms | 87.5 ms | 6.0 ms | 44.3 ms | 65.4 ms | 6.3 ms |
| exists-join-2-large-large-with-small-join-result-2 | 1.6 ms | 83.5 ms | 5.9 ms | 47.7 ms | 76.6 ms | 6.0 ms |
| exists-join-3-star-1 | 4.3 ms | 622.1 ms | 13.8 ms | 305.8 ms | 272.8 ms | 9.7 ms |
| exists-join-3-star-2 | 4.1 ms | 602.9 ms | 10.7 ms | 257.5 ms | 322.1 ms | 9.3 ms |
| exists-join-3-chain-1 | 5.8 ms | 303.5 ms | 8.4 ms | 164.0 ms | 199.0 ms | 10.9 ms |
| exists-join-3-chain-2 | 2.2 ms | timeout | 9.3 ms | 434.4 ms | 217.3 ms | 8.7 ms |
| union-no-constraint | 1.1 ms | 47.0 ms | 2.9 ms | 108.3 ms | 60.3 ms | 4.3 ms |
| union-constraint-from-star | 5.8 ms | 355.3 ms | 6.4 ms | 878.4 ms | 224.7 ms | 5.5 ms |
| union-constraint-small-join | 2.3 ms | 167.7 ms | 15.4 ms | 191.9 ms | 55.0 ms | 4.3 ms |
| union-constraint-large-join | 4.3 ms | 335.3 ms | 7.0 ms | 312.5 ms | 164.0 ms | 5.9 ms |
| union-constraint-filter-restrictive | 1.3 ms | 624.6 ms | 5.2 ms | 37.7 ms | ~~80.9 ms~~ wrong | 3.5 ms |
| multicolumn-join-small | 1.1 ms | 6.9 ms | 6.8 ms | 13.4 ms | 9.6 ms | 3.3 ms |
| multicolumn-join-large | 9.1 ms | 229.0 ms | 9.9 ms | 62.7 ms | 57.5 ms | 5.3 ms |
| group-by-count-object-high-multiplicity | 1.2 ms | 15.8 ms | 3.8 ms | 147.1 ms | 47.7 ms | 3.6 ms |
| group-by-count-object-low-multiplicity | 4.2 ms | 51.7 ms | 3.6 ms | 936.1 ms | 132.9 ms | 5.8 ms |
| group-by-count-object-wrong-sort-order | 3.9 ms | 229.8 ms | 7.4 ms | 203.3 ms | 53.1 ms | 5.5 ms |
| group-by-complex-aggregate | 7.4 ms | 399.4 ms | 8.8 ms | 217.5 ms | 319.2 ms | 6.8 ms |
| group-by-implicit-numeric-baseline | 1.3 ms | 13.5 ms | 2.5 ms | 54.6 ms | 24.8 ms | 3.0 ms |
| group-by-implicit-numeric-sum | 2.7 ms | 14.1 ms | 2.7 ms | 41.1 ms | 70.4 ms | 3.2 ms |
| group-by-implicit-numeric-min | 2.2 ms | 13.5 ms | 2.6 ms | 40.6 ms | 28.7 ms | 3.6 ms |
| group-by-implicit-numeric-max | 2.2 ms | 13.7 ms | 2.6 ms | 52.2 ms | 22.4 ms | 3.0 ms |
| group-by-implicit-numeric-avg | 2.4 ms | 14.0 ms | 2.8 ms | 28.2 ms | 33.7 ms | 5.7 ms |
| group-by-implicit-string-baseline | 0.9 ms | 7.7 ms | 2.1 ms | 393.0 ms | 10.6 ms | 2.8 ms |
| group-by-implicit-string-min | 1.8 ms | 51.8 ms | 2.4 ms | 57.8 ms | 103.9 ms | ~~2.9 ms~~ wrong |
| group-by-implicit-string-max | 1.8 ms | 49.8 ms | 2.4 ms | 48.6 ms | 95.3 ms | ~~2.9 ms~~ wrong |
| group-by-string-groupconcat | 32.0 ms | 159.3 ms | 100.5 ms | 119.8 ms | 200.6 ms | 21.2 ms |
| distinct-count-object-high-multiplicity | 2.4 ms | 13.9 ms | 3.1 ms | 24.9 ms | 29.3 ms | 4.6 ms |
| distinct-count-object-low-multiplicity | 3.4 ms | 17.3 ms | 3.6 ms | 63.1 ms | 24.5 ms | 3.8 ms |
| distinct-count-object-wrong-sort-order | 3.7 ms | 232.0 ms | 5.3 ms | 106.9 ms | 57.4 ms | 5.2 ms |
| transitive-path-plus | 1.1 ms | 4.1 ms | 3.2 ms | 21.4 ms | 14.4 ms | 5.3 ms |
| transitive-path-plus-fixed-subject | 1.2 ms | 2.0 ms | 2.9 ms | 6.8 ms | 8.1 ms | 5.1 ms |
| transitive-path-large-join-and-plus | 3.3 ms | 244.1 ms | 4.9 ms | 249.2 ms | 19.5 ms | 25.9 ms |
| transitive-path-small-join-and-plus | 3.0 ms | 239.3 ms | 4.5 ms | 213.0 ms | 14.0 ms | 23.0 ms |
| regex-3-contains | 2.4 ms | 14.5 ms | 23.0 ms | 111.7 ms | 51.9 ms | 3.8 ms |
| regex-3-fixed | 3.2 ms | 11.6 ms | 23.7 ms | 23.1 ms | 36.6 ms | 3.3 ms |
| regex-3 | 2.9 ms | 11.0 ms | 24.3 ms | 23.3 ms | 28.6 ms | 3.1 ms |
| regex-prefix-1 | 1.5 ms | 10.1 ms | ~~3.2 ms~~ wrong | 17.0 ms | 25.0 ms | 2.7 ms |
| regex-prefix-2 | 1.3 ms | 9.8 ms | ~~2.8 ms~~ wrong | 14.5 ms | 26.7 ms | 3.0 ms |
| regex-prefix-3 | 1.4 ms | 9.7 ms | ~~2.9 ms~~ wrong | 13.1 ms | 23.9 ms | 3.2 ms |
| strlen | 2.1 ms | 13.8 ms | 24.3 ms | 15.8 ms | 26.3 ms | 3.6 ms |
| strbefore | 1.8 ms | 12.9 ms | 25.6 ms | 31.8 ms | 36.7 ms | 3.6 ms |
| strafter | 1.8 ms | 12.3 ms | 24.9 ms | 23.1 ms | 29.5 ms | 3.1 ms |
| strstarts | 2.1 ms | 10.9 ms | 23.1 ms | 28.8 ms | 37.9 ms | 3.0 ms |
| strends | 1.5 ms | 9.9 ms | 22.5 ms | 20.9 ms | 28.1 ms | 3.1 ms |
| result-size-tiny | 1.1 ms | 1.3 ms | 2.7 ms | 7.7 ms | 5.4 ms | 2.1 ms |
| result-size-small | 1.7 ms | 5.5 ms | 10.5 ms | 22.0 ms | 17.9 ms | 4.1 ms |
| result-size-medium | 69.2 ms | 366.4 ms | 727.4 ms | 834.0 ms | 637.1 ms | 183.7 ms |
| result-size-large | 70.8 ms | 378.4 ms | 716.6 ms | 811.4 ms | 561.5 ms | 149.5 ms |
| result-size-xlarge | 67.4 ms | 376.1 ms | 697.7 ms | 902.9 ms | 588.9 ms | 152.7 ms |
| numeric-baseline | 4.3 ms | 17.2 ms | 3.6 ms | 64.5 ms | 23.0 ms | 5.2 ms |
| numeric-abs | 4.1 ms | 15.2 ms | 3.5 ms | 71.5 ms | 46.2 ms | 4.6 ms |
| numeric-ceil | 3.9 ms | 14.4 ms | 3.1 ms | 69.6 ms | 36.5 ms | 3.7 ms |
| numeric-floor | 3.6 ms | 14.6 ms | 2.9 ms | 67.6 ms | 35.8 ms | 3.8 ms |
| numeric-round | 3.3 ms | 14.2 ms | 2.8 ms | 66.8 ms | 35.8 ms | 3.1 ms |
| numeric-add | 3.9 ms | 16.8 ms | 2.7 ms | 83.8 ms | 48.1 ms | 3.3 ms |
| numeric-greater | 2.3 ms | 14.1 ms | ~~3.1 ms~~ wrong | 82.8 ms | 15.2 ms | ~~3.3 ms~~ wrong |
| filter-few-results | 1.1 ms | 276.9 ms | 3.1 ms | 51.1 ms | 36.5 ms | 3.2 ms |
| filter-many-results | 1.2 ms | 278.8 ms | 4.1 ms | 208.2 ms | 48.0 ms | 3.1 ms |
| filter-language-en | 1.7 ms | 53.7 ms | 2.3 ms | 57.3 ms | 28.4 ms | 2.4 ms |
| date-year | 3.2 ms | 30.2 ms | 3.5 ms | 181.6 ms | 111.2 ms | 3.2 ms |
| date-month | 3.2 ms | 28.1 ms | 3.5 ms | 163.7 ms | 76.1 ms | 3.1 ms |
| date-day | 3.5 ms | 28.5 ms | 3.3 ms | 158.3 ms | 124.2 ms | 3.1 ms |
| number-of-triples | 1.1 ms | 237.9 ms | 1.5 ms | 838.9 ms | 195.8 ms | 1.6 ms |
| number-of-subjects | 1.0 ms | 274.8 ms | 1.5 ms | 865.0 ms | 236.4 ms | 26.5 ms |
| number-of-predicates | 0.9 ms | 257.5 ms | 1.5 ms | 758.7 ms | 223.9 ms | 19.0 ms |
| number-of-objects | 0.9 ms | 321.2 ms | 1.4 ms | 3.42 s | 309.4 ms | 102.5 ms |
| number-of-literals | 1.0 ms | 1.20 s | 11.7 ms | 1.41 s | 229.2 ms | 11.0 ms |
| number-of-blank-nodes | 0.9 ms | 1.33 s | 2.0 ms | 702.0 ms | 148.5 ms | 5.5 ms |

</details>

Queries where engines disagree (row count, or the value of a one-row answer):

- union-constraint-filter-restrictive: graphdb differ (graphdb: ['181781']; majority: ['89'])
- group-by-implicit-string-min: maplib differ (maplib: ['trimotors flabbergasting birdhouse misfile houseboys rediscovered biasness cen; majority: ['aah disgusts resourcefully supines collinses bluebottles reorientation interca)
- group-by-implicit-string-max: maplib differ (maplib: ['comedones coverages phaeton skydives overtures']; majority: ['zymoplastic contuses reattachment irately tuber postbags metalling fearfully o)
- regex-prefix-1: qlever differ (qlever: ['669']; majority: ['0'])
- regex-prefix-2: qlever differ (qlever: ['259']; majority: ['0'])
- regex-prefix-3: qlever differ (qlever: ['54']; majority: ['0'])
- numeric-greater: qlever, maplib differ (qlever: ['53840'], maplib: ['53840']; majority: ['None'])

## rinf-0076 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 1.099 | 2.086 | 2.679 | 9.48 | 13.315 | 0.702 |
| answered | 102 | 101 | 98 | 102 | 101 | 99 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 1 | 3 |
| **geometric mean** | **3.0 ms** | **81.2 ms** | **10.4 ms** | **123.5 ms** | **71.6 ms** | **6.0 ms** |
| join | 2.7 ms | 57.6 ms | 14.6 ms | 83.3 ms | 43.9 ms | 5.6 ms |
| optional | 3.7 ms | 364.8 ms | 11.5 ms | 381.1 ms | 135.8 ms | 6.2 ms |
| minus | 4.1 ms | 218.4 ms | 11.1 ms | 215.6 ms | 60.1 ms | 5.1 ms |
| exists | 3.5 ms | 699.8 ms | 10.5 ms | 416.1 ms | 543.1 ms | 8.2 ms |
| union | 3.0 ms | 511.1 ms | 7.0 ms | 553.8 ms | 102.7 ms | 4.5 ms |
| group by / distinct | 2.7 ms | 15.9 ms | 4.1 ms | 50.1 ms | 36.3 ms | 4.1 ms |
| property path | 4.4 ms | 45.7 ms | 26.7 ms | 80.5 ms | 41.7 ms | 16.0 ms |
| regex / string | 3.9 ms | 59.6 ms | 39.3 ms | 78.6 ms | 109.7 ms | 3.9 ms |
| result size | 24.2 ms | 102.5 ms | 171.7 ms | 304.8 ms | 181.2 ms | 60.2 ms |
| numeric | 1.2 ms | 1.6 ms | 3.1 ms | 6.8 ms | 5.5 ms | 3.0 ms |
| filter / language | 1.5 ms | 530.3 ms | 7.2 ms | 151.1 ms | 76.5 ms | 2.5 ms |
| date | 0.9 ms | 1.3 ms | 1.6 ms | 8.2 ms | 5.0 ms | 1.8 ms |
| count | 0.8 ms | 769.6 ms | 1.4 ms | 1.02 s | 318.9 ms | 20.6 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 2.7 ms | 12.8 ms | 12.1 ms | 93.8 ms | 188.4 ms | 8.5 ms |
| join-2-large-small | 1.1 ms | 5.0 ms | 7.5 ms | 26.6 ms | 18.1 ms | 4.6 ms |
| join-2-large-large | 10.0 ms | 379.6 ms | 8.1 ms | 457.4 ms | 125.9 ms | 4.8 ms |
| join-2-largest-result | 4.3 ms | 380.4 ms | 6.4 ms | 385.9 ms | 76.1 ms | 6.0 ms |
| join-2-large-large-with-large-result | 4.2 ms | 376.1 ms | 6.5 ms | 367.4 ms | 68.7 ms | 6.1 ms |
| join-2-large-large-with-small-result | 3.0 ms | 112.3 ms | 5.7 ms | 101.8 ms | 32.2 ms | 3.4 ms |
| join-3-star-largest-sum-of-join-sizes | 8.9 ms | 599.6 ms | 10.3 ms | 359.3 ms | 127.0 ms | 8.3 ms |
| join-3-chain-largest-sum-of-join-sizes | 3.9 ms | 554.7 ms | 13.0 ms | 245.0 ms | 103.8 ms | 9.4 ms |
| join-xlarge-star-on-small-predicates | 1.3 ms | 11.4 ms | 114.8 ms | 13.3 ms | 16.9 ms | 11.4 ms |
| join-xlarge-chain-on-small-predicates | 1.2 ms | 3.2 ms | 1.46 s | 11.3 ms | 13.6 ms | 6.8 ms |
| optional-join-small-large | 1.3 ms | 5.9 ms | 8.7 ms | 45.7 ms | 13.4 ms | 4.1 ms |
| optional-join-large-small | 1.3 ms | 1.89 s | 15.8 ms | 4.57 s | 632.3 ms | 6.1 ms |
| optional-join-large-large | 7.5 ms | 1.87 s | 15.9 ms | 1.85 s | 596.1 ms | 5.8 ms |
| optional-join-2-large-large-with-large-result | 5.1 ms | 375.4 ms | 8.3 ms | 204.2 ms | 117.4 ms | 5.9 ms |
| optional-join-2-large-large-with-small-join-result-1 | 2.1 ms | 113.6 ms | 7.2 ms | 111.0 ms | 34.3 ms | 4.2 ms |
| optional-join-2-large-large-with-small-join-result-2 | 2.4 ms | 308.5 ms | 7.7 ms | 211.2 ms | 81.1 ms | 3.6 ms |
| optional-join-3-star-1 | 6.3 ms | 1.12 s | 13.9 ms | 669.6 ms | 356.6 ms | 7.7 ms |
| optional-join-3-star-2 | 6.0 ms | 461.6 ms | 11.0 ms | 368.4 ms | 158.1 ms | 8.3 ms |
| optional-join-3-chain-1 | 5.8 ms | 546.4 ms | 13.2 ms | 312.5 ms | 150.7 ms | 9.6 ms |
| optional-join-3-chain-2 | 7.3 ms | 542.2 ms | 19.4 ms | 453.8 ms | 152.6 ms | 11.1 ms |
| minus-join-small-large | 2.8 ms | 482.4 ms | 9.0 ms | 348.5 ms | 96.6 ms | 4.7 ms |
| minus-join-large-small | 1.1 ms | 113.6 ms | 16.8 ms | 293.7 ms | 118.8 ms | 5.9 ms |
| minus-join-large-large | 7.1 ms | 200.8 ms | 15.9 ms | 429.9 ms | 96.6 ms | 5.2 ms |
| minus-join-2-large-large-with-large-result | 4.6 ms | 410.3 ms | 11.3 ms | 385.9 ms | 67.5 ms | 4.6 ms |
| minus-join-2-large-large-with-small-join-result-1 | 2.2 ms | 44.7 ms | 4.9 ms | 65.6 ms | 18.7 ms | 3.1 ms |
| minus-join-2-large-large-with-small-join-result-2 | 3.4 ms | 26.9 ms | 5.8 ms | 59.0 ms | 19.7 ms | 3.6 ms |
| minus-join-3-star-1 | 5.4 ms | 478.1 ms | 11.9 ms | 204.4 ms | 70.7 ms | 6.8 ms |
| minus-join-3-star-2 | 6.3 ms | 369.5 ms | 11.1 ms | 173.0 ms | 50.8 ms | 5.7 ms |
| minus-join-3-chain-1 | 6.0 ms | 750.3 ms | 14.9 ms | 420.7 ms | 97.7 ms | 5.5 ms |
| minus-join-3-chain-2 | 7.5 ms | 343.9 ms | 18.3 ms | 221.5 ms | 63.9 ms | 8.1 ms |
| exists-join-small-large | 1.3 ms | 8.3 ms | 6.6 ms | 15.5 ms | 20.7 ms | 5.4 ms |
| exists-join-large-small | 1.1 ms | 1.83 s | 8.7 ms | 1.87 s | 1.61 s | 6.7 ms |
| exists-join-large-large | 6.8 ms | 1.79 s | 12.1 ms | 931.1 ms | 4.27 s | 9.3 ms |
| exists-join-2-large-large-with-large-result | 4.4 ms | 313.8 ms | 8.1 ms | 332.4 ms | 580.7 ms | 8.7 ms |
| exists-join-2-large-large-with-small-join-result-1 | 2.0 ms | 107.1 ms | 4.3 ms | 116.5 ms | 217.3 ms | 4.6 ms |
| exists-join-2-large-large-with-small-join-result-2 | 2.2 ms | 294.8 ms | 4.6 ms | 317.9 ms | 596.1 ms | 5.3 ms |
| exists-join-3-star-1 | 5.0 ms | 1.06 s | 23.1 ms | 1.45 s | 720.4 ms | 12.0 ms |
| exists-join-3-star-2 | 6.0 ms | 571.4 ms | 17.1 ms | 666.8 ms | 702.4 ms | 10.2 ms |
| exists-join-3-chain-1 | 5.8 ms | 476.5 ms | 14.0 ms | 623.3 ms | 690.9 ms | 12.4 ms |
| exists-join-3-chain-2 | 7.5 ms | timeout | 25.4 ms | 779.8 ms | 598.6 ms | 13.3 ms |
| union-no-constraint | 1.2 ms | 155.0 ms | 3.2 ms | 332.3 ms | 124.8 ms | 4.4 ms |
| union-constraint-from-star | 6.7 ms | 455.8 ms | 9.0 ms | 2.45 s | 186.3 ms | 5.9 ms |
| union-constraint-small-join | 2.3 ms | 464.9 ms | 7.4 ms | 115.5 ms | 22.4 ms | 4.5 ms |
| union-constraint-large-join | 5.6 ms | 564.6 ms | 8.9 ms | 2.59 s | 213.4 ms | 5.4 ms |
| union-constraint-filter-restrictive | 2.3 ms | 1.88 s | 9.1 ms | 213.8 ms | ~~200.6 ms~~ wrong | 3.1 ms |
| multicolumn-join-small | 1.1 ms | 7.1 ms | 5.7 ms | 11.5 ms | 11.6 ms | 2.8 ms |
| multicolumn-join-large | 1.9 ms | 38.4 ms | 4.3 ms | 44.2 ms | 20.5 ms | 2.4 ms |
| group-by-count-object-high-multiplicity | 0.9 ms | 8.1 ms | 2.5 ms | 98.5 ms | 42.3 ms | 2.3 ms |
| group-by-count-object-low-multiplicity | 3.2 ms | 65.9 ms | 4.4 ms | 423.9 ms | 113.8 ms | 4.0 ms |
| group-by-count-object-wrong-sort-order | 3.8 ms | 146.3 ms | 7.6 ms | 137.1 ms | 87.1 ms | 16.7 ms |
| group-by-complex-aggregate | 11.7 ms | 431.5 ms | 10.8 ms | 202.9 ms | 172.8 ms | 18.0 ms |
| group-by-implicit-numeric-baseline | 1.0 ms | 1.8 ms | 2.5 ms | 6.4 ms | 7.0 ms | 2.5 ms |
| group-by-implicit-numeric-sum | 0.9 ms | 1.2 ms | 2.6 ms | 8.2 ms | 12.7 ms | 2.1 ms |
| group-by-implicit-numeric-min | 0.8 ms | 1.2 ms | 2.4 ms | 5.2 ms | 8.2 ms | 1.8 ms |
| group-by-implicit-numeric-max | 0.9 ms | 1.2 ms | 2.4 ms | 6.7 ms | 8.0 ms | 1.8 ms |
| group-by-implicit-numeric-avg | 1.1 ms | 1.1 ms | 2.5 ms | 6.5 ms | 13.3 ms | 1.9 ms |
| group-by-implicit-string-baseline | 0.8 ms | 15.4 ms | 1.7 ms | 625.0 ms | 19.9 ms | 2.3 ms |
| group-by-implicit-string-min | 17.1 ms | 60.0 ms | ~~2.2 ms~~ wrong | 102.5 ms | 136.4 ms | ~~2.3 ms~~ wrong |
| group-by-implicit-string-max | 18.3 ms | 58.5 ms | 2.2 ms | 105.1 ms | 104.5 ms | 2.3 ms |
| group-by-string-groupconcat | 38.6 ms | 100.4 ms | 134.6 ms | 174.6 ms | 178.1 ms | 20.9 ms |
| distinct-count-object-high-multiplicity | 1.8 ms | 8.0 ms | 2.3 ms | 14.4 ms | 19.3 ms | 2.9 ms |
| distinct-count-object-low-multiplicity | 1.9 ms | 23.7 ms | 2.7 ms | 88.0 ms | 30.5 ms | 3.3 ms |
| distinct-count-object-wrong-sort-order | 3.6 ms | 147.1 ms | 6.0 ms | 77.3 ms | 54.4 ms | 15.6 ms |
| transitive-path-plus | 9.8 ms | 127.0 ms | 96.1 ms | 325.3 ms | 99.7 ms | 18.2 ms |
| transitive-path-plus-fixed-subject | 1.1 ms | 1.7 ms | 2.2 ms | 7.7 ms | 8.8 ms | 8.2 ms |
| transitive-path-large-join-and-plus | 6.3 ms | 157.9 ms | 53.3 ms | 161.8 ms | 69.2 ms | 27.4 ms |
| transitive-path-small-join-and-plus | 5.7 ms | 126.6 ms | 44.6 ms | 103.9 ms | 49.5 ms | ~~22.6 ms~~ wrong |
| regex-3-contains | 2.9 ms | 63.5 ms | 111.2 ms | 69.2 ms | 116.2 ms | 3.8 ms |
| regex-3-fixed | 2.7 ms | 56.4 ms | 116.7 ms | 91.9 ms | 114.4 ms | 3.3 ms |
| regex-3 | 3.4 ms | 55.7 ms | 116.3 ms | 72.7 ms | 105.1 ms | 3.8 ms |
| regex-prefix-1 | 2.4 ms | 58.0 ms | 2.5 ms | 78.9 ms | 99.0 ms | 3.1 ms |
| regex-prefix-2 | 2.1 ms | 60.1 ms | 2.1 ms | 67.5 ms | 94.9 ms | 2.8 ms |
| regex-prefix-3 | 2.0 ms | 60.4 ms | 2.1 ms | 68.0 ms | 97.2 ms | 2.7 ms |
| strlen | 6.4 ms | 61.9 ms | 111.5 ms | 71.1 ms | 102.2 ms | 2.7 ms |
| strbefore | 6.6 ms | 62.0 ms | 123.4 ms | 93.0 ms | 129.6 ms | 11.2 ms |
| strafter | 6.5 ms | 62.9 ms | 125.3 ms | 82.1 ms | 115.4 ms | 10.8 ms |
| strstarts | 6.4 ms | 57.5 ms | 111.4 ms | 90.7 ms | 121.2 ms | 3.2 ms |
| strends | 6.0 ms | 57.5 ms | 110.2 ms | 86.0 ms | 117.5 ms | 2.9 ms |
| result-size-tiny | 1.0 ms | 1.4 ms | 2.4 ms | 7.3 ms | 5.6 ms | 1.8 ms |
| result-size-small | 1.4 ms | 5.1 ms | 8.5 ms | 22.0 ms | 12.1 ms | 3.0 ms |
| result-size-medium | 59.5 ms | 393.5 ms | 635.1 ms | 836.5 ms | 415.7 ms | 184.6 ms |
| result-size-large | 313.5 ms | 2.03 s | 3.34 s | 4.56 s | 2.63 s | 945.8 ms |
| result-size-xlarge | 317.9 ms | 2.04 s | 3.41 s | 4.27 s | 2.64 s | 844.0 ms |
| numeric-baseline | 2.0 ms | 2.5 ms | 3.8 ms | 8.0 ms | 6.6 ms | 3.8 ms |
| numeric-abs | 1.9 ms | 2.4 ms | 3.5 ms | 9.5 ms | 8.0 ms | 5.4 ms |
| numeric-ceil | 1.3 ms | 1.5 ms | 3.0 ms | 6.5 ms | 4.9 ms | 2.3 ms |
| numeric-floor | 1.1 ms | 1.4 ms | 3.0 ms | 6.3 ms | 4.4 ms | 2.4 ms |
| numeric-round | 0.9 ms | 1.3 ms | 2.8 ms | 5.7 ms | 4.4 ms | 3.3 ms |
| numeric-add | 1.0 ms | 1.3 ms | 2.6 ms | 5.8 ms | 6.3 ms | 1.9 ms |
| numeric-greater | 0.9 ms | 1.2 ms | ~~2.6 ms~~ wrong | 6.6 ms | 4.4 ms | ~~1.8 ms~~ wrong |
| filter-few-results | 0.9 ms | 1.50 s | 6.5 ms | 43.0 ms | 111.9 ms | 2.4 ms |
| filter-many-results | 0.9 ms | 1.54 s | 21.9 ms | 757.3 ms | 98.9 ms | 2.4 ms |
| filter-language-en | 4.1 ms | 64.6 ms | 2.6 ms | 105.9 ms | 40.4 ms | 2.7 ms |
| date-year | 0.9 ms | 1.7 ms | 1.7 ms | 11.1 ms | 6.8 ms | 1.8 ms |
| date-month | 0.8 ms | 1.1 ms | 1.6 ms | 7.3 ms | 4.5 ms | 1.7 ms |
| date-day | 0.8 ms | 1.1 ms | 1.6 ms | 6.7 ms | 4.0 ms | 1.8 ms |
| number-of-triples | 0.8 ms | 363.9 ms | 1.3 ms | 688.1 ms | 297.0 ms | 1.4 ms |
| number-of-subjects | 0.8 ms | 463.0 ms | 1.3 ms | 811.3 ms | 388.9 ms | 39.7 ms |
| number-of-predicates | 0.8 ms | 398.4 ms | 1.3 ms | 378.6 ms | 319.2 ms | 29.9 ms |
| number-of-objects | 0.8 ms | 527.8 ms | ~~1.3 ms~~ wrong | 2.07 s | 351.1 ms | 248.1 ms |
| number-of-literals | 0.8 ms | 2.69 s | ~~5.6 ms~~ wrong | 1.91 s | 286.9 ms | 19.8 ms |
| number-of-blank-nodes | 0.8 ms | 2.18 s | 1.9 ms | 1.35 s | 283.2 ms | 9.4 ms |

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
