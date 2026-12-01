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
| load (s) | 3.837 | 11.093 | 13.313 | 46.9 | 60.318 | 4.156 |
| QMpH explore | 108,891 | 17,525 | 6,214 * | 1,806 | 30,983 | 6,779 * |
| QMpH bi | 29,418 | 54 | 4,172 | 213 | 732 | 21,245 * |
| QMpH update | 76,350 | 18,141 | n/a | 1,711 | 18,599 | 1,126 * |

\* maplib: BI Q5 skipped: maplib 0.22.0 rejects GROUP BY on a variable its subquery does not bind
\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 0.8 | 3.4 | 7.1 | 3.4 | 2.5 | 48.7 | same |
| Q2 | 0.9 | 1.6 | 8.8 | 4.8 | 2.9 | 22.4 | same |
| Q3 | 0.7 | 4.3 | 11.3 | 3.9 | 3.1 | 50.5 | same |
| Q4 | 0.7 | 3.9 | 23.6 | 4.4 | 3.2 | 107 | same |
| Q5 | 3.3 | 79.2 | 10.6 | 952 | 20.5 | 11.1 | same |
| Q7 | 1.1 | 2.4 | 51.7 | 4.6 | 3.9 | 22.4 | same |
| Q8 | 1.1 | 1.5 | 22.8 | 3.6 | 3.1 | 14.4 | same |
| Q9 | 0.5 | 0.7 | skipped | 1.5 | 2.2 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 1.1 | 1.4 | 99.3 | 2.9 | 3.1 | 11.4 | same |
| Q11 | 0.6 | 0.8 | 3.4 | 2.5 | 2.5 | 17.2 | same |
| Q12 | 0.7 | 0.8 | skipped | 2.1 | 2.6 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 11.8 | 947 | 12.6 | 6990 | 117 | 13.2 | same |
| Q2 | 2.6 | 25043 | 318 | 4017 | 2156 | 9.7 | same |
| Q3 | 37.8 | 4071 | 20.8 | 1569 | 240 | 15.3 | same |
| Q4 | 27.3 | 134 | 84.5 | 155 | 162 | 11.7 | same |
| Q5 | 2.2 | 7.8 | 7.9 | 10.9 | 5.4 | skipped | same |
| Q6 | 5.9 | 20.3 | 14.0 | 15.5 | 14.2 | 20.2 | same |
| Q7 | 0.9 | 5611 | 6.9 | 5.6 | 3.0 | 6.5 | same |
| Q8 | 2.8 | 8.4 | 8.3 | 14.2 | 6.1 | 9.6 | same |
