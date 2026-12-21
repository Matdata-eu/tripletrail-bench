# BSBM results

Berlin SPARQL Benchmark with the official bsbmtools 0.2 test driver (seed 808080, single client). QMpH = query mixes per hour (higher is better); per-template times are AQET in ms (lower is better), measured at the client. A result-count column that differs between engines marks a template where an engine answers differently.

## bsbm-2785 (2,785 products, 952,930 triples)

50 timed query mixes after 10 warm-up mixes, a timeout of 60 s per query.

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 1.124 | 6.159 | 2.318 | 6.015 | 15.35 | 0.446 |
| QMpH explore | 87,602 | 41,761 | 4,304 * | 6,888 | 15,087 | 19,510 * |
| QMpH bi | 32,640 | 642 | 11,077 | 3,110 | 7,296 | 16,029 |
| QMpH update | 44,335 | 28,029 | n/a | 6,329 | 10,656 | 10,408 * |

\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 1.0 | 1.7 | 12.8 | 1.9 | 5.6 | 4.6 | same |
| Q2 | 1.6 | 2.5 | 22.3 | 3.9 | 9.6 | 5.8 | same |
| Q3 | 1.0 | 1.9 | 21.8 | 2.2 | 7.3 | 3.1 | same |
| Q4 | 1.1 | 2.1 | 45.7 | 2.4 | 8.1 | 6.1 | same |
| Q5 | 2.0 | 13.5 | 35.2 | 224 | 20.3 | 6.1 | same |
| Q7 | 1.5 | 3.0 | 64.3 | 3.3 | 9.8 | 16.4 | same |
| Q8 | 1.4 | 2.4 | 41.1 | 2.9 | 8.8 | 16.2 | same |
| Q9 | 0.6 | 1.0 | skipped | 1.7 | 4.9 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 1.4 | 2.0 | 96.9 | 2.1 | 8.0 | 3.5 | same |
| Q11 | 0.8 | 1.3 | 7.1 | 1.5 | 5.1 | 7.1 | same |
| Q12 | 0.9 | 1.2 | skipped | 2.3 | 8.2 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 3.8 | 87.7 | 9.7 | 182 | 26.1 | 12.8 | same |
| Q2 | 2.2 | 2158 | 40.4 | 340 | 96.0 | 12.5 | same |
| Q3 | 9.6 | 325 | 11.5 | 136 | 35.6 | 10.7 | same |
| Q4 | 22.9 | 68.8 | 44.6 | 64.5 | 88.8 | 15.4 | same |
| Q5 | 2.9 | 6.9 | 13.1 | 5.9 | 7.6 | 11.1 | same |
| Q6 | 11.6 | 27.0 | 26.2 | 13.3 | 24.9 | 25.0 | same |
| Q7 | 1.3 | 329 | 6.8 | 3.2 | 4.7 | 4.4 | same |
| Q8 | 3.7 | 9.8 | 11.2 | 7.7 | 9.6 | 8.8 | same |

## bsbm-28480 (28,480 products, 9,609,918 triples)

50 timed query mixes after 10 warm-up mixes, a timeout of 60 s per query.

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib |
|---|---:|---:|---:|---:|---:|---:|
| load (s) | 3.803 | 11.705 | 12.972 | 46.411 | 51.708 | 4.262 |
| QMpH explore | 58,857 | 12,912 | 4,614 * | 2,076 | 12,914 | 14,655 * |
| QMpH bi | 18,034 | 52 | 3,514 | 232 | 1,453 | 9,568 |
| QMpH update | 37,772 | 12,773 | n/a | 1,805 | 9,064 | 6,944 * |

\* maplib: explore-and-update: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* maplib: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which the maplib endpoint does not serve
\* qlever: explore: Q9 (DESCRIBE) and Q12 (CONSTRUCT) skipped: the test driver asks for RDF/XML, which QLever does not serve

### explore: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 1.5 | 6.4 | 11.7 | 2.3 | 5.3 | 4.2 | same |
| Q2 | 1.9 | 3.1 | 16.5 | 3.8 | 7.8 | 5.9 | same |
| Q3 | 1.3 | 8.6 | 20.0 | 2.3 | 6.6 | 5.4 | same |
| Q4 | 1.4 | 8.0 | 43.8 | 3.2 | 7.3 | 6.4 | same |
| Q5 | 8.1 | 96.7 | 17.6 | 830 | 54.9 | 19.7 | same |
| Q7 | 1.8 | 3.6 | 66.0 | 3.6 | 8.5 | 16.8 | same |
| Q8 | 1.5 | 2.5 | 41.2 | 2.7 | 7.3 | 29.3 | same |
| Q9 | 0.6 | 1.1 | skipped | 1.5 | 4.2 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |
| Q10 | 1.6 | 2.6 | 103 | 2.0 | 7.0 | 4.3 | same |
| Q11 | 0.9 | 1.5 | 5.6 | 1.4 | 4.8 | 8.9 | same |
| Q12 | 0.9 | 1.5 | skipped | 2.1 | 6.3 | skipped | bytes (DESCRIBE/CONSTRUCT), not compared |

### bi: AQET per template (ms), average result count

| query | tripletrail | oxigraph | qlever | jena | graphdb | maplib | results |
|---|---:|---:|---:|---:|---:|---:|---|
| Q1 | 27.2 | 1032 | 27.6 | 5979 | 148 | 28.3 | same |
| Q2 | 5.0 | 25844 | 319 | 3851 | 899 | 17.8 | same |
| Q3 | 41.8 | 4335 | 45.4 | 1575 | 171 | 31.5 | same |
| Q4 | 39.3 | 153 | 86.8 | 156 | 194 | 23.1 | same |
| Q5 | 4.0 | 11.4 | 16.4 | 10.3 | 9.4 | 17.0 | same |
| Q6 | 13.1 | 30.3 | 29.3 | 15.5 | 26.9 | 40.7 | same |
| Q7 | 1.5 | 5873 | 15.5 | 5.4 | 4.5 | 7.5 | same |
| Q8 | 5.4 | 13.1 | 18.4 | 13.5 | 12.5 | 17.9 | same |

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
