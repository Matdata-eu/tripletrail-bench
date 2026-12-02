# Update throughput by update size

Batches of held-out triples of the dataset sent one at a time as INSERT DATA, then the same batches as DELETE DATA (#496). Cells: microseconds per triple over all batches of that size, with the median batch time in ms in brackets; `!` marks a failed update or a count check that did not match. Derive: INSERT { } WHERE { } minting one node (3 triples plus one per type of the subject) per row, then DELETE WHERE, in ms.

## bsbm-28480 (8,246,418 triples in the base data)

| | tripletrail | oxigraph | jena | graphdb |
|---|---:|---:|---:|---:|
| load (s) | 3.325 | 10.89 | 38.575 | 43.556 |
| insert 10 | 404 (4.05) | 199 (1.92) | 4,604 (44.9) | 3,405 (32.6) |
| insert 100 | 65.0 (6.40) | 30.8 (2.76) | 863 (85.3) | 817 (78.6) |
| insert 1,000 | 26.8 (26.5) | 21.4 (20.9) | 231 (234) | 405 (395) |
| insert 10,000 | 11.0 (118) | 11.1 (107) | 124 (1,235) | 164 (1,582) |
| insert 100,000 | 13.5 (1,366) | 13.3 (1,322) | 82.2 (8,217) | 63.5 (6,369) |
| insert 1,000,000 | 5.32 (5,321) |  ()! | 55.2 (55,173) | 32.3 (32,347) |
| delete 10 | 384 (3.96) | 213 (2.16) | 3,716 (37.5) | 3,149 (28.3) |
| delete 100 | 63.0 (6.04) | 27.9 (2.54) | 683 (67.6) | 567 (47.6) |
| delete 1,000 | 22.7 (22.6) | 8.82 (7.30) | 202 (198) | 167 (184) |
| delete 10,000 | 10.9 (108) | 7.19 (66.4) | 116 (1,163) | 70.7 (706) |
| delete 100,000 | 10.5 (1,043) | 8.66 (866) | 78.8 (7,891) | 30.3 (2,968) |
| delete 1,000,000 | 5.69 (5,690) |  ()! | 53.4 (53,357) | 20.5 (20,528) |
| derive-1000 (760 rows) | 88.8 / 32.4 | 70.2 / 37.4 | 263 / 137 | 153 / 52.3 |
| derive-10000 (10,998 rows) | 905 / 330 | 775 / 611 | 1,060 / 731 | 695 / 306 |
| derive-100000 (39,528 rows) | 983 / 1,085 | 3,428 / 2,318 | 3,757 / 2,692 | 1,735 / 913 |
| store after (MB) | 898 | 2,013 | 13,372 | 2,786 |
