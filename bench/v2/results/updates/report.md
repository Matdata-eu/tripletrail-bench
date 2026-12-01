# Update throughput by update size

Batches of held-out triples of the dataset sent one at a time as INSERT DATA, then the same batches as DELETE DATA (#496). Cells: microseconds per triple over all batches of that size, with the median batch time in ms in brackets; `!` marks a failed update or a count check that did not match. Derive: INSERT { } WHERE { } minting one node (3 triples plus one per type of the subject) per row, then DELETE WHERE, in ms.

## bsbm-28480 (8,246,418 triples in the base data)

| | tripletrail | oxigraph | jena | graphdb |
|---|---:|---:|---:|---:|
| load (s) | 3.276 | 13.868 | 40.081 | 44.782 |
| insert 10 | 442 (4.33) | 179 (1.64) | 4,591 (44.6) | 3,774 (35.2) |
| insert 100 | 65.9 (6.48) | 34.8 (3.22) | 874 (86.7) | 668 (68.5) |
| insert 1,000 | 29.4 (28.4) | 19.4 (19.8) | 229 (232) | 432 (432) |
| insert 10,000 | 13.7 (139) | 12.4 (131) | 121 (1,214) | 175 (1,567) |
| insert 100,000 | 14.1 (1,434) | 14.4 (1,439) | 82.8 (8,254) | 61.4 (6,114) |
| insert 1,000,000 | 5.42 (5,422) |  ()! | 54.6 (54,601) | 29.9 (29,859) |
| delete 10 | 415 (4.14) | 238 (2.39) | 3,582 (36.6) | 2,598 (26.9) |
| delete 100 | 63.9 (6.32) | 26.5 (2.26) | 683 (67.2) | 389 (41.0) |
| delete 1,000 | 23.6 (23.5) | 15.8 (17.8) | 200 (195) | 200 (205) |
| delete 10,000 | 12.4 (127) | 6.82 (67.8) | 118 (1,176) | 67.5 (663) |
| delete 100,000 | 10.5 (1,061) | 9.13 (918) | 78.4 (7,861) | 28.8 (2,897) |
| delete 1,000,000 | 5.92 (5,919) |  ()! | 53.1 (53,106) | 18.3 (18,272) |
| derive-1000 (760 rows) | 100 / 34.0 | 71.5 / 37.7 | 221 / 106 | 157 / 55.5 |
| derive-10000 (10,998 rows) | 876 / 337 | 796 / 618 | 1,069 / 744 | 729 / 387 |
| derive-100000 (39,528 rows) | 1,031 / 1,102 | 3,547 / 2,410 | 3,722 / 2,751 | 1,911 / 1,099 |
| store after (MB) | 898 | 2,013 | 13,372 | 2,786 |
