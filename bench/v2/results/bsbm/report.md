# BSBM results

Berlin SPARQL Benchmark with the official bsbmtools 0.2 test driver (seed 808080, single client). QMpH = query mixes per hour (higher is better); per-template times are AQET in ms (lower is better), measured at the client. A result-count column that differs between engines marks a template where an engine answers differently.

## bsbm-2785 (2,785 products, 952,930 triples)

50 timed query mixes after 10 warm-up mixes.

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 0.596 | 4.496 | 2.539 | 5.926 | 13.888 | 0.502 |
| QMpH explore | 79,707 | 41,744 | 4,336 * | 6,210 | 25,110 | 4,788 * |
| QMpH bi | 31,487 | 646 | 11,329 | 3,148 | 3,918 | 10,530 * |
| QMpH update | 44,301 | 28,476 | n/a | 6,124 | 12,010 | 2,027 * |

\* maplib: BI Q5 skipped: maplib 0.22.0 rejects GROUP BY on a variable its subquery does not bind
\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 1.1 | 1.7 | 13.2 | 4.7 | 4.0 | 10.8 | same |
| Q2 | 1.8 | 2.5 | 22.2 | 6.5 | 5.5 | 55.7 | same |
| Q3 | 1.2 | 2.0 | 23.7 | 4.8 | 4.3 | 14.4 | same |
| Q4 | 1.2 | 2.1 | 44.2 | 4.7 | 4.9 | 20.3 | same |
| Q5 | 2.1 | 12.8 | 36.2 | 231 | 10.1 | 25.2 | same |
| Q7 | 1.5 | 3.0 | 63.5 | 5.2 | 5.5 | 43.3 | same |
| Q8 | 1.4 | 2.4 | 41.7 | 5.0 | 4.9 | 37.4 | same |
| Q9 | 0.6 | 1.1 | skipped | 1.5 | 3.8 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 1.5 | 2.0 | 94.9 | 4.3 | 4.8 | 18.4 | same |
| Q11 | 0.9 | 1.3 | 6.7 | 3.7 | 4.0 | 24.8 | same |
| Q12 | 1.0 | 1.2 | skipped | 2.2 | 4.7 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 4.0 | 85.8 | 9.8 | 178 | 28.1 | 20.7 | same |
| Q2 | 2.3 | 2156 | 38.4 | 336 | 307 | 15.5 | same |
| Q3 | 13.6 | 311 | 11.5 | 136 | 36.5 | 21.5 | same |
| Q4 | 21.9 | 64.9 | 43.0 | 62.7 | 91.7 | 23.6 | same |
| Q5 | 2.9 | 6.7 | 12.4 | 5.8 | 6.9 | skipped | same |
| Q6 | 11.6 | 27.7 | 26.3 | 13.6 | 25.9 | 46.9 | same |
| Q7 | 1.4 | 327 | 7.3 | 3.4 | 3.7 | 14.1 | same |
| Q8 | 3.7 | 8.0 | 11.2 | 7.9 | 7.8 | 21.0 | same |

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
