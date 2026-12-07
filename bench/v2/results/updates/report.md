# Update throughput by update size

Batches of held-out triples of the dataset sent one at a time as INSERT DATA, then the same batches as DELETE DATA (#496). Cells: microseconds per triple over all batches of that size, with the median batch time in ms in brackets; `!` marks a failed update or a count check that did not match. Derive: INSERT { } WHERE { } minting one node (3 triples plus one per type of the subject) per row, then DELETE WHERE, in ms.

## bsbm-28480 (8,246,418 triples in the base data)

| | tripletrail | oxigraph | jena | graphdb |
|---|---:|---:|---:|---:|
| load (s) | 3.244 | 10.1 | 35.058 | 54.926 |
| insert 10 | 162 (1.57) | 97.3 (0.93) | 1,756 (16.1) | 2,235 (19.7) |
| insert 100 | 26.0 (2.58) | 19.0 (1.75) | 366 (36.8) | 444 (44.1) |
| insert 1,000 | 12.2 (12.0) | 9.00 (8.63) | 154 (150) | 392 (394) |
| insert 10,000 | 9.26 (92.4) | 10.0 (96.9) | 101 (1,008) | 165 (1,596) |
| insert 100,000 | 12.2 (1,235) | 15.2 (1,518) | 69.2 (6,928) | 67.8 (6,768) |
| insert 1,000,000 | 4.88 (4,884) |  ()! | 48.4 (48,432) | 37.0 (37,006) |
| delete 10 | 151 (1.51) | 96.1 (0.91) | 1,391 (13.5) | 1,456 (14.5) |
| delete 100 | 25.1 (2.53) | 15.0 (1.45) | 278 (27.2) | 384 (37.9) |
| delete 1,000 | 9.96 (10.0) | 5.57 (5.33) | 139 (136) | 172 (172) |
| delete 10,000 | 7.91 (81.6) | 7.15 (71.9) | 93.8 (940) | 66.5 (662) |
| delete 100,000 | 8.74 (872) | 9.61 (965) | 67.1 (6,693) | 35.9 (3,631) |
| delete 1,000,000 | 4.78 (4,784) |  ()! | 46.7 (46,690) | 26.3 (26,264) |
| derive-1000 (760 rows) | 73.0 / 14.0 | 43.2 / 42.4 | 168 / 71.3 | 144 / 47.7 |
| derive-10000 (10,998 rows) | 746 / 246 | 722 / 583 | 884 / 618 | 668 / 331 |
| derive-100000 (39,528 rows) | 853 / 810 | 3,283 / 2,249 | 3,098 / 2,259 | 1,753 / 950 |
| store after (MB) | 898 | 2,013 | 13,372 | 2,786 |
