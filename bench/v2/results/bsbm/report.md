# BSBM results

Berlin SPARQL Benchmark with the official bsbmtools 0.2 test driver (seed 808080, single client). QMpH = query mixes per hour (higher is better); per-template times are AQET in ms (lower is better), measured at the client. A result-count column that differs between engines marks a template where an engine answers differently.

## bsbm-2785 (2,785 products, 952,930 triples)

50 timed query mixes after 10 warm-up mixes.

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 0.57 | 3.687 | 2.064 | 6.028 | 13.105 | 0.424 |
| QMpH explore | 156,280 | 70,472 | 5,794 * | 5,647 | 42,280 | 11,554 * |
| QMpH bi | 60,859 | 666 | 17,534 | 3,298 | 4,610 | 24,447 * |
| QMpH update | 87,608 | 54,432 | n/a | 7,516 | 21,909 | 4,843 * |

\* maplib: BI Q5 skipped: maplib 0.22.0 rejects GROUP BY on a variable its subquery does not bind
\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 0.6 | 1.0 | 8.7 | 4.1 | 2.9 | 4.4 | same |
| Q2 | 0.8 | 1.4 | 10.5 | 5.9 | 3.0 | 22.2 | same |
| Q3 | 0.6 | 1.2 | 15.5 | 4.1 | 2.7 | 6.2 | same |
| Q4 | 0.6 | 1.2 | 27.6 | 4.4 | 3.2 | 8.0 | same |
| Q5 | 1.0 | 8.1 | 19.7 | 265 | 5.2 | 11.1 | same |
| Q7 | 0.8 | 1.9 | 52.8 | 5.6 | 3.4 | 17.8 | same |
| Q8 | 0.8 | 1.5 | 26.0 | 5.1 | 3.1 | 15.6 | same |
| Q9 | 0.3 | 0.6 | skipped | 1.6 | 2.3 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 0.8 | 1.2 | 96.5 | 4.0 | 3.1 | 7.5 | same |
| Q11 | 0.4 | 0.7 | 3.4 | 3.6 | 2.5 | 12.6 | same |
| Q12 | 0.4 | 0.8 | skipped | 2.2 | 3.4 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 1.8 | 75.2 | 6.1 | 193 | 16.0 | 8.2 | same |
| Q2 | 1.2 | 2128 | 27.8 | 301 | 278 | 7.0 | same |
| Q3 | 6.3 | 305 | 5.7 | 135 | 24.7 | 9.8 | same |
| Q4 | 12.8 | 59.7 | 40.6 | 64.9 | 102 | 10.5 | same |
| Q5 | 1.6 | 4.3 | 6.3 | 6.4 | 4.2 | skipped | same |
| Q6 | 5.5 | 16.6 | 14.7 | 13.9 | 13.9 | 19.6 | same |
| Q7 | 0.8 | 309 | 4.0 | 3.7 | 2.5 | 6.3 | same |
| Q8 | 2.0 | 4.4 | 6.2 | 8.5 | 4.2 | 9.1 | same |

## bsbm-28480 (28,480 products, 9,609,918 triples)

50 timed query mixes after 10 warm-up mixes.

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 4.854 | 13.163 | 13.817 | 41.806 | 49.505 | 4.353 |
| QMpH explore | 46,024 | 13,243 | 4,580 * | 2,003 | 18,231 | 3,342 * |
| QMpH bi | 13,542 | 52 | 3,532 | 211 | 611 | 9,497 * |
| QMpH update | 33,556 | 12,596 | n/a | 1,760 | 9,730 | 715 * |

\* maplib: BI Q5 skipped: maplib 0.22.0 rejects GROUP BY on a variable its subquery does not bind
\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 1.8 | 5.7 | 12.2 | 2.7 | 4.2 | 80.8 | same |
| Q2 | 2.4 | 3.0 | 17.9 | 4.4 | 5.3 | 53.6 | same |
| Q3 | 2.2 | 8.2 | 20.0 | 2.8 | 4.8 | 84.2 | same |
| Q4 | 2.8 | 7.4 | 46.7 | 3.6 | 5.3 | 162 | same |
| Q5 | 8.4 | 94.1 | 18.2 | 856 | 35.0 | 24.2 | same |
| Q7 | 2.9 | 3.6 | 66.1 | 4.0 | 6.1 | 53.1 | same |
| Q8 | 3.5 | 2.8 | 40.4 | 3.0 | 5.1 | 34.8 | same |
| Q9 | 0.7 | 1.2 | skipped | 1.5 | 3.8 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 2.5 | 2.7 | 100 | 2.5 | 5.0 | 26.4 | same |
| Q11 | 1.5 | 1.6 | 6.0 | 2.0 | 4.2 | 31.7 | same |
| Q12 | 1.2 | 1.4 | skipped | 2.2 | 4.9 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 23.4 | 1038 | 28.4 | 6095 | 134 | 30.7 | same |
| Q2 | 17.4 | 25551 | 313 | 4521 | 2603 | 21.1 | same |
| Q3 | 89.7 | 4383 | 47.9 | 1621 | 240 | 34.1 | same |
| Q4 | 35.2 | 149 | 86.6 | 161 | 168 | 26.3 | same |
| Q5 | 4.5 | 12.6 | 16.8 | 10.5 | 8.8 | skipped | same |
| Q6 | 12.6 | 32.2 | 30.2 | 16.1 | 22.2 | 46.5 | same |
| Q7 | 2.1 | 5979 | 16.1 | 5.6 | 3.7 | 14.4 | same |
| Q8 | 5.8 | 13.3 | 17.2 | 13.8 | 10.2 | 21.9 | same |
