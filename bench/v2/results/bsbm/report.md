# BSBM results

Berlin SPARQL Benchmark with the official bsbmtools 0.2 test driver (seed 808080, single client). QMpH = query mixes per hour (higher is better); per-template times are AQET in ms (lower is better), measured at the client. A result-count column that differs between engines marks a template where an engine answers differently.

## bsbm-2785 (2,785 products, 952,930 triples)

50 timed query mixes after 10 warm-up mixes.

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 0.605 | 4.303 | 2.387 | 5.677 | 12.863 | 0.458 |
| QMpH explore | 85,496 | 37,804 | 4,416 * | 6,477 | 27,210 | 20,872 * |
| QMpH bi | 32,648 | 646 | 13,201 | 3,093 | 6,080 | 20,522 * |
| QMpH update | 45,450 | 29,198 | n/a | 6,466 | 10,881 | 11,437 * |

\* maplib: BI Q5 skipped: maplib 0.22.0 rejects GROUP BY on a variable its subquery does not bind
\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 1.0 | 1.8 | 12.3 | 1.7 | 3.7 | 4.1 | same |
| Q2 | 1.7 | 2.7 | 20.6 | 3.8 | 4.9 | 5.5 | same |
| Q3 | 1.1 | 2.3 | 22.2 | 2.0 | 4.2 | 2.9 | same |
| Q4 | 1.2 | 2.4 | 42.6 | 2.1 | 4.4 | 5.7 | same |
| Q5 | 2.0 | 15.2 | 33.8 | 242 | 9.1 | 5.6 | same |
| Q7 | 1.5 | 3.4 | 64.0 | 3.0 | 5.2 | 15.4 | same |
| Q8 | 1.4 | 2.6 | 40.3 | 2.5 | 4.5 | 15.2 | same |
| Q9 | 0.6 | 1.0 | skipped | 1.4 | 3.4 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 1.4 | 2.2 | 96.9 | 2.0 | 4.6 | 3.2 | same |
| Q11 | 0.8 | 1.5 | 6.5 | 1.5 | 3.6 | 6.5 | same |
| Q12 | 0.9 | 1.4 | skipped | 2.1 | 4.3 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 3.8 | 86.0 | 8.3 | 191 | 36.1 | 11.4 | same |
| Q2 | 2.2 | 2149 | 34.6 | 338 | 106 | 11.9 | same |
| Q3 | 13.4 | 312 | 9.0 | 137 | 34.0 | 9.8 | same |
| Q4 | 21.1 | 67.9 | 41.4 | 65.3 | 150 | 14.6 | same |
| Q5 | 2.7 | 6.7 | 10.5 | 5.7 | 8.3 | skipped | same |
| Q6 | 11.3 | 28.4 | 21.3 | 13.4 | 27.1 | 22.8 | same |
| Q7 | 1.3 | 330 | 5.8 | 3.1 | 4.1 | 4.2 | same |
| Q8 | 3.5 | 9.0 | 9.0 | 8.3 | 9.3 | 8.4 | same |

## bsbm-28480 (28,480 products, 9,609,918 triples)

50 timed query mixes after 10 warm-up mixes.

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 3.797 | 12.818 | 13.909 | 44.326 | 50.154 | 4.264 |
| QMpH explore | 56,983 | 13,197 | 4,410 * | 1,911 | 18,047 | 3,294 * |
| QMpH bi | 16,463 | 52 | 3,498 | 216 | 611 | 9,442 * |
| QMpH update | 38,581 | 12,728 | n/a | 1,670 | 10,718 | 718 * |

\* maplib: BI Q5 skipped: maplib 0.22.0 rejects GROUP BY on a variable its subquery does not bind
\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 1.2 | 6.3 | 12.8 | 3.0 | 4.2 | 82.3 | same |
| Q2 | 1.9 | 3.1 | 19.5 | 5.1 | 5.6 | 54.4 | same |
| Q3 | 1.3 | 8.8 | 23.1 | 3.4 | 4.9 | 84.6 | same |
| Q4 | 1.4 | 8.0 | 49.5 | 4.4 | 5.3 | 161 | same |
| Q5 | 8.4 | 93.0 | 19.4 | 896 | 35.1 | 24.9 | same |
| Q7 | 1.9 | 3.5 | 68.0 | 4.4 | 6.0 | 54.3 | same |
| Q8 | 1.6 | 2.8 | 40.9 | 3.3 | 5.1 | 35.8 | same |
| Q9 | 0.7 | 1.2 | skipped | 1.3 | 4.1 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 1.7 | 2.8 | 101 | 2.6 | 5.3 | 26.9 | same |
| Q11 | 1.0 | 1.5 | 6.9 | 2.1 | 4.2 | 32.8 | same |
| Q12 | 0.9 | 1.5 | skipped | 1.9 | 4.7 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 28.9 | 1027 | 29.5 | 6464 | 131 | 31.1 | same |
| Q2 | 5.1 | 25833 | 313 | 4173 | 2613 | 21.3 | same |
| Q3 | 63.4 | 4294 | 49.3 | 1571 | 235 | 34.4 | same |
| Q4 | 37.0 | 150 | 87.0 | 156 | 166 | 26.5 | same |
| Q5 | 4.3 | 11.1 | 16.7 | 10.4 | 8.0 | skipped | same |
| Q6 | 12.3 | 30.5 | 31.5 | 16.0 | 20.8 | 46.6 | same |
| Q7 | 1.5 | 5877 | 16.7 | 5.6 | 4.0 | 14.6 | same |
| Q8 | 5.2 | 14.7 | 18.8 | 13.6 | 7.9 | 21.5 | same |
