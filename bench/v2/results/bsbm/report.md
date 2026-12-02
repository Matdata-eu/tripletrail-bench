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
