# BSBM results

Berlin SPARQL Benchmark with the official bsbmtools 0.2 test driver (seed 808080, single client). QMpH = query mixes per hour (higher is better); per-template times are AQET in ms (lower is better), measured at the client. A result-count column that differs between engines marks a template where an engine answers differently.

## bsbm-2785 (2,785 products, 952,930 triples)

50 timed query mixes after 10 warm-up mixes, a timeout of 60 s per query.

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 0.558 | 3.494 | 1.594 | 4.839 | 13.231 | 0.384 |
| QMpH explore | 171,104 | 74,873 | 6,305 * | 7,318 | 47,283 | 46,056 * |
| QMpH bi | 65,352 | 745 | 20,776 | 3,686 | 9,789 | 33,274 |
| QMpH update | 97,120 | 61,973 | n/a | 8,897 | 24,953 | 23,798 * |

\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 0.5 | 1.0 | 7.9 | 1.3 | 2.5 | 2.0 | same |
| Q2 | 0.7 | 1.3 | 9.2 | 2.9 | 2.8 | 2.4 | same |
| Q3 | 0.5 | 1.2 | 13.7 | 1.5 | 2.4 | 1.4 | same |
| Q4 | 0.6 | 1.1 | 25.0 | 1.6 | 2.8 | 2.5 | same |
| Q5 | 0.9 | 7.5 | 17.5 | 219 | 4.6 | 2.7 | same |
| Q7 | 0.8 | 1.8 | 48.5 | 2.7 | 2.8 | 6.7 | same |
| Q8 | 0.7 | 1.4 | 22.6 | 2.2 | 2.8 | 6.2 | same |
| Q9 | 0.3 | 0.6 | skipped | 1.3 | 2.2 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 0.8 | 1.1 | 92.1 | 1.6 | 2.8 | 1.7 | same |
| Q11 | 0.4 | 0.7 | 3.1 | 1.0 | 2.1 | 4.2 | same |
| Q12 | 0.4 | 0.7 | skipped | 1.7 | 2.6 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 1.7 | 66.0 | 5.4 | 178 | 19.2 | 6.0 | same |
| Q2 | 1.2 | 1903 | 23.8 | 272 | 70.2 | 5.7 | same |
| Q3 | 5.7 | 266 | 4.9 | 119 | 20.5 | 5.1 | same |
| Q4 | 12.3 | 54.3 | 29.9 | 56.8 | 106 | 7.2 | same |
| Q5 | 1.6 | 3.9 | 5.6 | 4.8 | 4.5 | 5.2 | same |
| Q6 | 5.0 | 15.0 | 12.9 | 11.7 | 13.1 | 12.4 | same |
| Q7 | 0.7 | 279 | 3.5 | 2.4 | 2.7 | 2.1 | same |
| Q8 | 1.9 | 4.0 | 5.4 | 6.4 | 4.4 | 4.2 | same |

## bsbm-28480 (28,480 products, 9,609,918 triples)

50 timed query mixes after 10 warm-up mixes.

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 3.782 | 13.14 | 12.649 | 43.833 | 52.687 | 3.933 |
| QMpH explore | 64,087 | 13,596 | 4,562 * | 1,878 | 18,707 | 15,748 * |
| QMpH bi | 16,618 | 52 | 3,567 | 213 | 1,646 | 12,501 * |
| QMpH update | 38,604 | 13,047 | n/a | 1,661 | 12,869 | 7,388 * |

\* maplib: BI Q5 skipped: maplib 0.22.0 rejects GROUP BY on a variable its subquery does not bind
\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 1.0 | 6.3 | 12.3 | 2.1 | 4.0 | 4.0 | same |
| Q2 | 1.6 | 3.0 | 17.4 | 3.5 | 5.2 | 5.7 | same |
| Q3 | 1.1 | 8.0 | 21.6 | 2.2 | 4.4 | 5.0 | same |
| Q4 | 1.3 | 7.0 | 46.6 | 2.8 | 4.9 | 6.0 | same |
| Q5 | 7.8 | 91.0 | 17.3 | 923 | 35.9 | 17.9 | same |
| Q7 | 1.7 | 3.5 | 66.7 | 3.4 | 5.5 | 15.4 | same |
| Q8 | 1.4 | 2.7 | 40.3 | 2.6 | 4.6 | 26.8 | same |
| Q9 | 0.6 | 1.1 | skipped | 1.3 | 3.4 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 1.6 | 2.5 | 102 | 1.9 | 5.0 | 4.3 | same |
| Q11 | 0.8 | 1.4 | 6.2 | 1.3 | 4.4 | 8.0 | same |
| Q12 | 0.8 | 1.4 | skipped | 2.0 | 4.3 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 29.3 | 1002 | 29.0 | 6766 | 137 | 24.2 | same |
| Q2 | 5.1 | 25811 | 313 | 4125 | 832 | 16.0 | same |
| Q3 | 63.1 | 4227 | 45.5 | 1584 | 134 | 27.8 | same |
| Q4 | 36.4 | 152 | 86.0 | 158 | 150 | 20.8 | same |
| Q5 | 3.7 | 11.9 | 16.3 | 10.9 | 7.6 | skipped | same |
| Q6 | 12.5 | 31.0 | 29.1 | 15.5 | 14.7 | 36.2 | same |
| Q7 | 1.5 | 5895 | 15.5 | 5.3 | 3.2 | 6.7 | same |
| Q8 | 5.1 | 13.1 | 17.1 | 13.6 | 5.6 | 16.1 | same |

## bsbm-291000 (291,000 products, 96,975,907 triples)

10 timed query mixes after 2 warm-up mixes, a timeout of 60 s per query, the engine restarted after a timed-out query.

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 72.277 | 164.749 | 104.123 | 439.787 | 585.28 | 75.419 |
| QMpH explore | 13,312 | 3,524 | 4,083 * | 248 | 11,057 | 7,542 * |
| QMpH bi | 5,742 | 19 † ‡ | 601 | 24 † ‡ | 226 | 8,642 |
| QMpH update | 25,673 | 3,506 | n/a | 216 | 7,259 | 2,629 * |

\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve
‡ oxigraph: bi: the engine was restarted 24 times after a timed-out query; the query after each restart includes the restart's time
‡ jena: bi: the engine was restarted 9 times after a timed-out query; the query after each restart includes the restart's time
† jena: bi result counts differ from the other engines on Q1, so this QMpH includes wrong answers
† oxigraph: bi result counts differ from the other engines on Q2, Q7, so this QMpH includes wrong answers

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 3.4 | 4.4 | 17.5 | 5.2 | 6.6 | 16.2 | same |
| Q2 | 2.1 | 3.5 | 11.0 | 6.2 | 5.9 | 7.3 | same |
| Q3 | 3.0 | 27.8 | 28.6 | 8.0 | 7.5 | 16.8 | same |
| Q4 | 3.0 | 10.0 | 57.0 | 7.7 | 8.3 | 22.7 | same |
| Q5 | 19.2 | 453 | 24.2 | 7179 | 84.9 | 17.5 | same |
| Q7 | 15.4 | 4.3 | 75.4 | 6.4 | 7.9 | 49.7 | same |
| Q8 | 35.0 | 3.2 | 39.3 | 5.6 | 6.0 | 27.9 | same |
| Q9 | 2.3 | 1.7 | skipped | 3.8 | 4.2 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 23.8 | 2.7 | 131 | 4.4 | 5.8 | 32.6 | same |
| Q11 | 7.0 | 2.3 | 5.0 | 3.2 | 4.4 | 8.7 | same |
| Q12 | 1.8 | 1.9 | skipped | 4.1 | 4.6 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 60.4 | 12517 | 35.0 | 47597 (7 timeouts) | 1617 | 32.8 | tripletrail=10, oxigraph=10, qlever=10, jena=3, graphdb=10, maplib=10 |
| Q2 | 13.4 | 51088 (17 timeouts) | 2450 | 34272 | 5821 | 18.1 | tripletrail=8.5, oxigraph=0, qlever=8.5, jena=8.5, graphdb=8.5, maplib=8.5 |
| Q3 | 390 | 48065 | 247 | 32168 | 2028 | 72.2 | same |
| Q4 | 58.4 | 1747 | 138 | 520 | 444 | 13.1 | same |
| Q5 | 5.9 | 30.4 | 18.1 | 51.5 | 13.7 | 10.7 | same |
| Q6 | 7.6 | 107 | 98.9 | 37.5 | 19.9 | 43.7 | same |
| Q7 | 3.2 | 12002 (4 timeouts) | 73.2 | 27.8 | 7.0 | 7.7 | tripletrail=2.05, oxigraph=0, qlever=2.05, jena=2.05, graphdb=2.05, maplib=2.05 |
| Q8 | 24.1 | 163 | 57.1 | 132 | 38.2 | 23.9 | same |
