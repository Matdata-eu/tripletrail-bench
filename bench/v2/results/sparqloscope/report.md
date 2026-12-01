# Sparqloscope results

One cold run per query after an engine restart (QLever's cache cleared before each query), at the client, HTTP included. Failed and timed-out queries count as 2 x the timeout in the geometric means, as on the QLever evaluation site. A query whose answer (row count, or the value of a one-row answer) differs from the majority is wrong: it is left out of that engine's geometric means, counted in the wrong row, marked in the per-query table and listed in the last section. The majority is at least two engines, and more than half of those that answered.

## bsbm-2785 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 0.612 | 1.904 | 2.491 | 6.018 | 13.743 | 0.49 |
| answered | 102 | 101 | 98 | 102 | 101 | 99 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 1 | 3 |
| **geometric mean** | **5.6 ms** | **80.8 ms** | **14.5 ms** | **117.8 ms** | **78.8 ms** | **11.2 ms** |
| join | 6.2 ms | 58.1 ms | 19.6 ms | 103.9 ms | 57.0 ms | 10.8 ms |
| optional | 6.8 ms | 172.8 ms | 22.9 ms | 235.2 ms | 103.5 ms | 12.6 ms |
| minus | 6.4 ms | 106.5 ms | 17.8 ms | 91.7 ms | 56.9 ms | 9.0 ms |
| exists | 6.1 ms | 399.3 ms | 17.9 ms | 145.2 ms | 188.5 ms | 15.2 ms |
| union | 6.5 ms | 282.5 ms | 15.1 ms | 309.4 ms | 113.6 ms | 6.9 ms |
| group by / distinct | 7.5 ms | 48.0 ms | 9.3 ms | 90.0 ms | 64.2 ms | 8.8 ms |
| property path | 4.4 ms | 36.3 ms | 8.9 ms | 69.3 ms | 17.0 ms | 27.3 ms |
| regex / string | 4.2 ms | 11.4 ms | 34.6 ms | 29.9 ms | 40.3 ms | 7.8 ms |
| result size | 25.6 ms | 70.1 ms | 142.9 ms | 162.2 ms | 142.4 ms | 52.6 ms |
| numeric | 4.8 ms | 31.3 ms | 5.6 ms | 66.9 ms | 51.6 ms | 6.7 ms |
| filter / language | 1.9 ms | 194.6 ms | 5.7 ms | 100.2 ms | 62.3 ms | 5.1 ms |
| date | 6.1 ms | 41.9 ms | 4.5 ms | 170.0 ms | 103.1 ms | 6.0 ms |
| count | 1.1 ms | 520.8 ms | 2.7 ms | 1.11 s | 486.7 ms | 21.8 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 5.4 ms | 19.1 ms | 25.2 ms | 92.9 ms | 206.1 ms | 16.1 ms |
| join-2-large-small | 3.0 ms | 7.8 ms | 15.7 ms | 39.3 ms | 43.6 ms | 11.0 ms |
| join-2-large-large | 14.6 ms | 459.8 ms | 22.4 ms | 660.7 ms | 173.9 ms | 12.4 ms |
| join-2-largest-result | 7.9 ms | 192.2 ms | 13.6 ms | 305.6 ms | 52.9 ms | 13.2 ms |
| join-2-large-large-with-large-result | 8.4 ms | 186.5 ms | 13.4 ms | 307.5 ms | 58.7 ms | 11.3 ms |
| join-2-large-large-with-small-result | 5.6 ms | 88.9 ms | 23.5 ms | 129.7 ms | 66.2 ms | 9.5 ms |
| join-3-star-largest-sum-of-join-sizes | 13.4 ms | 547.2 ms | 23.5 ms | 533.1 ms | 113.9 ms | 18.5 ms |
| join-3-chain-largest-sum-of-join-sizes | 6.8 ms | 319.6 ms | 21.9 ms | 184.8 ms | 85.7 ms | 13.3 ms |
| join-xlarge-star-on-small-predicates | 2.6 ms | 6.3 ms | 28.5 ms | 21.4 ms | 17.9 ms | 16.8 ms |
| join-xlarge-chain-on-small-predicates | 2.7 ms | 3.0 ms | 27.3 ms | 11.7 ms | 16.9 ms | 6.6 ms |
| optional-join-small-large | 3.0 ms | 4.4 ms | 20.4 ms | 83.5 ms | 31.4 ms | 8.9 ms |
| optional-join-large-small | 2.9 ms | 334.2 ms | 19.9 ms | 1.32 s | 207.2 ms | 9.7 ms |
| optional-join-large-large | 13.4 ms | 384.6 ms | 20.8 ms | 324.5 ms | 128.6 ms | 11.3 ms |
| optional-join-2-large-large-with-large-result | 5.7 ms | 201.4 ms | 14.4 ms | 169.9 ms | 116.8 ms | 14.3 ms |
| optional-join-2-large-large-with-small-join-result-1 | 4.7 ms | 93.0 ms | 26.9 ms | 96.0 ms | 49.0 ms | 9.4 ms |
| optional-join-2-large-large-with-small-join-result-2 | 5.1 ms | 86.8 ms | 28.4 ms | 67.0 ms | 56.7 ms | 10.4 ms |
| optional-join-3-star-1 | 18.9 ms | 692.8 ms | 32.3 ms | 435.2 ms | 202.6 ms | 22.4 ms |
| optional-join-3-star-2 | 12.6 ms | 305.7 ms | 24.9 ms | 483.8 ms | 190.7 ms | 20.9 ms |
| optional-join-3-chain-1 | 12.3 ms | 370.4 ms | 23.2 ms | 237.4 ms | 128.7 ms | 12.5 ms |
| optional-join-3-chain-2 | 4.6 ms | 332.1 ms | 23.0 ms | 266.1 ms | 104.2 ms | 12.8 ms |
| minus-join-small-large | 3.0 ms | 60.1 ms | 13.3 ms | 80.8 ms | 63.9 ms | 6.7 ms |
| minus-join-large-small | 2.9 ms | 27.0 ms | 16.4 ms | 57.8 ms | 58.6 ms | 8.3 ms |
| minus-join-large-large | 9.9 ms | 121.3 ms | 17.1 ms | 116.1 ms | 61.3 ms | 8.9 ms |
| minus-join-2-large-large-with-large-result | 4.7 ms | 69.2 ms | 12.3 ms | 59.4 ms | 25.7 ms | 6.2 ms |
| minus-join-2-large-large-with-small-join-result-1 | 4.7 ms | 49.1 ms | 15.9 ms | 40.5 ms | 34.0 ms | 6.6 ms |
| minus-join-2-large-large-with-small-join-result-2 | 4.4 ms | 31.4 ms | 16.1 ms | 28.2 ms | 29.1 ms | 8.2 ms |
| minus-join-3-star-1 | 17.4 ms | 469.7 ms | 27.8 ms | 236.4 ms | 103.9 ms | 13.4 ms |
| minus-join-3-star-2 | 12.3 ms | 275.2 ms | 22.3 ms | 173.4 ms | 104.9 ms | 15.0 ms |
| minus-join-3-chain-1 | 10.6 ms | 232.2 ms | 19.3 ms | 149.4 ms | 77.4 ms | 10.4 ms |
| minus-join-3-chain-2 | 5.8 ms | 299.0 ms | 23.5 ms | 187.0 ms | 72.5 ms | 9.9 ms |
| exists-join-small-large | 3.0 ms | 9.3 ms | 10.8 ms | 37.1 ms | 45.2 ms | 10.6 ms |
| exists-join-large-small | 3.0 ms | 340.5 ms | 13.5 ms | 204.1 ms | 348.8 ms | 12.4 ms |
| exists-join-large-large | 12.1 ms | 404.1 ms | 21.7 ms | 202.0 ms | 337.4 ms | 18.1 ms |
| exists-join-2-large-large-with-large-result | 4.7 ms | 206.7 ms | 12.0 ms | 107.8 ms | 172.9 ms | 22.6 ms |
| exists-join-2-large-large-with-small-join-result-1 | 4.7 ms | 92.8 ms | 15.4 ms | 68.1 ms | 93.2 ms | 13.5 ms |
| exists-join-2-large-large-with-small-join-result-2 | 4.3 ms | 83.7 ms | 15.0 ms | 45.2 ms | 109.9 ms | 10.0 ms |
| exists-join-3-star-1 | 12.8 ms | 654.1 ms | 29.6 ms | 338.7 ms | 312.5 ms | 18.7 ms |
| exists-join-3-star-2 | 13.6 ms | 648.5 ms | 26.4 ms | 309.2 ms | 356.0 ms | 17.5 ms |
| exists-join-3-chain-1 | 8.4 ms | 328.9 ms | 21.4 ms | 197.8 ms | 235.7 ms | 16.9 ms |
| exists-join-3-chain-2 | 4.8 ms | timeout | 22.9 ms | 397.3 ms | 229.0 ms | 17.0 ms |
| union-no-constraint | 2.5 ms | 84.4 ms | 6.7 ms | 149.8 ms | 88.1 ms | 5.4 ms |
| union-constraint-from-star | 13.8 ms | 415.2 ms | 16.3 ms | 836.2 ms | 208.5 ms | 8.3 ms |
| union-constraint-small-join | 8.1 ms | 208.1 ms | 39.3 ms | 219.5 ms | 53.9 ms | 7.6 ms |
| union-constraint-large-join | 16.0 ms | 371.1 ms | 16.3 ms | 861.5 ms | 168.1 ms | 11.2 ms |
| union-constraint-filter-restrictive | 2.7 ms | 665.0 ms | 11.2 ms | 119.8 ms | ~~121.2 ms~~ wrong | 4.1 ms |
| multicolumn-join-small | 2.8 ms | 8.1 ms | 12.3 ms | 13.0 ms | 16.8 ms | 4.4 ms |
| multicolumn-join-large | 21.7 ms | 253.0 ms | 17.5 ms | 167.8 ms | 74.2 ms | 7.1 ms |
| group-by-count-object-high-multiplicity | 2.8 ms | 43.9 ms | 6.2 ms | 268.0 ms | 77.8 ms | 4.6 ms |
| group-by-count-object-low-multiplicity | 10.2 ms | 86.6 ms | 7.9 ms | 912.6 ms | 133.4 ms | 8.5 ms |
| group-by-count-object-wrong-sort-order | 13.5 ms | 258.0 ms | 17.5 ms | 193.3 ms | 48.8 ms | 9.3 ms |
| group-by-complex-aggregate | 19.4 ms | 441.4 ms | 21.5 ms | 252.7 ms | 261.3 ms | 12.7 ms |
| group-by-implicit-numeric-baseline | 2.5 ms | 16.8 ms | 5.9 ms | 37.4 ms | 45.2 ms | 6.5 ms |
| group-by-implicit-numeric-sum | 6.6 ms | 17.4 ms | 7.0 ms | 28.3 ms | 94.2 ms | 7.1 ms |
| group-by-implicit-numeric-min | 9.8 ms | 16.8 ms | 9.2 ms | 23.6 ms | 43.6 ms | 6.0 ms |
| group-by-implicit-numeric-max | 6.3 ms | 17.1 ms | 6.8 ms | 30.6 ms | 22.5 ms | 6.1 ms |
| group-by-implicit-numeric-avg | 6.5 ms | 17.4 ms | 7.2 ms | 38.9 ms | 39.4 ms | 7.7 ms |
| group-by-implicit-string-baseline | 2.4 ms | 22.8 ms | 5.1 ms | 378.4 ms | 18.7 ms | 7.9 ms |
| group-by-implicit-string-min | 5.4 ms | 71.2 ms | 5.9 ms | 83.0 ms | 105.3 ms | ~~7.9 ms~~ wrong |
| group-by-implicit-string-max | 5.2 ms | 51.6 ms | 6.0 ms | 48.0 ms | 90.3 ms | ~~6.1 ms~~ wrong |
| group-by-string-groupconcat | 56.4 ms | 159.6 ms | 113.6 ms | 143.3 ms | 247.6 ms | 39.7 ms |
| distinct-count-object-high-multiplicity | 5.2 ms | 16.5 ms | 5.6 ms | 27.7 ms | 43.7 ms | 9.3 ms |
| distinct-count-object-low-multiplicity | 9.4 ms | 21.6 ms | 6.2 ms | 74.4 ms | 36.2 ms | 9.1 ms |
| distinct-count-object-wrong-sort-order | 12.5 ms | 257.7 ms | 13.7 ms | 116.3 ms | 54.6 ms | 11.2 ms |
| transitive-path-plus | 2.5 ms | 6.6 ms | 6.7 ms | 27.0 ms | 12.9 ms | 10.9 ms |
| transitive-path-plus-fixed-subject | 2.5 ms | 3.1 ms | 7.0 ms | 12.4 ms | 12.4 ms | 11.6 ms |
| transitive-path-large-join-and-plus | 8.0 ms | 304.3 ms | 12.6 ms | 304.7 ms | 20.8 ms | 65.2 ms |
| transitive-path-small-join-and-plus | 7.6 ms | 274.5 ms | 10.6 ms | 226.0 ms | 25.1 ms | 67.1 ms |
| regex-3-contains | 4.9 ms | 15.5 ms | 24.5 ms | 102.7 ms | 51.4 ms | 7.6 ms |
| regex-3-fixed | 5.7 ms | 11.0 ms | 22.9 ms | 40.6 ms | 42.2 ms | 8.3 ms |
| regex-3 | 6.0 ms | 11.1 ms | 23.2 ms | 19.5 ms | 35.9 ms | 8.0 ms |
| regex-prefix-1 | 3.5 ms | 10.8 ms | ~~5.1 ms~~ wrong | 26.5 ms | 23.0 ms | 7.0 ms |
| regex-prefix-2 | 3.1 ms | 10.8 ms | ~~5.0 ms~~ wrong | 14.0 ms | 22.5 ms | 8.1 ms |
| regex-prefix-3 | 3.1 ms | 11.0 ms | ~~4.9 ms~~ wrong | 22.5 ms | 21.9 ms | 7.1 ms |
| strlen | 4.3 ms | 11.4 ms | 48.8 ms | 18.6 ms | 51.0 ms | 7.2 ms |
| strbefore | 4.5 ms | 11.3 ms | 37.7 ms | 34.6 ms | 61.0 ms | 8.1 ms |
| strafter | 4.2 ms | 11.3 ms | 50.6 ms | 31.1 ms | 58.1 ms | 9.1 ms |
| strstarts | 4.4 ms | 10.8 ms | 35.0 ms | 38.4 ms | 66.1 ms | 8.3 ms |
| strends | 3.9 ms | 10.8 ms | 47.9 ms | 33.1 ms | 43.8 ms | 7.0 ms |
| result-size-tiny | 2.5 ms | 1.4 ms | 6.2 ms | 13.8 ms | 5.9 ms | 5.4 ms |
| result-size-small | 4.8 ms | 14.4 ms | 20.6 ms | 39.0 ms | 40.2 ms | 9.6 ms |
| result-size-medium | 94.4 ms | 433.7 ms | 787.0 ms | 618.7 ms | 677.9 ms | 235.2 ms |
| result-size-large | 103.8 ms | 446.0 ms | 810.2 ms | 634.8 ms | 589.3 ms | 186.2 ms |
| result-size-xlarge | 95.4 ms | 442.9 ms | 730.1 ms | 531.2 ms | 615.9 ms | 177.3 ms |
| numeric-baseline | 4.0 ms | 45.3 ms | 4.5 ms | 56.3 ms | 55.0 ms | 8.4 ms |
| numeric-abs | 8.0 ms | 37.1 ms | 7.5 ms | 40.9 ms | 73.0 ms | 6.2 ms |
| numeric-ceil | 6.2 ms | 24.8 ms | 8.6 ms | 61.5 ms | 54.6 ms | 5.8 ms |
| numeric-floor | 4.8 ms | 28.9 ms | 5.5 ms | 50.7 ms | 55.1 ms | 7.4 ms |
| numeric-round | 3.0 ms | 42.9 ms | 3.6 ms | 78.7 ms | 46.7 ms | 6.8 ms |
| numeric-add | 3.8 ms | 31.7 ms | 5.6 ms | 103.3 ms | 51.7 ms | 5.9 ms |
| numeric-greater | 5.7 ms | 18.1 ms | ~~6.2 ms~~ wrong | 103.1 ms | 33.6 ms | ~~5.7 ms~~ wrong |
| filter-few-results | 2.0 ms | 278.7 ms | 6.2 ms | 62.8 ms | 63.9 ms | 5.0 ms |
| filter-many-results | 1.2 ms | 315.6 ms | 9.6 ms | 192.8 ms | 77.5 ms | 5.8 ms |
| filter-language-en | 3.0 ms | 83.8 ms | 3.2 ms | 83.0 ms | 48.7 ms | 4.8 ms |
| date-year | 4.7 ms | 35.6 ms | 4.1 ms | 177.4 ms | 106.4 ms | 6.3 ms |
| date-month | 7.7 ms | 61.8 ms | 6.4 ms | 180.3 ms | 73.1 ms | 5.9 ms |
| date-day | 6.3 ms | 33.5 ms | 3.5 ms | 153.6 ms | 141.0 ms | 5.8 ms |
| number-of-triples | 1.2 ms | 287.5 ms | 1.6 ms | 836.4 ms | 595.9 ms | 2.8 ms |
| number-of-subjects | 1.2 ms | 338.3 ms | 1.5 ms | 869.7 ms | 633.0 ms | 34.4 ms |
| number-of-predicates | 1.1 ms | 293.1 ms | 1.7 ms | 800.7 ms | 599.2 ms | 42.1 ms |
| number-of-objects | 0.9 ms | 357.6 ms | 1.7 ms | 3.21 s | 603.3 ms | 152.5 ms |
| number-of-literals | 1.1 ms | 1.30 s | 16.2 ms | 1.39 s | 496.5 ms | 21.7 ms |
| number-of-blank-nodes | 1.0 ms | 1.50 s | 3.4 ms | 705.7 ms | 196.3 ms | 8.1 ms |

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
| load (s) | 1.106 | 2.246 | 3.029 | 10.767 | 15.511 | 0.836 |
| answered | 102 | 101 | 98 | 102 | 101 | 99 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 1 | 3 |
| **geometric mean** | **3.2 ms** | **89.9 ms** | **12.1 ms** | **132.2 ms** | **75.5 ms** | **7.3 ms** |
| join | 2.8 ms | 63.4 ms | 16.6 ms | 96.9 ms | 46.5 ms | 7.2 ms |
| optional | 4.0 ms | 397.0 ms | 13.0 ms | 421.6 ms | 144.7 ms | 7.3 ms |
| minus | 4.3 ms | 235.2 ms | 12.7 ms | 232.0 ms | 66.6 ms | 5.8 ms |
| exists | 3.7 ms | 771.2 ms | 11.3 ms | 382.7 ms | 285.7 ms | 9.5 ms |
| union | 2.5 ms | 544.1 ms | 7.5 ms | 582.1 ms | 122.6 ms | 5.3 ms |
| group by / distinct | 3.1 ms | 18.7 ms | 4.8 ms | 56.5 ms | 40.2 ms | 5.1 ms |
| property path | 4.3 ms | 51.4 ms | 29.7 ms | 76.9 ms | 48.2 ms | 20.3 ms |
| regex / string | 4.4 ms | 60.7 ms | 52.3 ms | 78.5 ms | 162.7 ms | 5.1 ms |
| result size | 33.7 ms | 118.4 ms | 219.9 ms | 313.2 ms | 201.3 ms | 72.4 ms |
| numeric | 1.3 ms | 1.8 ms | 3.4 ms | 7.9 ms | 5.3 ms | 2.9 ms |
| filter / language | 1.5 ms | 581.4 ms | 8.2 ms | 158.1 ms | 84.9 ms | 3.1 ms |
| date | 0.9 ms | 1.6 ms | 1.9 ms | 9.0 ms | 6.0 ms | 2.3 ms |
| count | 0.9 ms | 831.3 ms | 1.6 ms | 1.14 s | 373.5 ms | 27.0 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 2.9 ms | 14.6 ms | 14.6 ms | 101.2 ms | 207.6 ms | 10.7 ms |
| join-2-large-small | 1.4 ms | 5.8 ms | 8.6 ms | 37.3 ms | 21.6 ms | 6.0 ms |
| join-2-large-large | 10.6 ms | 429.3 ms | 9.5 ms | 551.9 ms | 124.7 ms | 6.5 ms |
| join-2-largest-result | 4.4 ms | 425.1 ms | 8.2 ms | 467.1 ms | 82.6 ms | 7.9 ms |
| join-2-large-large-with-large-result | 3.9 ms | 428.4 ms | 7.4 ms | 435.8 ms | 74.2 ms | 7.6 ms |
| join-2-large-large-with-small-result | 2.9 ms | 125.6 ms | 6.6 ms | 123.7 ms | 33.5 ms | 4.6 ms |
| join-3-star-largest-sum-of-join-sizes | 7.0 ms | 634.0 ms | 12.2 ms | 412.7 ms | 130.1 ms | 10.8 ms |
| join-3-chain-largest-sum-of-join-sizes | 4.7 ms | 592.1 ms | 17.3 ms | 258.8 ms | 113.2 ms | 11.2 ms |
| join-xlarge-star-on-small-predicates | 1.3 ms | 12.1 ms | 125.7 ms | 15.0 ms | 18.4 ms | 16.2 ms |
| join-xlarge-chain-on-small-predicates | 1.3 ms | 3.5 ms | 1.47 s | 12.5 ms | 16.3 ms | 9.2 ms |
| optional-join-small-large | 1.4 ms | 6.0 ms | 10.0 ms | 56.0 ms | 14.7 ms | 5.1 ms |
| optional-join-large-small | 1.2 ms | 1.97 s | 18.4 ms | 6.14 s | 673.9 ms | 6.6 ms |
| optional-join-large-large | 8.5 ms | 2.03 s | 19.2 ms | 1.98 s | 622.9 ms | 7.3 ms |
| optional-join-2-large-large-with-large-result | 5.5 ms | 424.9 ms | 8.7 ms | 217.9 ms | 124.6 ms | 7.4 ms |
| optional-join-2-large-large-with-small-join-result-1 | 2.5 ms | 127.7 ms | 8.2 ms | 118.3 ms | 36.2 ms | 4.8 ms |
| optional-join-2-large-large-with-small-join-result-2 | 2.9 ms | 356.0 ms | 9.0 ms | 229.1 ms | 87.5 ms | 4.4 ms |
| optional-join-3-star-1 | 6.0 ms | 1.18 s | 15.6 ms | 696.5 ms | 373.8 ms | 9.7 ms |
| optional-join-3-star-2 | 6.4 ms | 509.5 ms | 12.2 ms | 402.3 ms | 164.6 ms | 9.4 ms |
| optional-join-3-chain-1 | 6.3 ms | 597.1 ms | 14.9 ms | 331.9 ms | 162.6 ms | 11.1 ms |
| optional-join-3-chain-2 | 8.0 ms | 588.0 ms | 21.2 ms | 475.7 ms | 165.3 ms | 11.5 ms |
| minus-join-small-large | 1.3 ms | 503.4 ms | 10.2 ms | 388.0 ms | 107.1 ms | 4.8 ms |
| minus-join-large-small | 1.2 ms | 121.2 ms | 19.7 ms | 295.8 ms | 116.5 ms | 5.8 ms |
| minus-join-large-large | 7.0 ms | 218.6 ms | 19.0 ms | 451.5 ms | 113.2 ms | 5.7 ms |
| minus-join-2-large-large-with-large-result | 5.0 ms | 449.1 ms | 13.6 ms | 386.0 ms | 71.9 ms | 5.3 ms |
| minus-join-2-large-large-with-small-join-result-1 | 2.4 ms | 51.1 ms | 5.6 ms | 72.4 ms | 24.3 ms | 4.0 ms |
| minus-join-2-large-large-with-small-join-result-2 | 6.0 ms | 30.3 ms | 6.9 ms | 64.0 ms | 22.9 ms | 4.5 ms |
| minus-join-3-star-1 | 5.9 ms | 513.9 ms | 13.5 ms | 224.4 ms | 75.9 ms | 7.8 ms |
| minus-join-3-star-2 | 6.5 ms | 389.2 ms | 11.9 ms | 180.4 ms | 54.7 ms | 7.0 ms |
| minus-join-3-chain-1 | 6.0 ms | 777.5 ms | 17.0 ms | 475.3 ms | 105.2 ms | 6.4 ms |
| minus-join-3-chain-2 | 10.4 ms | 359.5 ms | 20.5 ms | 253.6 ms | 69.6 ms | 8.4 ms |
| exists-join-small-large | 1.3 ms | 9.6 ms | 7.3 ms | 15.7 ms | 23.6 ms | 6.1 ms |
| exists-join-large-small | 1.3 ms | 1.92 s | 9.3 ms | 2.43 s | 1.63 s | 7.6 ms |
| exists-join-large-large | 8.8 ms | 1.93 s | 11.9 ms | 913.0 ms | 1.79 s | 10.3 ms |
| exists-join-2-large-large-with-large-result | 4.8 ms | 370.3 ms | 8.6 ms | 139.6 ms | 198.4 ms | 9.9 ms |
| exists-join-2-large-large-with-small-join-result-1 | 2.3 ms | 123.5 ms | 5.0 ms | 47.0 ms | 76.7 ms | 6.1 ms |
| exists-join-2-large-large-with-small-join-result-2 | 2.2 ms | 348.2 ms | 5.4 ms | 367.8 ms | 217.0 ms | 6.4 ms |
| exists-join-3-star-1 | 4.8 ms | 1.16 s | 29.9 ms | 1.72 s | 459.7 ms | 13.6 ms |
| exists-join-3-star-2 | 5.9 ms | 617.5 ms | 14.1 ms | 792.3 ms | 260.0 ms | 11.9 ms |
| exists-join-3-chain-1 | 6.4 ms | 511.8 ms | 15.6 ms | 701.7 ms | 279.4 ms | 14.0 ms |
| exists-join-3-chain-2 | 7.2 ms | timeout | 27.1 ms | 837.1 ms | 479.0 ms | 14.5 ms |
| union-no-constraint | 1.1 ms | 154.1 ms | 3.4 ms | 316.6 ms | 178.4 ms | 5.7 ms |
| union-constraint-from-star | 6.4 ms | 510.1 ms | 9.4 ms | 2.77 s | 226.3 ms | 6.7 ms |
| union-constraint-small-join | 2.1 ms | 506.0 ms | 8.5 ms | 121.0 ms | 24.1 ms | 4.8 ms |
| union-constraint-large-join | 6.6 ms | 617.7 ms | 10.1 ms | 2.79 s | 232.5 ms | 6.9 ms |
| union-constraint-filter-restrictive | 1.1 ms | 1.94 s | 8.7 ms | 226.2 ms | ~~248.1 ms~~ wrong | 3.2 ms |
| multicolumn-join-small | 1.1 ms | 7.8 ms | 5.6 ms | 12.9 ms | 11.2 ms | 3.2 ms |
| multicolumn-join-large | 2.2 ms | 41.1 ms | 4.1 ms | 50.1 ms | 17.9 ms | 2.9 ms |
| group-by-count-object-high-multiplicity | 1.0 ms | 10.1 ms | 2.7 ms | 99.6 ms | 51.4 ms | 3.2 ms |
| group-by-count-object-low-multiplicity | 6.4 ms | 78.4 ms | 4.9 ms | 319.9 ms | 142.1 ms | 5.4 ms |
| group-by-count-object-wrong-sort-order | 4.1 ms | 165.0 ms | 8.4 ms | 142.2 ms | 72.2 ms | 20.4 ms |
| group-by-complex-aggregate | 12.7 ms | 463.7 ms | 11.7 ms | 213.9 ms | 209.2 ms | 21.0 ms |
| group-by-implicit-numeric-baseline | 1.0 ms | 2.0 ms | 2.8 ms | 18.7 ms | 7.8 ms | 2.8 ms |
| group-by-implicit-numeric-sum | 1.0 ms | 1.4 ms | 3.0 ms | 8.5 ms | 13.7 ms | 2.4 ms |
| group-by-implicit-numeric-min | 1.0 ms | 1.3 ms | 2.8 ms | 7.6 ms | 8.8 ms | 2.5 ms |
| group-by-implicit-numeric-max | 0.9 ms | 1.3 ms | 2.7 ms | 4.7 ms | 8.8 ms | 2.7 ms |
| group-by-implicit-numeric-avg | 0.9 ms | 1.7 ms | 2.8 ms | 10.3 ms | 16.4 ms | 2.5 ms |
| group-by-implicit-string-baseline | 0.9 ms | 17.3 ms | 2.0 ms | 863.3 ms | 25.8 ms | 3.0 ms |
| group-by-implicit-string-min | 17.9 ms | 70.1 ms | ~~2.6 ms~~ wrong | 122.8 ms | 182.7 ms | ~~3.0 ms~~ wrong |
| group-by-implicit-string-max | 19.4 ms | 69.0 ms | 2.6 ms | 103.7 ms | 124.9 ms | 2.9 ms |
| group-by-string-groupconcat | 56.4 ms | 122.0 ms | 183.9 ms | 201.2 ms | 180.0 ms | 23.2 ms |
| distinct-count-object-high-multiplicity | 2.0 ms | 9.0 ms | 2.8 ms | 11.8 ms | 22.9 ms | 3.5 ms |
| distinct-count-object-low-multiplicity | 2.3 ms | 25.9 ms | 3.7 ms | 91.0 ms | 26.2 ms | 4.6 ms |
| distinct-count-object-wrong-sort-order | 4.1 ms | 168.0 ms | 7.4 ms | 81.5 ms | 49.5 ms | 17.1 ms |
| transitive-path-plus | 6.9 ms | 137.0 ms | 105.3 ms | 345.8 ms | 116.3 ms | 22.4 ms |
| transitive-path-plus-fixed-subject | 1.1 ms | 2.1 ms | 2.6 ms | 5.2 ms | 9.1 ms | 10.2 ms |
| transitive-path-large-join-and-plus | 6.8 ms | 173.8 ms | 57.4 ms | 168.9 ms | 98.6 ms | 36.3 ms |
| transitive-path-small-join-and-plus | 6.6 ms | 137.4 ms | 48.7 ms | 114.2 ms | 51.7 ms | ~~29.1 ms~~ wrong |
| regex-3-contains | 3.1 ms | 70.8 ms | 159.0 ms | 73.5 ms | 138.2 ms | 4.7 ms |
| regex-3-fixed | 3.2 ms | 61.6 ms | 162.7 ms | 87.0 ms | 149.7 ms | 4.3 ms |
| regex-3 | 3.6 ms | 59.3 ms | 163.2 ms | 75.2 ms | 126.2 ms | 4.9 ms |
| regex-prefix-1 | 2.7 ms | 57.6 ms | 2.8 ms | 73.9 ms | 153.3 ms | 4.2 ms |
| regex-prefix-2 | 2.5 ms | 60.2 ms | 2.4 ms | 68.7 ms | 213.2 ms | 3.5 ms |
| regex-prefix-3 | 2.6 ms | 57.3 ms | 2.3 ms | 69.3 ms | 214.3 ms | 3.6 ms |
| strlen | 7.5 ms | 56.9 ms | 160.3 ms | 71.3 ms | 179.6 ms | 3.9 ms |
| strbefore | 7.4 ms | 63.2 ms | 173.5 ms | 87.5 ms | 228.1 ms | 15.2 ms |
| strafter | 7.2 ms | 63.3 ms | 170.5 ms | 84.5 ms | 139.1 ms | 13.2 ms |
| strstarts | 7.1 ms | 58.7 ms | 161.3 ms | 89.4 ms | 146.4 ms | 3.7 ms |
| strends | 7.5 ms | 60.0 ms | 160.8 ms | 88.0 ms | 138.4 ms | 3.7 ms |
| result-size-tiny | 2.8 ms | 1.8 ms | 3.0 ms | 7.8 ms | 5.9 ms | 2.2 ms |
| result-size-small | 1.8 ms | 6.1 ms | 11.3 ms | 22.1 ms | 12.4 ms | 3.7 ms |
| result-size-medium | 64.4 ms | 423.5 ms | 828.3 ms | 843.2 ms | 485.9 ms | 224.6 ms |
| result-size-large | 354.6 ms | 2.26 s | 4.25 s | 4.61 s | 3.04 s | 1.12 s |
| result-size-xlarge | 383.4 ms | 2.21 s | 4.30 s | 4.48 s | 3.08 s | 968.1 ms |
| numeric-baseline | 2.0 ms | 3.0 ms | 3.9 ms | 8.7 ms | 6.9 ms | 4.6 ms |
| numeric-abs | 2.1 ms | 2.7 ms | 3.7 ms | 10.8 ms | 8.5 ms | 4.3 ms |
| numeric-ceil | 1.5 ms | 2.0 ms | 2.9 ms | 7.6 ms | 4.6 ms | 3.0 ms |
| numeric-floor | 1.2 ms | 1.5 ms | 3.5 ms | 7.2 ms | 3.9 ms | 2.2 ms |
| numeric-round | 1.1 ms | 1.4 ms | 3.3 ms | 6.6 ms | 3.8 ms | 2.0 ms |
| numeric-add | 0.9 ms | 1.5 ms | 3.0 ms | 7.1 ms | 6.8 ms | 2.2 ms |
| numeric-greater | 0.9 ms | 1.4 ms | ~~3.0 ms~~ wrong | 7.7 ms | 4.5 ms | ~~2.2 ms~~ wrong |
| filter-few-results | 1.1 ms | 1.65 s | 6.6 ms | 47.4 ms | 125.0 ms | 2.8 ms |
| filter-many-results | 0.9 ms | 1.66 s | 24.8 ms | 740.2 ms | 110.9 ms | 3.0 ms |
| filter-language-en | 3.6 ms | 71.4 ms | 3.4 ms | 112.8 ms | 44.1 ms | 3.6 ms |
| date-year | 1.0 ms | 1.9 ms | 2.0 ms | 12.3 ms | 7.8 ms | 2.3 ms |
| date-month | 0.9 ms | 1.5 ms | 1.9 ms | 8.1 ms | 6.0 ms | 2.5 ms |
| date-day | 0.9 ms | 1.3 ms | 1.7 ms | 7.3 ms | 4.7 ms | 2.2 ms |
| number-of-triples | 0.9 ms | 397.8 ms | 1.5 ms | 812.5 ms | 320.1 ms | 1.5 ms |
| number-of-subjects | 0.9 ms | 519.0 ms | 1.5 ms | 891.2 ms | 753.8 ms | 48.5 ms |
| number-of-predicates | 0.8 ms | 429.2 ms | 1.5 ms | 398.6 ms | 406.3 ms | 39.9 ms |
| number-of-objects | 0.9 ms | 585.5 ms | ~~1.6 ms~~ wrong | 2.57 s | 392.3 ms | 245.9 ms |
| number-of-literals | 0.9 ms | 2.81 s | ~~6.3 ms~~ wrong | 1.95 s | 292.3 ms | 25.7 ms |
| number-of-blank-nodes | 0.8 ms | 2.27 s | 1.9 ms | 1.49 s | 241.6 ms | 20.5 ms |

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
