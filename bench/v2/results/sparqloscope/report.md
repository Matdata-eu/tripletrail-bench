# Sparqloscope results

One cold run per query after an engine restart (QLever's cache cleared before each query), at the client, HTTP included. Failed and timed-out queries count as 2 x the timeout in the geometric means, as on the QLever evaluation site. A query whose answer (row count, or the value of a one-row answer) differs from the majority is wrong: it is left out of that engine's geometric means, counted in the wrong row, marked in the per-query table and listed in the last section. The majority is at least two engines, and more than half of those that answered.

## bsbm-2785 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 0.564 | 3.023 | 1.973 | 4.765 | 10.816 | 0.37 |
| answered | 102 | 101 | 98 | 102 | 101 | 99 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 1 | 3 |
| **geometric mean** | **3.1 ms** | **57.0 ms** | **5.8 ms** | **86.7 ms** | **54.8 ms** | **4.2 ms** |
| join | 3.0 ms | 40.5 ms | 7.0 ms | 77.4 ms | 38.1 ms | 4.0 ms |
| optional | 4.7 ms | 138.6 ms | 7.6 ms | 176.4 ms | 76.7 ms | 4.1 ms |
| minus | 4.8 ms | 72.9 ms | 5.8 ms | 76.6 ms | 33.6 ms | 3.1 ms |
| exists | 4.6 ms | 305.1 ms | 6.4 ms | 108.0 ms | 139.7 ms | 5.7 ms |
| union | 4.9 ms | 212.5 ms | 5.6 ms | 235.2 ms | 95.7 ms | 3.6 ms |
| group by / distinct | 3.6 ms | 32.4 ms | 3.6 ms | 70.2 ms | 52.2 ms | 3.3 ms |
| property path | 1.6 ms | 20.4 ms | 3.3 ms | 52.3 ms | 11.9 ms | 9.5 ms |
| regex / string | 1.5 ms | 10.1 ms | 16.2 ms | 21.0 ms | 28.3 ms | 2.5 ms |
| result size | 12.6 ms | 45.3 ms | 78.0 ms | 151.6 ms | 96.0 ms | 26.4 ms |
| numeric | 2.7 ms | 14.0 ms | 2.6 ms | 27.2 ms | 31.3 ms | 2.7 ms |
| filter / language | 1.0 ms | 148.9 ms | 2.5 ms | 46.0 ms | 42.8 ms | 2.2 ms |
| date | 2.6 ms | 25.8 ms | 2.9 ms | 147.1 ms | 74.5 ms | 2.3 ms |
| count | 0.8 ms | 419.9 ms | 1.8 ms | 1.05 s | 265.0 ms | 10.4 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 3.2 ms | 7.4 ms | 9.0 ms | 89.4 ms | 174.3 ms | 8.1 ms |
| join-2-large-small | 1.2 ms | 2.9 ms | 5.5 ms | 18.6 ms | 15.9 ms | 3.9 ms |
| join-2-large-large | 6.6 ms | 372.1 ms | 7.6 ms | 526.0 ms | 156.9 ms | 4.1 ms |
| join-2-largest-result | 2.7 ms | 159.7 ms | 4.6 ms | 255.6 ms | 56.7 ms | 4.4 ms |
| join-2-large-large-with-large-result | 2.7 ms | 155.9 ms | 4.5 ms | 239.0 ms | 48.3 ms | 4.3 ms |
| join-2-large-large-with-small-result | 2.4 ms | 75.3 ms | 7.6 ms | 91.7 ms | 40.8 ms | 2.6 ms |
| join-3-star-largest-sum-of-join-sizes | 4.2 ms | 454.8 ms | 8.2 ms | 473.5 ms | 94.6 ms | 6.0 ms |
| join-3-chain-largest-sum-of-join-sizes | 3.0 ms | 274.1 ms | 7.2 ms | 154.1 ms | 55.7 ms | 4.3 ms |
| join-xlarge-star-on-small-predicates | 1.4 ms | 4.5 ms | 10.0 ms | 9.7 ms | 8.3 ms | 5.2 ms |
| join-xlarge-chain-on-small-predicates | 1.4 ms | 1.8 ms | 9.0 ms | 7.9 ms | 8.8 ms | 2.1 ms |
| optional-join-small-large | 2.1 ms | 2.7 ms | 7.3 ms | 35.9 ms | 17.1 ms | 3.1 ms |
| optional-join-large-small | 2.0 ms | 278.7 ms | 7.0 ms | 1.01 s | 189.9 ms | 3.3 ms |
| optional-join-large-large | 8.9 ms | 314.6 ms | 6.7 ms | 273.0 ms | 129.7 ms | 3.8 ms |
| optional-join-2-large-large-with-large-result | 4.1 ms | 166.0 ms | 4.8 ms | 129.8 ms | 95.9 ms | 4.6 ms |
| optional-join-2-large-large-with-small-join-result-1 | 3.5 ms | 75.0 ms | 8.9 ms | 70.1 ms | 29.3 ms | 2.9 ms |
| optional-join-2-large-large-with-small-join-result-2 | 4.5 ms | 70.1 ms | 9.2 ms | 62.5 ms | 27.1 ms | 2.6 ms |
| optional-join-3-star-1 | 12.9 ms | 588.6 ms | 10.9 ms | 367.2 ms | 166.2 ms | 6.2 ms |
| optional-join-3-star-2 | 9.3 ms | 255.4 ms | 7.9 ms | 370.7 ms | 151.6 ms | 7.6 ms |
| optional-join-3-chain-1 | 5.2 ms | 289.5 ms | 7.7 ms | 181.4 ms | 95.4 ms | 4.4 ms |
| optional-join-3-chain-2 | 3.5 ms | 288.2 ms | 7.7 ms | 210.7 ms | 91.2 ms | 4.7 ms |
| minus-join-small-large | 2.6 ms | 58.1 ms | 4.4 ms | 56.9 ms | 34.4 ms | 2.6 ms |
| minus-join-large-small | 2.5 ms | 20.5 ms | 5.7 ms | 52.9 ms | 36.8 ms | 3.1 ms |
| minus-join-large-large | 8.2 ms | 89.7 ms | 5.6 ms | 101.6 ms | 31.2 ms | 3.1 ms |
| minus-join-2-large-large-with-large-result | 3.8 ms | 58.6 ms | 3.6 ms | 59.9 ms | 22.4 ms | 2.3 ms |
| minus-join-2-large-large-with-small-join-result-1 | 3.4 ms | 14.2 ms | 5.5 ms | 28.4 ms | 15.8 ms | 2.1 ms |
| minus-join-2-large-large-with-small-join-result-2 | 3.8 ms | 12.2 ms | 5.5 ms | 27.6 ms | 11.3 ms | 2.2 ms |
| minus-join-3-star-1 | 12.5 ms | 369.2 ms | 9.2 ms | 195.1 ms | 72.2 ms | 4.6 ms |
| minus-join-3-star-2 | 10.4 ms | 200.5 ms | 7.1 ms | 135.5 ms | 64.9 ms | 5.0 ms |
| minus-join-3-chain-1 | 5.5 ms | 203.9 ms | 6.3 ms | 121.7 ms | 42.8 ms | 3.8 ms |
| minus-join-3-chain-2 | 3.7 ms | 256.0 ms | 6.3 ms | 150.3 ms | 57.4 ms | 3.3 ms |
| exists-join-small-large | 2.6 ms | 3.6 ms | 4.2 ms | 15.6 ms | 17.6 ms | 3.8 ms |
| exists-join-large-small | 2.5 ms | 274.3 ms | 5.5 ms | 167.0 ms | 308.7 ms | 4.3 ms |
| exists-join-large-large | 7.2 ms | 308.3 ms | 7.1 ms | 157.2 ms | 266.3 ms | 6.2 ms |
| exists-join-2-large-large-with-large-result | 4.2 ms | 149.2 ms | 4.1 ms | 100.4 ms | 155.9 ms | 7.8 ms |
| exists-join-2-large-large-with-small-join-result-1 | 3.4 ms | 74.5 ms | 5.3 ms | 38.5 ms | 58.3 ms | 4.5 ms |
| exists-join-2-large-large-with-small-join-result-2 | 4.0 ms | 70.5 ms | 5.1 ms | 39.6 ms | 73.2 ms | 3.7 ms |
| exists-join-3-star-1 | 9.8 ms | 555.9 ms | 10.0 ms | 275.5 ms | 252.7 ms | 7.3 ms |
| exists-join-3-star-2 | 8.9 ms | 527.3 ms | 9.5 ms | 245.6 ms | 292.4 ms | 8.0 ms |
| exists-join-3-chain-1 | 5.0 ms | 277.5 ms | 7.9 ms | 151.4 ms | 184.0 ms | 6.5 ms |
| exists-join-3-chain-2 | 3.7 ms | timeout | 8.4 ms | 337.6 ms | 216.3 ms | 7.0 ms |
| union-no-constraint | 2.1 ms | 42.3 ms | 2.6 ms | 94.8 ms | 53.5 ms | 3.2 ms |
| union-constraint-from-star | 8.9 ms | 330.4 ms | 5.6 ms | 740.8 ms | 192.6 ms | 4.6 ms |
| union-constraint-small-join | 4.6 ms | 154.5 ms | 13.7 ms | 173.4 ms | 52.2 ms | 3.4 ms |
| union-constraint-large-join | 13.4 ms | 318.6 ms | 6.1 ms | 777.0 ms | 156.0 ms | 4.9 ms |
| union-constraint-filter-restrictive | 2.3 ms | 630.9 ms | 4.5 ms | 76.1 ms | ~~112.0 ms~~ wrong | 2.6 ms |
| multicolumn-join-small | 2.3 ms | 6.2 ms | 5.3 ms | 11.8 ms | 9.3 ms | 2.4 ms |
| multicolumn-join-large | 20.2 ms | 209.8 ms | 8.1 ms | 144.9 ms | 53.5 ms | 3.7 ms |
| group-by-count-object-high-multiplicity | 2.4 ms | 14.4 ms | 3.0 ms | 177.0 ms | 46.5 ms | 2.3 ms |
| group-by-count-object-low-multiplicity | 7.8 ms | 45.3 ms | 3.2 ms | 842.3 ms | 135.6 ms | 4.0 ms |
| group-by-count-object-wrong-sort-order | 8.5 ms | 202.9 ms | 6.6 ms | 189.8 ms | 49.4 ms | 4.0 ms |
| group-by-complex-aggregate | 12.1 ms | 373.0 ms | 7.9 ms | 205.7 ms | 261.2 ms | 5.1 ms |
| group-by-implicit-numeric-baseline | 1.7 ms | 12.1 ms | 2.3 ms | 19.0 ms | 31.7 ms | 2.5 ms |
| group-by-implicit-numeric-sum | 4.3 ms | 12.5 ms | 2.6 ms | 21.5 ms | 90.4 ms | 2.3 ms |
| group-by-implicit-numeric-min | 3.3 ms | 12.2 ms | 2.3 ms | 21.5 ms | 30.7 ms | 2.3 ms |
| group-by-implicit-numeric-max | 2.5 ms | 12.5 ms | 2.3 ms | 19.1 ms | 32.6 ms | 2.3 ms |
| group-by-implicit-numeric-avg | 3.0 ms | 13.0 ms | 2.4 ms | 23.2 ms | 36.6 ms | 2.7 ms |
| group-by-implicit-string-baseline | 1.1 ms | 6.9 ms | 1.8 ms | 277.3 ms | 10.9 ms | 2.0 ms |
| group-by-implicit-string-min | 1.9 ms | 49.3 ms | 2.0 ms | 56.5 ms | 86.1 ms | ~~2.0 ms~~ wrong |
| group-by-implicit-string-max | 2.1 ms | 46.7 ms | 2.1 ms | 44.7 ms | 77.2 ms | ~~2.0 ms~~ wrong |
| group-by-string-groupconcat | 30.3 ms | 149.6 ms | 75.1 ms | 130.2 ms | 149.4 ms | 16.8 ms |
| distinct-count-object-high-multiplicity | 2.5 ms | 12.7 ms | 2.6 ms | 22.7 ms | 26.8 ms | 3.6 ms |
| distinct-count-object-low-multiplicity | 1.8 ms | 15.7 ms | 3.1 ms | 71.1 ms | 23.0 ms | 2.9 ms |
| distinct-count-object-wrong-sort-order | 4.4 ms | 205.3 ms | 4.7 ms | 105.5 ms | 53.3 ms | 4.1 ms |
| transitive-path-plus | 0.9 ms | 2.9 ms | 2.7 ms | 22.6 ms | 13.0 ms | 3.9 ms |
| transitive-path-plus-fixed-subject | 0.9 ms | 1.1 ms | 2.6 ms | 6.8 ms | 6.4 ms | 3.5 ms |
| transitive-path-large-join-and-plus | 2.6 ms | 232.6 ms | 4.2 ms | 244.8 ms | 19.6 ms | 26.0 ms |
| transitive-path-small-join-and-plus | 3.0 ms | 233.8 ms | 4.0 ms | 197.8 ms | 12.2 ms | 23.2 ms |
| regex-3-contains | 2.2 ms | 14.4 ms | 16.3 ms | 81.1 ms | 35.2 ms | 3.5 ms |
| regex-3-fixed | 2.0 ms | 15.3 ms | 16.4 ms | 22.4 ms | 40.1 ms | 3.0 ms |
| regex-3 | 2.1 ms | 10.7 ms | 16.5 ms | 20.0 ms | 29.0 ms | 2.7 ms |
| regex-prefix-1 | 1.0 ms | 9.4 ms | ~~2.5 ms~~ wrong | 16.4 ms | 21.9 ms | 2.3 ms |
| regex-prefix-2 | 1.1 ms | 9.2 ms | ~~2.4 ms~~ wrong | 15.0 ms | 25.4 ms | 2.1 ms |
| regex-prefix-3 | 1.1 ms | 9.0 ms | ~~2.4 ms~~ wrong | 14.2 ms | 19.9 ms | 2.1 ms |
| strlen | 1.3 ms | 8.8 ms | 15.2 ms | 12.9 ms | 26.2 ms | 2.3 ms |
| strbefore | 1.5 ms | 9.3 ms | 17.1 ms | 20.8 ms | 37.5 ms | 2.6 ms |
| strafter | 1.5 ms | 9.6 ms | 16.7 ms | 21.3 ms | 29.2 ms | 2.5 ms |
| strstarts | 1.6 ms | 9.1 ms | 15.9 ms | 24.5 ms | 32.4 ms | 2.2 ms |
| strends | 1.4 ms | 8.7 ms | 15.3 ms | 20.2 ms | 22.2 ms | 2.1 ms |
| result-size-tiny | 0.9 ms | 0.9 ms | 2.2 ms | 6.9 ms | 4.6 ms | 1.8 ms |
| result-size-small | 1.5 ms | 4.9 ms | 8.1 ms | 21.1 ms | 15.2 ms | 3.3 ms |
| result-size-medium | 60.8 ms | 344.1 ms | 558.9 ms | 840.8 ms | 554.1 ms | 158.6 ms |
| result-size-large | 61.2 ms | 350.4 ms | 549.3 ms | 812.5 ms | 460.1 ms | 126.1 ms |
| result-size-xlarge | 61.2 ms | 346.8 ms | 541.0 ms | 805.9 ms | 457.2 ms | 110.1 ms |
| numeric-baseline | 3.4 ms | 15.3 ms | 3.1 ms | 25.2 ms | 23.0 ms | 3.8 ms |
| numeric-abs | 3.4 ms | 13.9 ms | 2.8 ms | 30.0 ms | 41.8 ms | 3.3 ms |
| numeric-ceil | 2.7 ms | 13.5 ms | 2.5 ms | 23.1 ms | 33.0 ms | 2.4 ms |
| numeric-floor | 2.4 ms | 13.7 ms | 2.4 ms | 21.7 ms | 36.8 ms | 2.3 ms |
| numeric-round | 2.5 ms | 13.5 ms | 2.4 ms | 22.5 ms | 32.7 ms | 2.4 ms |
| numeric-add | 3.2 ms | 14.9 ms | 2.3 ms | 33.2 ms | 56.3 ms | 2.5 ms |
| numeric-greater | 1.6 ms | 13.2 ms | ~~2.6 ms~~ wrong | 38.6 ms | 13.8 ms | ~~2.5 ms~~ wrong |
| filter-few-results | 0.9 ms | 259.3 ms | 2.6 ms | 20.1 ms | 53.5 ms | 2.3 ms |
| filter-many-results | 0.9 ms | 260.2 ms | 3.4 ms | 124.3 ms | 41.7 ms | 2.4 ms |
| filter-language-en | 1.3 ms | 49.0 ms | 1.8 ms | 38.9 ms | 35.0 ms | 1.9 ms |
| date-year | 3.0 ms | 26.7 ms | 3.0 ms | 136.1 ms | 88.6 ms | 2.3 ms |
| date-month | 2.5 ms | 25.2 ms | 2.9 ms | 155.8 ms | 68.2 ms | 2.3 ms |
| date-day | 2.5 ms | 25.6 ms | 2.8 ms | 150.0 ms | 68.3 ms | 2.3 ms |
| number-of-triples | 0.8 ms | 220.3 ms | 1.2 ms | 835.8 ms | 465.9 ms | 1.3 ms |
| number-of-subjects | 0.7 ms | 252.9 ms | 1.1 ms | 858.7 ms | 548.1 ms | 19.3 ms |
| number-of-predicates | 0.7 ms | 237.9 ms | 1.1 ms | 731.6 ms | 214.8 ms | 13.7 ms |
| number-of-objects | 0.8 ms | 287.6 ms | 1.2 ms | 2.78 s | 200.6 ms | 87.4 ms |
| number-of-literals | 0.8 ms | 1.14 s | 9.4 ms | 1.36 s | 219.1 ms | 9.6 ms |
| number-of-blank-nodes | 0.8 ms | 1.26 s | 1.9 ms | 657.8 ms | 143.8 ms | 4.5 ms |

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
