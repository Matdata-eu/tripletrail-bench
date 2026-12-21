# Update throughput by update size

Batches of held-out triples of the dataset sent one at a time as INSERT DATA, then the same batches as DELETE DATA (#496). Cells: microseconds per triple over all batches of that size, with the median batch time in ms in brackets; `!` marks a failed update or a count check that did not match. Derive: INSERT { } WHERE { } minting one node (3 triples plus one per type of the subject) per row, then DELETE WHERE, in ms.

## bsbm-28480 (8,246,418 triples in the base data)

| | tripletrail | oxigraph | jena | graphdb |
|---|---:|---:|---:|---:|
| load (s) | 3.266 | 11.482 | 40.527 | 42.321 |
| insert 10 | 439 (4.28) | 153 (1.50) | 4,745 (45.2) | 5,686 (62.1) |
| insert 100 | 70.1 (6.96) | 36.0 (3.90) | 872 (87.5) | 655 (67.8) |
| insert 1,000 | 30.2 (29.1) | 18.3 (18.9) | 228 (232) | 269 (274) |
| insert 10,000 | 14.0 (139) | 12.0 (126) | 125 (1,242) | 234 (1,913) |
| insert 100,000 | 14.7 (1,488) | 14.1 (1,376) | 84.7 (8,466) | 102 (10,209) |
| insert 1,000,000 | 6.36 (6,364) |  ()! | 55.2 (55,202) | 68.3 (68,328) |
| delete 10 | 416 (4.13) | 226 (2.26) | 3,643 (37.0) | 2,920 (28.8) |
| delete 100 | 65.8 (6.55) | 34.1 (3.47) | 653 (64.5) | 575 (50.2) |
| delete 1,000 | 24.7 (24.8) | 11.4 (9.35) | 199 (203) | 232 (241) |
| delete 10,000 | 14.6 (147) | 7.60 (72.0) | 118 (1,197) | 101 (991) |
| delete 100,000 | 10.2 (1,015) | 9.46 (959) | 78.7 (7,839) | 66.5 (6,464) |
| delete 1,000,000 | 5.29 (5,292) |  ()! | 53.5 (53,474) | 57.9 (57,903) |
| derive-1000 (760 rows) | 91.2 / 33.9 | 47.1 / 39.7 | 195 / 103 | 209 / 76.1 |
| derive-10000 (10,998 rows) | 934 / 317 | 794 / 608 | 1,118 / 754 | 881 / 315 |
| derive-100000 (39,528 rows) | 1,031 / 958 | 3,522 / 2,356 | 3,770 / 2,725 | 1,932 / 966 |
| store after (MB) | 898 | 2,013 | 13,372 | 2,217 |
