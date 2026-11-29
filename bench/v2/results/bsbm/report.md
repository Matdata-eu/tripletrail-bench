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
