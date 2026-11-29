# Update throughput by update size

Batches of held-out triples of the dataset sent one at a time as INSERT DATA, then the same batches as DELETE DATA (#496). Cells: microseconds per triple over all batches of that size, with the median batch time in ms in brackets; `!` marks a failed update or a count check that did not match. Derive: INSERT { } WHERE { } minting one node (3 triples plus one per type of the subject) per row, then DELETE WHERE, in ms.

## bsbm-28480 (8,246,418 triples in the base data)

| | tripletrail | oxigraph | jena | graphdb |
|---|---:|---:|---:|---:|
| load (s) | 3.242 | 11.214 | 43.691 | 45.468 |
| insert 10 | 181 (1.65) | 107 (1.04) | 1,795 (16.7) | 2,410 (20.5) |
| insert 100 | 27.1 (2.67) | 19.9 (1.88) | 387 (38.4) | 748 (73.7) |
| insert 1,000 | 13.1 (13.2) | 9.26 (8.78) | 172 (168) | 337 (353) |
| insert 10,000 | 10.1 (106) | 10.8 (106) | 110 (1,110) | 161 (1,584) |
| insert 100,000 | 13.4 (1,339) | 14.2 (1,386) | 77.6 (7,796) | 60.7 (6,049) |
| insert 1,000,000 | 5.27 (5,269) |  ()! | 52.8 (52,801) | 32.4 (32,442) |
| delete 10 | 154 (1.52) | 110 (1.02) | 1,338 (13.3) | 1,441 (14.1) |
| delete 100 | 25.4 (2.48) | 15.6 (1.50) | 296 (29.1) | 217 (21.2) |
| delete 1,000 | 10.8 (11.1) | 6.95 (6.70) | 153 (151) | 92.3 (89.7) |
| delete 10,000 | 10.4 (105) | 6.66 (66.3) | 104 (1,043) | 60.0 (604) |
| delete 100,000 | 10.2 (1,023) | 8.66 (860) | 73.3 (7,367) | 25.6 (2,439) |
| delete 1,000,000 | 5.78 (5,778) |  ()! | 51.4 (51,367) | 18.9 (18,909) |
| derive-1000 (760 rows) | 76.2 / 17.1 | 46.4 / 41.0 | 175 / 98.2 | 134 / 51.3 |
| derive-10000 (10,998 rows) | 798 / 376 | 884 / 587 | 1,112 / 762 | 690 / 361 |
| derive-100000 (39,528 rows) | 941 / 1,006 | 3,769 / 2,368 | 3,943 / 2,796 | 1,914 / 1,116 |
| store after (MB) | 898 | 2,013 | 13,372 | 2,786 |
