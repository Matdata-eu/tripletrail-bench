# Sparqloscope results

One cold run per query after an engine restart (QLever's cache cleared before each query), at the client, HTTP included. Failed and timed-out queries count as 2 x the timeout in the geometric means, as on the QLever evaluation site. A query whose answer (row count, or the value of a one-row answer) differs from the majority is wrong: it is left out of that engine's geometric means, counted in the wrong row, marked in the per-query table and listed in the last section. The majority is at least two engines, and more than half of those that answered.

## bsbm-2785 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | tripletrail-tune-a | tripletrail-tune-b | tripletrail-tune-c |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| load (s) | 0.564 | 1.321 | 1.641 | 4.898 | 12.527 | 0.382 | 0.557 | 0.56 | 0.559 |
| answered | 102 | 101 | 98 | 102 | 102 | 101 | 102 | 102 | 102 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 0 | 4 | 0 | 0 | 1 | 0 | 0 | 0 |
| **geometric mean** | **2.3 ms** | **58.2 ms** | **6.1 ms** | **89.8 ms** | **49.1 ms** | **2.4 ms** | **2.3 ms** | **2.3 ms** | **2.3 ms** |
| join | 2.5 ms | 44.2 ms | 7.2 ms | 66.7 ms | 33.2 ms | 2.3 ms | 2.8 ms | 2.7 ms | 2.5 ms |
| optional | 2.4 ms | 149.2 ms | 7.8 ms | 179.5 ms | 70.6 ms | 1.6 ms | 2.4 ms | 2.4 ms | 2.3 ms |
| minus | 2.4 ms | 78.9 ms | 6.0 ms | 77.3 ms | 40.1 ms | 1.6 ms | 2.2 ms | 2.2 ms | 2.3 ms |
| exists | 2.1 ms | 324.2 ms | 6.4 ms | 114.5 ms | 140.4 ms | 1.6 ms | 2.3 ms | 2.2 ms | 2.1 ms |
| union | 2.3 ms | 207.6 ms | 5.7 ms | 136.7 ms | 44.7 ms | 1.7 ms | 2.2 ms | 2.1 ms | 2.5 ms |
| group by / distinct | 2.4 ms | 32.6 ms | 3.6 ms | 74.6 ms | 43.5 ms | 3.4 ms | 2.3 ms | 2.3 ms | 2.6 ms |
| property path | 1.5 ms | 22.1 ms | 3.4 ms | 41.7 ms | 12.7 ms | 2.8 ms | 1.6 ms | 1.5 ms | 1.5 ms |
| regex / string | 1.7 ms | 9.3 ms | 16.4 ms | 22.9 ms | 22.9 ms | 1.9 ms | 1.6 ms | 1.9 ms | 1.9 ms |
| result size | 12.1 ms | 47.6 ms | 76.8 ms | 150.0 ms | 77.4 ms | 14.8 ms | 11.8 ms | 11.9 ms | 12.0 ms |
| numeric | 3.0 ms | 13.7 ms | 2.9 ms | 59.9 ms | 22.6 ms | 3.0 ms | 2.6 ms | 2.6 ms | 3.0 ms |
| filter / language | 1.3 ms | 143.4 ms | 3.0 ms | 72.2 ms | 20.0 ms | 2.9 ms | 1.2 ms | 1.2 ms | 1.2 ms |
| date | 2.7 ms | 25.0 ms | 3.2 ms | 142.1 ms | 99.3 ms | 3.0 ms | 2.7 ms | 3.2 ms | 3.4 ms |
| count | 0.8 ms | 406.1 ms | 2.1 ms | 965.4 ms | 387.2 ms | 1.5 ms | 0.9 ms | 0.8 ms | 0.8 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | tripletrail-tune-a | tripletrail-tune-b | tripletrail-tune-c |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 2.7 ms | 7.9 ms | 9.4 ms | 87.5 ms | 126.9 ms | 4.6 ms | 6.1 ms | 2.7 ms | 2.8 ms |
| join-2-large-small | 1.4 ms | 3.8 ms | 5.8 ms | 15.2 ms | 14.8 ms | 1.8 ms | 1.6 ms | 1.4 ms | 1.2 ms |
| join-2-large-large | 3.4 ms | 399.8 ms | 8.3 ms | 483.0 ms | 127.0 ms | 2.6 ms | 4.3 ms | 6.9 ms | 3.1 ms |
| join-2-largest-result | 2.5 ms | 174.2 ms | 5.1 ms | 248.1 ms | 42.1 ms | 1.5 ms | 5.1 ms | 5.0 ms | 2.4 ms |
| join-2-large-large-with-large-result | 5.4 ms | 175.5 ms | 4.9 ms | 250.8 ms | 37.5 ms | 1.4 ms | 2.9 ms | 2.8 ms | 5.0 ms |
| join-2-large-large-with-small-result | 2.2 ms | 78.8 ms | 7.9 ms | 89.7 ms | 32.7 ms | 1.3 ms | 2.5 ms | 2.2 ms | 2.6 ms |
| join-3-star-largest-sum-of-join-sizes | 4.5 ms | 490.8 ms | 8.2 ms | 461.5 ms | 60.2 ms | 2.6 ms | 4.2 ms | 4.6 ms | 4.9 ms |
| join-3-chain-largest-sum-of-join-sizes | 2.8 ms | 282.5 ms | 7.4 ms | 146.9 ms | 56.4 ms | 4.0 ms | 3.7 ms | 3.9 ms | 3.9 ms |
| join-xlarge-star-on-small-predicates | 1.1 ms | 4.7 ms | 10.6 ms | 7.5 ms | 11.6 ms | 1.1 ms | 1.1 ms | 1.2 ms | 1.0 ms |
| join-xlarge-chain-on-small-predicates | 1.2 ms | 1.7 ms | 9.4 ms | 7.0 ms | 8.1 ms | 1.0 ms | 1.1 ms | 1.1 ms | 1.1 ms |
| optional-join-small-large | 1.4 ms | 3.9 ms | 7.5 ms | 34.8 ms | 11.5 ms | 1.2 ms | 1.2 ms | 1.2 ms | 1.3 ms |
| optional-join-large-small | 1.1 ms | 289.9 ms | 7.1 ms | 1.05 s | 127.9 ms | 1.2 ms | 1.4 ms | 1.3 ms | 1.2 ms |
| optional-join-large-large | 4.5 ms | 323.2 ms | 6.6 ms | 279.0 ms | 116.0 ms | 2.2 ms | 4.2 ms | 5.2 ms | 4.1 ms |
| optional-join-2-large-large-with-large-result | 1.8 ms | 173.3 ms | 5.0 ms | 121.6 ms | 70.9 ms | 1.5 ms | 2.0 ms | 1.7 ms | 1.8 ms |
| optional-join-2-large-large-with-small-join-result-1 | 1.8 ms | 79.1 ms | 10.9 ms | 63.2 ms | 27.0 ms | 1.6 ms | 1.5 ms | 2.0 ms | 1.5 ms |
| optional-join-2-large-large-with-small-join-result-2 | 1.9 ms | 77.4 ms | 9.3 ms | 66.4 ms | 56.6 ms | 1.4 ms | 2.0 ms | 2.0 ms | 2.0 ms |
| optional-join-3-star-1 | 7.8 ms | 611.4 ms | 10.3 ms | 383.1 ms | 157.9 ms | 2.0 ms | 5.4 ms | 5.6 ms | 6.9 ms |
| optional-join-3-star-2 | 5.1 ms | 271.1 ms | 7.7 ms | 413.4 ms | 144.2 ms | 1.8 ms | 4.5 ms | 4.4 ms | 4.9 ms |
| optional-join-3-chain-1 | 2.5 ms | 291.0 ms | 8.0 ms | 190.2 ms | 85.6 ms | 1.9 ms | 2.8 ms | 2.6 ms | 2.3 ms |
| optional-join-3-chain-2 | 1.7 ms | 292.2 ms | 7.7 ms | 220.9 ms | 85.7 ms | 1.9 ms | 2.3 ms | 1.9 ms | 1.6 ms |
| minus-join-small-large | 1.3 ms | 61.5 ms | 5.1 ms | 63.5 ms | 52.7 ms | 1.2 ms | 1.3 ms | 1.1 ms | 1.2 ms |
| minus-join-large-small | 1.1 ms | 20.2 ms | 6.0 ms | 53.0 ms | 59.6 ms | 1.1 ms | 1.2 ms | 1.1 ms | 1.3 ms |
| minus-join-large-large | 3.4 ms | 102.8 ms | 5.6 ms | 74.5 ms | 33.8 ms | 1.8 ms | 3.6 ms | 4.0 ms | 2.9 ms |
| minus-join-2-large-large-with-large-result | 2.1 ms | 66.8 ms | 3.8 ms | 61.0 ms | 30.0 ms | 1.4 ms | 1.8 ms | 1.9 ms | 1.9 ms |
| minus-join-2-large-large-with-small-join-result-1 | 2.5 ms | 15.8 ms | 5.7 ms | 28.6 ms | 23.3 ms | 1.6 ms | 1.6 ms | 1.7 ms | 1.8 ms |
| minus-join-2-large-large-with-small-join-result-2 | 2.1 ms | 13.8 ms | 5.5 ms | 30.6 ms | 13.6 ms | 1.3 ms | 1.9 ms | 1.7 ms | 1.9 ms |
| minus-join-3-star-1 | 6.8 ms | 403.7 ms | 8.7 ms | 203.8 ms | 77.8 ms | 2.0 ms | 4.8 ms | 5.0 ms | 6.4 ms |
| minus-join-3-star-2 | 4.8 ms | 227.6 ms | 6.7 ms | 141.2 ms | 46.7 ms | 1.8 ms | 4.3 ms | 4.4 ms | 4.8 ms |
| minus-join-3-chain-1 | 2.4 ms | 207.7 ms | 7.3 ms | 125.2 ms | 41.8 ms | 1.8 ms | 2.2 ms | 2.4 ms | 2.9 ms |
| minus-join-3-chain-2 | 1.7 ms | 262.3 ms | 6.4 ms | 157.1 ms | 71.0 ms | 1.9 ms | 1.6 ms | 1.6 ms | 1.7 ms |
| exists-join-small-large | 1.2 ms | 3.9 ms | 4.4 ms | 14.8 ms | 26.0 ms | 1.2 ms | 1.1 ms | 1.2 ms | 1.3 ms |
| exists-join-large-small | 1.1 ms | 289.4 ms | 5.6 ms | 168.9 ms | 266.3 ms | 1.2 ms | 1.2 ms | 1.2 ms | 1.0 ms |
| exists-join-large-large | 3.8 ms | 318.3 ms | 7.5 ms | 157.6 ms | 235.2 ms | 2.0 ms | 3.4 ms | 3.4 ms | 3.7 ms |
| exists-join-2-large-large-with-large-result | 1.8 ms | 160.7 ms | 3.9 ms | 104.1 ms | 127.4 ms | 1.4 ms | 1.7 ms | 1.6 ms | 1.7 ms |
| exists-join-2-large-large-with-small-join-result-1 | 1.7 ms | 80.9 ms | 6.8 ms | 48.4 ms | 50.1 ms | 1.8 ms | 1.3 ms | 1.4 ms | 1.4 ms |
| exists-join-2-large-large-with-small-join-result-2 | 1.4 ms | 77.7 ms | 5.6 ms | 43.2 ms | 50.9 ms | 1.5 ms | 1.5 ms | 1.6 ms | 1.4 ms |
| exists-join-3-star-1 | 4.5 ms | 579.4 ms | 9.3 ms | 278.3 ms | 221.6 ms | 1.6 ms | 5.1 ms | 4.6 ms | 4.7 ms |
| exists-join-3-star-2 | 4.5 ms | 591.6 ms | 8.4 ms | 258.7 ms | 239.6 ms | 1.7 ms | 4.5 ms | 4.3 ms | 4.7 ms |
| exists-join-3-chain-1 | 2.7 ms | 283.2 ms | 7.1 ms | 156.4 ms | 269.7 ms | 2.4 ms | 3.0 ms | 4.7 ms | 2.4 ms |
| exists-join-3-chain-2 | 1.5 ms | timeout | 7.9 ms | 403.5 ms | 393.9 ms | 1.9 ms | 3.9 ms | 1.9 ms | 1.6 ms |
| union-no-constraint | 0.8 ms | 42.0 ms | 2.5 ms | 95.0 ms | 28.5 ms | 0.9 ms | 0.9 ms | 0.9 ms | 0.8 ms |
| union-constraint-from-star | 7.5 ms | 326.9 ms | 5.8 ms | 631.6 ms | 62.8 ms | 1.5 ms | 6.5 ms | 5.7 ms | 6.2 ms |
| union-constraint-small-join | 2.4 ms | 152.7 ms | 13.8 ms | 71.2 ms | 27.5 ms | 1.3 ms | 1.8 ms | 1.8 ms | 2.3 ms |
| union-constraint-large-join | 4.4 ms | 309.9 ms | 6.3 ms | 302.8 ms | 60.9 ms | 1.5 ms | 5.3 ms | 3.9 ms | 6.6 ms |
| union-constraint-filter-restrictive | 1.0 ms | 592.7 ms | 4.5 ms | 36.9 ms | 59.6 ms | 4.3 ms | 1.0 ms | 1.1 ms | 1.3 ms |
| multicolumn-join-small | 1.0 ms | 8.0 ms | 5.3 ms | 9.1 ms | 8.3 ms | 4.0 ms | 1.0 ms | 1.0 ms | 1.1 ms |
| multicolumn-join-large | 7.8 ms | 209.5 ms | 6.9 ms | 67.5 ms | 55.4 ms | 7.3 ms | 8.0 ms | 8.1 ms | 9.5 ms |
| group-by-count-object-high-multiplicity | 1.0 ms | 14.6 ms | 2.9 ms | 150.3 ms | 48.6 ms | 3.0 ms | 1.1 ms | 1.0 ms | 1.2 ms |
| group-by-count-object-low-multiplicity | 4.1 ms | 49.4 ms | 2.6 ms | 697.1 ms | 116.9 ms | 3.8 ms | 3.5 ms | 3.1 ms | 3.7 ms |
| group-by-count-object-wrong-sort-order | 4.1 ms | 212.2 ms | 6.1 ms | 183.4 ms | 41.2 ms | 3.9 ms | 4.1 ms | 3.7 ms | 3.8 ms |
| group-by-complex-aggregate | 5.5 ms | 374.4 ms | 7.3 ms | 256.5 ms | 204.1 ms | 10.9 ms | 3.9 ms | 4.3 ms | 5.4 ms |
| group-by-implicit-numeric-baseline | 0.9 ms | 13.1 ms | 2.3 ms | 23.2 ms | 14.9 ms | 1.2 ms | 1.0 ms | 0.9 ms | 1.0 ms |
| group-by-implicit-numeric-sum | 2.1 ms | 12.7 ms | 2.5 ms | 35.0 ms | 40.0 ms | 3.1 ms | 2.1 ms | 2.1 ms | 2.2 ms |
| group-by-implicit-numeric-min | 1.9 ms | 11.9 ms | 2.4 ms | 34.7 ms | 36.2 ms | 2.9 ms | 2.3 ms | 2.1 ms | 2.5 ms |
| group-by-implicit-numeric-max | 2.1 ms | 12.1 ms | 2.3 ms | 17.1 ms | 21.9 ms | 2.6 ms | 1.6 ms | 1.9 ms | 1.7 ms |
| group-by-implicit-numeric-avg | 2.2 ms | 12.6 ms | 2.5 ms | 24.9 ms | 23.3 ms | 3.0 ms | 1.9 ms | 2.4 ms | 2.8 ms |
| group-by-implicit-string-baseline | 0.8 ms | 7.5 ms | 2.0 ms | 279.5 ms | 10.3 ms | 1.6 ms | 0.8 ms | 0.9 ms | 0.8 ms |
| group-by-implicit-string-min | 1.6 ms | 46.9 ms | 2.2 ms | 66.5 ms | 85.2 ms | 4.6 ms | 1.8 ms | 1.8 ms | 1.9 ms |
| group-by-implicit-string-max | 1.6 ms | 47.0 ms | 2.1 ms | 47.8 ms | 70.5 ms | 5.1 ms | 1.7 ms | 1.7 ms | 1.7 ms |
| group-by-string-groupconcat | 33.8 ms | 147.1 ms | 74.5 ms | 131.1 ms | 142.8 ms | 19.4 ms | 25.3 ms | 25.9 ms | 33.2 ms |
| distinct-count-object-high-multiplicity | 2.4 ms | 12.4 ms | 2.9 ms | 18.8 ms | 32.4 ms | 1.7 ms | 2.5 ms | 2.2 ms | 2.2 ms |
| distinct-count-object-low-multiplicity | 1.8 ms | 15.1 ms | 3.2 ms | 71.0 ms | 22.0 ms | 1.2 ms | 1.9 ms | 2.0 ms | 1.9 ms |
| distinct-count-object-wrong-sort-order | 3.0 ms | 203.0 ms | 4.4 ms | 101.2 ms | 50.6 ms | 5.2 ms | 2.4 ms | 2.4 ms | 4.1 ms |
| transitive-path-plus | 0.9 ms | 2.6 ms | 2.9 ms | 18.6 ms | 15.7 ms | 1.8 ms | 1.0 ms | 1.0 ms | 1.0 ms |
| transitive-path-plus-fixed-subject | 0.9 ms | 1.7 ms | 2.7 ms | 3.2 ms | 6.2 ms | 1.6 ms | 1.0 ms | 0.9 ms | 1.1 ms |
| transitive-path-large-join-and-plus | 2.4 ms | 227.5 ms | 4.2 ms | 237.6 ms | 20.7 ms | 4.9 ms | 2.4 ms | 2.3 ms | 2.3 ms |
| transitive-path-small-join-and-plus | 2.2 ms | 228.4 ms | 4.2 ms | 218.1 ms | 13.1 ms | 4.2 ms | 2.6 ms | 2.7 ms | 2.3 ms |
| regex-3-contains | 3.9 ms | 14.0 ms | 16.5 ms | 81.3 ms | 35.5 ms | 2.5 ms | 2.2 ms | 1.3 ms | 3.5 ms |
| regex-3-fixed | 2.3 ms | 9.8 ms | 16.7 ms | 30.9 ms | 23.0 ms | 2.3 ms | 1.8 ms | 1.4 ms | 2.5 ms |
| regex-3 | 2.2 ms | 9.0 ms | 16.3 ms | 23.8 ms | 19.1 ms | 2.4 ms | 4.2 ms | 2.5 ms | 3.4 ms |
| regex-prefix-1 | 1.3 ms | 8.5 ms | ~~2.6 ms~~ wrong | 16.4 ms | 19.2 ms | 1.8 ms | 1.2 ms | 1.5 ms | 1.3 ms |
| regex-prefix-2 | 1.1 ms | 8.4 ms | ~~2.4 ms~~ wrong | 16.3 ms | 17.3 ms | 1.8 ms | 1.2 ms | 2.4 ms | 1.3 ms |
| regex-prefix-3 | 1.1 ms | 8.4 ms | ~~2.5 ms~~ wrong | 15.0 ms | 16.4 ms | 1.8 ms | 1.1 ms | 1.3 ms | 1.1 ms |
| strlen | 1.4 ms | 8.4 ms | 15.6 ms | 14.3 ms | 18.7 ms | 1.7 ms | 1.3 ms | 2.0 ms | 2.0 ms |
| strbefore | 1.5 ms | 8.9 ms | 17.0 ms | 24.3 ms | 37.6 ms | 2.0 ms | 1.4 ms | 2.5 ms | 1.9 ms |
| strafter | 1.6 ms | 9.9 ms | 17.1 ms | 20.4 ms | 23.9 ms | 2.0 ms | 1.6 ms | 2.3 ms | 1.8 ms |
| strstarts | 1.6 ms | 8.7 ms | 16.0 ms | 24.3 ms | 30.1 ms | 1.7 ms | 1.4 ms | 2.0 ms | 1.9 ms |
| strends | 1.5 ms | 8.8 ms | 15.7 ms | 22.0 ms | 21.7 ms | 1.7 ms | 1.3 ms | 1.7 ms | 1.8 ms |
| result-size-tiny | 0.8 ms | 1.0 ms | 2.2 ms | 4.5 ms | 4.4 ms | 1.2 ms | 0.8 ms | 0.8 ms | 0.8 ms |
| result-size-small | 2.0 ms | 5.9 ms | 8.1 ms | 20.9 ms | 13.2 ms | 2.1 ms | 1.6 ms | 1.7 ms | 1.8 ms |
| result-size-medium | 47.0 ms | 347.5 ms | 544.6 ms | 861.7 ms | 406.2 ms | 80.4 ms | 49.2 ms | 49.0 ms | 50.8 ms |
| result-size-large | 48.3 ms | 344.5 ms | 535.4 ms | 967.8 ms | 347.9 ms | 61.0 ms | 48.1 ms | 47.5 ms | 48.3 ms |
| result-size-xlarge | 70.3 ms | 346.8 ms | 525.2 ms | 970.6 ms | 342.4 ms | 58.5 ms | 71.0 ms | 72.0 ms | 67.9 ms |
| numeric-baseline | 3.9 ms | 14.7 ms | 3.7 ms | 55.9 ms | 17.7 ms | 4.0 ms | 3.7 ms | 3.7 ms | 4.1 ms |
| numeric-abs | 3.6 ms | 13.6 ms | 3.4 ms | 60.5 ms | 32.6 ms | 3.2 ms | 3.1 ms | 3.2 ms | 3.1 ms |
| numeric-ceil | 2.8 ms | 13.3 ms | 2.9 ms | 56.4 ms | 23.5 ms | 2.8 ms | 2.6 ms | 2.8 ms | 2.9 ms |
| numeric-floor | 3.3 ms | 13.0 ms | 2.7 ms | 53.8 ms | 23.2 ms | 3.0 ms | 2.3 ms | 2.6 ms | 2.7 ms |
| numeric-round | 2.7 ms | 13.6 ms | 2.7 ms | 55.9 ms | 22.3 ms | 2.6 ms | 2.6 ms | 2.4 ms | 3.3 ms |
| numeric-add | 3.3 ms | 15.1 ms | 2.5 ms | 68.7 ms | 40.8 ms | 2.5 ms | 2.2 ms | 2.4 ms | 3.1 ms |
| numeric-greater | 1.9 ms | 12.5 ms | ~~3.1 ms~~ wrong | 70.3 ms | 10.6 ms | ~~2.6 ms~~ wrong | 2.2 ms | 1.8 ms | 2.2 ms |
| filter-few-results | 1.1 ms | 245.3 ms | 3.1 ms | 32.0 ms | 17.5 ms | 3.1 ms | 1.1 ms | 1.0 ms | 1.0 ms |
| filter-many-results | 1.1 ms | 249.0 ms | 3.8 ms | 200.5 ms | 34.7 ms | 3.2 ms | 1.0 ms | 1.1 ms | 1.1 ms |
| filter-language-en | 1.8 ms | 48.3 ms | 2.3 ms | 58.6 ms | 13.1 ms | 2.4 ms | 1.4 ms | 1.5 ms | 1.5 ms |
| date-year | 2.8 ms | 26.3 ms | 3.3 ms | 150.8 ms | 88.4 ms | 3.0 ms | 2.7 ms | 3.6 ms | 3.6 ms |
| date-month | 2.7 ms | 24.3 ms | 3.2 ms | 138.4 ms | 105.4 ms | 2.8 ms | 2.6 ms | 3.2 ms | 3.3 ms |
| date-day | 2.7 ms | 24.4 ms | 3.1 ms | 137.5 ms | 105.2 ms | 3.1 ms | 2.8 ms | 2.8 ms | 3.3 ms |
| number-of-triples | 0.9 ms | 205.2 ms | 1.5 ms | 756.7 ms | 430.7 ms | 1.4 ms | 0.9 ms | 0.8 ms | 1.0 ms |
| number-of-subjects | 0.8 ms | 241.2 ms | 1.4 ms | 799.3 ms | 483.8 ms | 1.7 ms | 0.9 ms | 0.8 ms | 0.8 ms |
| number-of-predicates | 0.8 ms | 231.1 ms | 1.5 ms | 672.4 ms | 430.0 ms | 1.2 ms | 0.8 ms | 0.9 ms | 0.8 ms |
| number-of-objects | 0.8 ms | 279.6 ms | 1.4 ms | 2.70 s | 454.6 ms | 2.7 ms | 0.9 ms | 0.8 ms | 0.8 ms |
| number-of-literals | 0.8 ms | 1.12 s | 9.7 ms | 1.22 s | 404.7 ms | 1.1 ms | 0.9 ms | 0.8 ms | 0.9 ms |
| number-of-blank-nodes | 0.8 ms | 1.25 s | 1.8 ms | 605.3 ms | 204.5 ms | 1.1 ms | 0.9 ms | 0.8 ms | 0.8 ms |

</details>

Queries where engines disagree (row count, or the value of a one-row answer):

- regex-prefix-1: qlever differ (qlever: ['669']; majority: ['0'])
- regex-prefix-2: qlever differ (qlever: ['259']; majority: ['0'])
- regex-prefix-3: qlever differ (qlever: ['54']; majority: ['0'])
- numeric-greater: qlever, maplib differ (qlever: ['53840'], maplib: ['53840']; majority: ['None'])

Same rows in the same order, tripletrail-tune-a against tripletrail: 102 of 102 queries.

Same rows in the same order, tripletrail-tune-b against tripletrail: 102 of 102 queries.

Same rows in the same order, tripletrail-tune-c against tripletrail: 102 of 102 queries.

## rinf-0076 (102 queries)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | tripletrail-tune-a | tripletrail-tune-b | tripletrail-tune-c |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| load (s) | 1.099 | 2.11 | 2.462 | 9.019 | 17.11 | 0.735 | 1.094 | 1.09 | 1.09 |
| answered | 102 | 99 | 96 | 102 | 101 | 99 | 102 | 102 | 102 |
| failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| timed out | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| wrong (not in the means) | 0 | 2 | 6 | 0 | 1 | 3 | 0 | 0 | 0 |
| **geometric mean** | **3.1 ms** | **80.1 ms** | **10.7 ms** | **108.9 ms** | **76.7 ms** | **3.3 ms** | **3.1 ms** | **3.1 ms** | **3.1 ms** |
| join | 2.8 ms | 56.6 ms | 14.6 ms | 67.7 ms | 41.6 ms | 2.9 ms | 3.1 ms | 2.7 ms | 2.9 ms |
| optional | 4.0 ms | 356.7 ms | 11.4 ms | 397.6 ms | 133.4 ms | 3.2 ms | 4.8 ms | 4.1 ms | 4.2 ms |
| minus | 4.2 ms | 214.7 ms | 11.0 ms | 193.1 ms | 76.3 ms | 2.9 ms | 4.3 ms | 4.2 ms | 4.2 ms |
| exists | 3.6 ms | 710.1 ms | 10.4 ms | 330.8 ms | 545.0 ms | 3.0 ms | 3.8 ms | 3.9 ms | 3.7 ms |
| union | 2.7 ms | 502.8 ms | 6.8 ms | 177.2 ms | 134.2 ms | 2.2 ms | 2.6 ms | 2.9 ms | 2.8 ms |
| group by / distinct | 3.3 ms | 12.5 ms | 4.0 ms | 46.5 ms | 35.7 ms | 2.7 ms | 3.0 ms | 3.0 ms | 3.3 ms |
| property path | 4.6 ms | 45.7 ms | 26.4 ms | 68.8 ms | 64.6 ms | 6.5 ms | 4.6 ms | 5.0 ms | 4.2 ms |
| regex / string | 3.3 ms | 52.8 ms | 41.0 ms | 87.9 ms | 134.5 ms | 4.7 ms | 2.9 ms | 3.4 ms | 3.2 ms |
| result size | 23.2 ms | 103.6 ms | 192.3 ms | 289.3 ms | 156.5 ms | 34.0 ms | 23.3 ms | 24.7 ms | 23.9 ms |
| numeric | 1.4 ms | 1.7 ms | 3.1 ms | 4.2 ms | 6.5 ms | 2.3 ms | 1.5 ms | 1.3 ms | 1.4 ms |
| filter / language | 1.6 ms | 502.6 ms | 8.0 ms | 151.5 ms | 61.1 ms | 3.0 ms | 1.4 ms | 1.4 ms | 1.6 ms |
| date | 1.0 ms | 1.4 ms | 1.6 ms | 7.3 ms | 5.7 ms | 1.4 ms | 0.9 ms | 0.9 ms | 1.0 ms |
| count | 1.0 ms | 740.4 ms | 1.3 ms | 1.63 s | 269.9 ms | 1.3 ms | 0.9 ms | 0.9 ms | 0.9 ms |

<details><summary>Per query</summary>

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | tripletrail-tune-a | tripletrail-tune-b | tripletrail-tune-c |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| join-2-small-large | 3.0 ms | 13.2 ms | 13.0 ms | 92.0 ms | 141.2 ms | 5.7 ms | 3.1 ms | 3.9 ms | 3.0 ms |
| join-2-large-small | 1.5 ms | 5.3 ms | 8.5 ms | 15.3 ms | 16.6 ms | 2.6 ms | 1.6 ms | 2.0 ms | 1.5 ms |
| join-2-large-large | 7.6 ms | 368.2 ms | 8.3 ms | 438.4 ms | 104.4 ms | 4.8 ms | 8.4 ms | 9.5 ms | 6.8 ms |
| join-2-largest-result | 4.2 ms | 359.5 ms | 6.6 ms | 385.0 ms | 67.9 ms | 2.7 ms | 4.3 ms | 3.7 ms | 4.1 ms |
| join-2-large-large-with-large-result | 4.0 ms | 359.5 ms | 6.1 ms | 359.1 ms | 69.5 ms | 2.5 ms | 3.7 ms | 4.2 ms | 3.9 ms |
| join-2-large-large-with-small-result | 2.5 ms | 101.3 ms | 5.9 ms | 102.2 ms | 29.3 ms | 1.4 ms | 3.9 ms | 2.5 ms | 2.5 ms |
| join-3-star-largest-sum-of-join-sizes | 7.0 ms | 581.6 ms | 10.1 ms | 363.7 ms | 104.8 ms | 6.9 ms | 5.2 ms | 3.9 ms | 7.2 ms |
| join-3-chain-largest-sum-of-join-sizes | 6.6 ms | 520.2 ms | 13.0 ms | 228.2 ms | 98.2 ms | 4.4 ms | 4.7 ms | 4.5 ms | 5.3 ms |
| join-xlarge-star-on-small-predicates | 1.6 ms | 11.3 ms | 115.2 ms | 12.3 ms | 17.8 ms | 1.3 ms | 1.6 ms | 1.2 ms | 2.0 ms |
| join-xlarge-chain-on-small-predicates | 1.3 ms | 3.2 ms | 1.45 s | 8.8 ms | 15.0 ms | 1.2 ms | 3.2 ms | 1.2 ms | 1.6 ms |
| optional-join-small-large | 1.5 ms | 6.6 ms | 10.2 ms | 53.1 ms | 14.2 ms | 2.2 ms | 2.7 ms | 1.5 ms | 1.8 ms |
| optional-join-large-small | 1.4 ms | 1.76 s | 15.8 ms | 4.58 s | 626.4 ms | 2.2 ms | 2.1 ms | 1.4 ms | 1.8 ms |
| optional-join-large-large | 8.0 ms | 1.86 s | 15.8 ms | 2.01 s | 608.9 ms | 3.9 ms | 9.3 ms | 8.9 ms | 7.8 ms |
| optional-join-2-large-large-with-large-result | 5.0 ms | 359.0 ms | 7.7 ms | 208.2 ms | 112.5 ms | 3.4 ms | 5.8 ms | 6.0 ms | 5.0 ms |
| optional-join-2-large-large-with-small-join-result-1 | 2.4 ms | 113.2 ms | 7.3 ms | 112.3 ms | 35.3 ms | 1.7 ms | 2.5 ms | 2.3 ms | 2.5 ms |
| optional-join-2-large-large-with-small-join-result-2 | 3.4 ms | 295.6 ms | 8.1 ms | 221.6 ms | 77.2 ms | 1.7 ms | 3.1 ms | 2.6 ms | 2.8 ms |
| optional-join-3-star-1 | 5.8 ms | 1.08 s | 12.8 ms | 667.8 ms | 344.3 ms | 6.2 ms | 7.7 ms | 5.4 ms | 5.8 ms |
| optional-join-3-star-2 | 5.9 ms | 443.4 ms | 10.2 ms | 368.9 ms | 146.0 ms | 4.6 ms | 7.2 ms | 6.0 ms | 6.7 ms |
| optional-join-3-chain-1 | 5.8 ms | 522.7 ms | 13.1 ms | 317.6 ms | 147.3 ms | 3.4 ms | 6.8 ms | 7.8 ms | 6.0 ms |
| optional-join-3-chain-2 | 7.1 ms | 509.5 ms | 19.1 ms | 497.0 ms | 144.9 ms | 5.8 ms | 7.7 ms | 8.0 ms | 9.1 ms |
| minus-join-small-large | 1.6 ms | 417.3 ms | 8.8 ms | 323.3 ms | 125.2 ms | 2.4 ms | 1.4 ms | 1.5 ms | 1.7 ms |
| minus-join-large-small | 1.3 ms | 119.0 ms | 16.7 ms | 224.9 ms | 122.0 ms | 2.1 ms | 1.4 ms | 1.3 ms | 1.6 ms |
| minus-join-large-large | 7.3 ms | 218.3 ms | 15.3 ms | 285.4 ms | 99.9 ms | 3.3 ms | 6.8 ms | 7.2 ms | 7.8 ms |
| minus-join-2-large-large-with-large-result | 5.8 ms | 397.2 ms | 10.9 ms | 316.4 ms | 64.4 ms | 3.2 ms | 4.6 ms | 7.7 ms | 5.0 ms |
| minus-join-2-large-large-with-small-join-result-1 | 5.3 ms | 46.7 ms | 4.9 ms | 61.3 ms | 18.3 ms | 1.7 ms | 5.9 ms | 2.9 ms | 3.1 ms |
| minus-join-2-large-large-with-small-join-result-2 | 2.6 ms | 26.3 ms | 7.2 ms | 54.9 ms | 19.0 ms | 1.7 ms | 3.0 ms | 3.1 ms | 2.9 ms |
| minus-join-3-star-1 | 5.9 ms | 464.1 ms | 9.8 ms | 201.1 ms | 118.4 ms | 6.2 ms | 6.6 ms | 5.8 ms | 6.1 ms |
| minus-join-3-star-2 | 5.9 ms | 352.2 ms | 9.4 ms | 164.7 ms | 89.3 ms | 3.6 ms | 6.3 ms | 6.2 ms | 6.6 ms |
| minus-join-3-chain-1 | 5.4 ms | 717.4 ms | 16.6 ms | 432.4 ms | 159.2 ms | 3.5 ms | 6.0 ms | 7.0 ms | 6.5 ms |
| minus-join-3-chain-2 | 7.0 ms | 335.4 ms | 20.3 ms | 227.9 ms | 115.9 ms | 4.0 ms | 8.5 ms | 7.4 ms | 7.6 ms |
| exists-join-small-large | 1.2 ms | 8.0 ms | 7.0 ms | 15.1 ms | 29.2 ms | 2.2 ms | 1.4 ms | 1.4 ms | 1.3 ms |
| exists-join-large-small | 1.1 ms | 1.77 s | 8.3 ms | 2.27 s | 3.72 s | 2.1 ms | 1.4 ms | 1.2 ms | 1.3 ms |
| exists-join-large-large | 6.7 ms | 1.78 s | 10.3 ms | 2.35 s | 3.72 s | 3.8 ms | 7.7 ms | 7.8 ms | 7.1 ms |
| exists-join-2-large-large-with-large-result | 5.1 ms | 309.0 ms | 7.6 ms | 316.0 ms | 505.4 ms | 4.1 ms | 4.9 ms | 5.1 ms | 4.9 ms |
| exists-join-2-large-large-with-small-join-result-1 | 2.6 ms | 130.0 ms | 5.2 ms | 111.4 ms | 177.0 ms | 1.8 ms | 2.4 ms | 2.8 ms | 2.6 ms |
| exists-join-2-large-large-with-small-join-result-2 | 2.1 ms | 312.7 ms | 4.9 ms | 304.2 ms | 475.4 ms | 2.1 ms | 2.1 ms | 2.5 ms | 2.2 ms |
| exists-join-3-star-1 | 5.5 ms | 1.08 s | 22.4 ms | 966.6 ms | 611.6 ms | 3.7 ms | 5.2 ms | 5.6 ms | 5.9 ms |
| exists-join-3-star-2 | 6.4 ms | 555.5 ms | 13.9 ms | 270.2 ms | 589.4 ms | 4.0 ms | 6.3 ms | 5.9 ms | 5.9 ms |
| exists-join-3-chain-1 | 6.1 ms | 476.5 ms | 15.0 ms | 228.5 ms | 594.0 ms | 3.6 ms | 7.1 ms | 5.7 ms | 5.3 ms |
| exists-join-3-chain-2 | 7.7 ms | timeout | 27.1 ms | 305.0 ms | 626.2 ms | 4.5 ms | 8.2 ms | 9.0 ms | 7.7 ms |
| union-no-constraint | 1.2 ms | 146.1 ms | 3.0 ms | 95.2 ms | 163.8 ms | 1.1 ms | 1.2 ms | 1.2 ms | 1.0 ms |
| union-constraint-from-star | 7.3 ms | 466.6 ms | 9.5 ms | 860.9 ms | 202.3 ms | 3.1 ms | 6.8 ms | 6.7 ms | 9.5 ms |
| union-constraint-small-join | 2.6 ms | 450.2 ms | 7.5 ms | 40.2 ms | 34.7 ms | 1.5 ms | 2.4 ms | 2.5 ms | 3.0 ms |
| union-constraint-large-join | 6.5 ms | 557.4 ms | 8.3 ms | 861.9 ms | 238.2 ms | 2.9 ms | 6.3 ms | 9.4 ms | 6.4 ms |
| union-constraint-filter-restrictive | 1.0 ms | 1.88 s | 8.1 ms | 61.5 ms | 158.8 ms | 3.8 ms | 1.1 ms | 1.1 ms | 1.0 ms |
| multicolumn-join-small | 1.0 ms | 7.7 ms | 5.1 ms | 6.7 ms | 11.8 ms | 4.1 ms | 1.1 ms | 1.1 ms | 1.0 ms |
| multicolumn-join-large | 1.8 ms | 37.9 ms | 3.9 ms | 17.5 ms | 24.3 ms | 3.4 ms | 2.1 ms | 2.1 ms | 2.2 ms |
| group-by-count-object-high-multiplicity | 0.9 ms | 8.8 ms | 2.3 ms | 89.7 ms | 45.8 ms | 2.2 ms | 0.9 ms | 1.0 ms | 0.9 ms |
| group-by-count-object-low-multiplicity | 7.5 ms | 71.5 ms | 3.7 ms | 351.3 ms | 134.6 ms | 4.6 ms | 5.5 ms | 3.9 ms | 3.1 ms |
| group-by-count-object-wrong-sort-order | 4.5 ms | 151.4 ms | 8.0 ms | 123.3 ms | 95.2 ms | 6.4 ms | 4.1 ms | 4.1 ms | 3.9 ms |
| group-by-complex-aggregate | 13.0 ms | ~~425.7 ms~~ wrong | ~~9.1 ms~~ wrong | 199.8 ms | ~~229.7 ms~~ wrong | ~~12.3 ms~~ wrong | 8.7 ms | 9.4 ms | 11.3 ms |
| group-by-implicit-numeric-baseline | 1.2 ms | 1.9 ms | 2.4 ms | 7.5 ms | 8.2 ms | 1.4 ms | 1.0 ms | 1.2 ms | 1.0 ms |
| group-by-implicit-numeric-sum | 0.9 ms | 1.5 ms | 2.6 ms | 5.8 ms | 10.2 ms | 1.6 ms | 1.1 ms | 1.0 ms | 1.0 ms |
| group-by-implicit-numeric-min | 0.9 ms | 1.2 ms | 2.4 ms | 5.4 ms | 6.6 ms | 1.2 ms | 1.0 ms | 1.0 ms | 1.4 ms |
| group-by-implicit-numeric-max | 0.8 ms | 1.2 ms | 2.4 ms | 3.4 ms | 5.8 ms | 1.2 ms | 0.9 ms | 0.9 ms | 1.0 ms |
| group-by-implicit-numeric-avg | 1.0 ms | 1.9 ms | 2.4 ms | 6.8 ms | 9.9 ms | 1.3 ms | 0.9 ms | 0.9 ms | 1.5 ms |
| group-by-implicit-string-baseline | 0.9 ms | 18.2 ms | 1.7 ms | 586.6 ms | 28.1 ms | 1.0 ms | 0.9 ms | 0.9 ms | 1.5 ms |
| group-by-implicit-string-min | 19.9 ms | 70.6 ms | ~~2.3 ms~~ wrong | 118.3 ms | 118.4 ms | 9.2 ms | 19.6 ms | 19.0 ms | 20.4 ms |
| group-by-implicit-string-max | 21.2 ms | ~~53.8 ms~~ wrong | ~~2.4 ms~~ wrong | 107.4 ms | 111.9 ms | ~~5.6 ms~~ wrong | 21.7 ms | 21.2 ms | 22.8 ms |
| group-by-string-groupconcat | 55.8 ms | 92.5 ms | 138.3 ms | 184.1 ms | 244.8 ms | 25.9 ms | 52.8 ms | 62.5 ms | 57.1 ms |
| distinct-count-object-high-multiplicity | 2.2 ms | 7.8 ms | 2.4 ms | 11.7 ms | 26.7 ms | 1.9 ms | 2.3 ms | 2.1 ms | 2.0 ms |
| distinct-count-object-low-multiplicity | 2.5 ms | 21.6 ms | 2.8 ms | 93.9 ms | 45.7 ms | 1.5 ms | 2.5 ms | 2.3 ms | 2.8 ms |
| distinct-count-object-wrong-sort-order | 5.3 ms | 150.5 ms | 6.1 ms | 72.3 ms | 92.6 ms | 6.1 ms | 2.6 ms | 2.8 ms | 4.5 ms |
| transitive-path-plus | 7.3 ms | 129.3 ms | 89.8 ms | 322.4 ms | 171.8 ms | 10.0 ms | 7.3 ms | 6.8 ms | 7.0 ms |
| transitive-path-plus-fixed-subject | 1.3 ms | 1.6 ms | 2.4 ms | 5.0 ms | 8.0 ms | 2.0 ms | 1.2 ms | 1.8 ms | 1.1 ms |
| transitive-path-large-join-and-plus | 7.3 ms | 163.6 ms | 51.8 ms | 139.0 ms | 127.3 ms | 9.6 ms | 6.4 ms | 7.7 ms | 6.5 ms |
| transitive-path-small-join-and-plus | 6.7 ms | 133.1 ms | 43.3 ms | 99.3 ms | 99.6 ms | 9.1 ms | 7.5 ms | 6.8 ms | 6.2 ms |
| regex-3-contains | 3.3 ms | 60.4 ms | 116.5 ms | 75.1 ms | 158.0 ms | 6.2 ms | 3.2 ms | 3.5 ms | 3.8 ms |
| regex-3-fixed | 4.0 ms | 50.8 ms | 116.9 ms | 109.1 ms | 112.6 ms | 3.4 ms | 3.1 ms | 4.5 ms | 3.1 ms |
| regex-3 | 4.9 ms | 49.3 ms | 117.5 ms | 106.1 ms | 113.5 ms | 4.6 ms | 3.6 ms | 4.6 ms | 4.6 ms |
| regex-prefix-1 | 3.1 ms | 58.6 ms | 2.4 ms | 81.8 ms | 104.4 ms | 3.6 ms | 2.8 ms | 2.9 ms | 3.6 ms |
| regex-prefix-2 | 2.9 ms | 51.7 ms | 2.2 ms | 84.8 ms | 105.2 ms | 2.9 ms | 2.7 ms | 2.6 ms | 3.0 ms |
| regex-prefix-3 | 2.9 ms | 49.9 ms | 2.8 ms | 78.3 ms | 108.3 ms | 2.9 ms | 2.6 ms | 2.8 ms | 2.8 ms |
| strlen | 3.2 ms | 49.2 ms | 113.7 ms | 74.7 ms | 147.4 ms | 3.2 ms | 2.8 ms | 2.8 ms | 3.0 ms |
| strbefore | 3.1 ms | 55.4 ms | 122.6 ms | 84.9 ms | 176.2 ms | 13.8 ms | 2.8 ms | 3.1 ms | 3.3 ms |
| strafter | 3.1 ms | 54.1 ms | 123.5 ms | 88.9 ms | 165.0 ms | 13.4 ms | 2.8 ms | 3.0 ms | 2.7 ms |
| strstarts | 3.0 ms | 50.6 ms | 116.2 ms | 90.5 ms | 168.7 ms | 3.7 ms | 2.6 ms | 3.2 ms | 2.7 ms |
| strends | 3.1 ms | 52.0 ms | 114.1 ms | 100.0 ms | 150.1 ms | 3.5 ms | 2.8 ms | 5.2 ms | 2.8 ms |
| result-size-tiny | 1.0 ms | 1.3 ms | 4.1 ms | 5.1 ms | 5.9 ms | 1.4 ms | 1.0 ms | 1.0 ms | 0.9 ms |
| result-size-small | 1.4 ms | 5.7 ms | 9.0 ms | 19.2 ms | 14.0 ms | 2.1 ms | 1.5 ms | 1.6 ms | 1.5 ms |
| result-size-medium | 51.7 ms | 390.8 ms | 639.4 ms | 869.0 ms | 343.8 ms | 97.3 ms | 45.7 ms | 52.3 ms | 53.8 ms |
| result-size-large | 248.7 ms | 2.04 s | 3.32 s | 4.95 s | 2.04 s | 453.8 ms | 256.1 ms | 264.1 ms | 262.3 ms |
| result-size-xlarge | 380.2 ms | 2.06 s | 3.34 s | 4.76 s | 1.63 s | 364.8 ms | 385.0 ms | 405.6 ms | 389.8 ms |
| numeric-baseline | 2.3 ms | 2.8 ms | 3.5 ms | 5.5 ms | 7.5 ms | 3.3 ms | 2.6 ms | 2.3 ms | 2.1 ms |
| numeric-abs | 2.0 ms | 2.0 ms | 3.4 ms | 7.0 ms | 8.8 ms | 3.4 ms | 2.1 ms | 2.0 ms | 2.0 ms |
| numeric-ceil | 1.4 ms | 2.0 ms | 3.1 ms | 4.9 ms | 8.8 ms | 1.7 ms | 1.6 ms | 1.5 ms | 1.3 ms |
| numeric-floor | 1.3 ms | 1.3 ms | 3.3 ms | 3.4 ms | 5.4 ms | 3.5 ms | 1.3 ms | 1.3 ms | 1.4 ms |
| numeric-round | 1.0 ms | 1.7 ms | 2.7 ms | 2.9 ms | 4.1 ms | 1.5 ms | 1.5 ms | 1.0 ms | 1.2 ms |
| numeric-add | 1.0 ms | 1.5 ms | 2.6 ms | 3.4 ms | 6.1 ms | 1.5 ms | 1.1 ms | 1.0 ms | 1.1 ms |
| numeric-greater | 1.1 ms | 1.3 ms | ~~2.8 ms~~ wrong | 3.7 ms | 6.6 ms | ~~1.4 ms~~ wrong | 1.0 ms | 0.9 ms | 1.0 ms |
| filter-few-results | 1.0 ms | 1.41 s | 9.6 ms | 38.6 ms | 75.7 ms | 2.7 ms | 1.0 ms | 1.0 ms | 0.9 ms |
| filter-many-results | 1.1 ms | 1.45 s | 21.3 ms | 721.9 ms | 119.1 ms | 2.9 ms | 1.0 ms | 0.9 ms | 1.2 ms |
| filter-language-en | 3.8 ms | 62.2 ms | 2.5 ms | 124.8 ms | 25.3 ms | 3.6 ms | 3.1 ms | 3.4 ms | 3.6 ms |
| date-year | 0.9 ms | 1.8 ms | 1.8 ms | 13.6 ms | 6.5 ms | 1.5 ms | 1.0 ms | 1.0 ms | 1.0 ms |
| date-month | 1.0 ms | 1.3 ms | 1.7 ms | 5.8 ms | 4.6 ms | 1.3 ms | 0.9 ms | 0.9 ms | 0.9 ms |
| date-day | 0.9 ms | 1.1 ms | 1.5 ms | 5.0 ms | 6.1 ms | 1.3 ms | 0.9 ms | 0.9 ms | 1.0 ms |
| number-of-triples | 0.9 ms | 341.7 ms | 1.3 ms | 1.38 s | 328.9 ms | 1.1 ms | 0.8 ms | 0.9 ms | 0.9 ms |
| number-of-subjects | 0.8 ms | 440.8 ms | 1.2 ms | 1.77 s | 373.4 ms | 2.0 ms | 0.8 ms | 0.9 ms | 0.9 ms |
| number-of-predicates | 0.8 ms | 380.3 ms | 1.2 ms | 1.08 s | 304.4 ms | 1.0 ms | 0.9 ms | 0.9 ms | 1.0 ms |
| number-of-objects | 0.9 ms | 533.0 ms | ~~1.2 ms~~ wrong | 3.05 s | 348.8 ms | 2.5 ms | 1.0 ms | 0.9 ms | 0.9 ms |
| number-of-literals | 1.2 ms | 2.52 s | ~~5.1 ms~~ wrong | 1.80 s | 200.3 ms | 1.1 ms | 0.9 ms | 0.9 ms | 0.9 ms |
| number-of-blank-nodes | 1.3 ms | 2.14 s | 1.6 ms | 1.30 s | 148.0 ms | 1.0 ms | 0.9 ms | 0.8 ms | 0.9 ms |

</details>

Queries where engines disagree (row count, or the value of a one-row answer):

- group-by-complex-aggregate: oxigraph, qlever, graphdb, maplib differ (oxigraph: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, qlever: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, graphdb: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http, maplib: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http; majority: ['http://publications.europa.eu/resource/authority/country/NOR', '117377', 'http)
- group-by-implicit-string-min: qlever differ (qlever: ['-1']; majority: ['"466,885 ""Snarvei"""'])
- group-by-implicit-string-max: oxigraph, qlever, maplib differ (oxigraph: ['Øysteinstul track 2 (SP2-O)'], qlever: ['YTTERHEI'], maplib: ['Øysteinstul track 2 (SP2-O)']; majority: ['Landsomfattende LPS - korrigert fra associated positioning system'])
- numeric-greater: qlever, maplib differ (qlever: ['958'], maplib: ['958']; majority: ['None'])
- number-of-objects: qlever differ (qlever: ['467289']; majority: ['467302'])
- number-of-literals: qlever differ (qlever: ['281721']; majority: ['311870'])

Same rows in the same order, tripletrail-tune-a against tripletrail: 102 of 102 queries.

Same rows in the same order, tripletrail-tune-b against tripletrail: 102 of 102 queries.

Same rows in the same order, tripletrail-tune-c against tripletrail: 102 of 102 queries.
