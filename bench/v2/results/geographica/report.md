| Engine | Load (s) | Index / start (s) | On disk |
|---|---|---|---|
| tripletrail | 2.2 | 0.6 | 580 MiB |
| GraphDB | 20.5 | 16.1 | 671 MiB |
| Jena GeoSPARQL | 18.2 | 3.2 | 1,256 MiB |
| QLever | 11.2 | 0.5 | 221 MiB |

| Engine | Answered | Answered, some values unbound | Timeout | Error | Fastest complete answer |
|---|---|---|---|---|---|
| tripletrail | 40 | 3 | 0 | 0 | 35 |
| GraphDB | 27 | 3 | 10 | 3 | 0 |
| Jena GeoSPARQL | 32 | 5 | 3 | 3 | 4 |
| QLever | 25 | 3 | 1 | 14 | 1 |

43 queries; timeout 300 s. Cold / best warm time in ms (`s` = seconds), row count in brackets.

| Workload | Query | tripletrail | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| micro nontopological | 1 Boundary_CLC | **1.53 s / 1.45 s** (44,834) | 17 s / 14 s (44,834) | 16 s / 18 s (44,834) | error [1] |
| micro nontopological | 2 Envelope_CLC | **235 / 235** (44,834) | 6.51 s / 6.28 s (44,834) | 6.14 s / 6.10 s (44,834) | 394 / 363 (44,834) |
| micro nontopological | 3 ConvexHull_CLC | **574 / 591** (44,834) | 9.80 s / 9.69 s (44,834) | 7.67 s / 7.60 s (44,834) | error [2] |
| micro nontopological | 4 Buffer_GeoNames | **212 / 207** (21,990) | 1.23 s / 945 (21,990) | error [3] | error [4] |
| micro nontopological | 5 Buffer_LGD | **761 / 770** (12,097) | 3.19 s / 3.04 s (12,097) | error [5] | error [6] |
| micro nontopological | 6 Area_CLC | **674 / 143** (44,834) | error [7] | 18 s / 17 s (44,834) | 223 / 182 (44,834, 14 unbound) |
| micro selections | 7 Equals_LGD_GivenLine | **56 / 1.8** (1) | 2.20 s / 2.14 s (1) | 520 / 109 (1) | 30 / 51 (1) |
| micro selections | 8 Equals_GAG_GivenPolygon | 371 / 359 (1) | 793 / 817 (1) | **616 / 90** (1) | 144 / 136 (1) |
| micro selections | 9 Intersects_LGD_GivenPolygon | **107 / 32** (216) | 14 s / 14 s (216) | 143 / 125 (216) | 114 / 108 (216) |
| micro selections | 10 Intersects_CLC_GivenLine | **12 / 9.1** (20) | 9.62 s / 9.57 s (20) | 5.83 s / 5.66 s (20) | 595 / 585 (20) |
| micro selections | 11 Overlaps_CLC_GivenPolygon | **88 / 36** (132) | 57 s / 57 s (132) | 5.97 s / 6.07 s (132) | 862 / 839 (132) |
| micro selections | 12 Crosses_LGD_GivenLine | **113 / 3.4** (14) | 351 / 345 (14) | 172 / 32 (14) | 83 / 82 (14) |
| micro selections | 13 Within_GeoNames_GivenPolygon | **64 / 19** (136) | 25 s / 25 s (136) | 523 / 172 (136) | 63 / 63 (136) |
| micro selections | 14 Within_GeoNames_Point_Buffer | **140 / 110** (1) | 1.14 s / 1.09 s (150 *) | error [8] | error [9] |
| micro selections | 15 GeoNames_Point_Distance | **36 / 5.0** (153) | 215 / 112 (153) | 83 / 67 (153) | error [10] |
| micro selections | 16 Disjoint_GeoNames_GivenPolygon | **250 / 214** (21,854) | 25 s / 25 s (21,854) | 554 / 292 (21,854) | error [11] |
| micro selections | 17 Disjoint_LGD_GivenPolygon | **272 / 239** (11,881) | 14 s / 14 s (11,881) | 521 / 399 (11,881) | error [12] |
| micro joins | 18 Equals_GeoNames_DBPedia | **22 / 16** (91) | timeout | 229 s / - (0 *) | 106 / 101 (91) |
| micro joins | 19 Intersects_GeoNames_LGD | **24 / 20** (0) | timeout | timeout | 330 / 291 (0) |
| micro joins | 20 Intersects_GeoNames_GAG | **95 / 71** (18,689) | timeout | 9.33 s / 8.05 s (18,689) | 1.78 s / 1.76 s (18,689) |
| micro joins | 21 Intersects_LGD_GAG | **63 / 60** (13,318) | timeout | 5.45 s / 5.15 s (13,318) | 1.93 s / 1.90 s (13,321 *) |
| micro joins | 22 Within_GeoNames_GAG | **75 / 64** (18,689) | timeout | 18 s / 17 s (18,689) | 1.80 s / 1.76 s (18,689) |
| micro joins | 23 Within_LGD_GAG | **48 / 43** (10,673) | timeout | 8.40 s / 8.34 s (10,673) | 1.94 s / 1.92 s (10,676 *) |
| micro joins | 24 Within_CLC_GAG | **427 / 418** (34,083) | timeout | 44 s / 42 s (34,083) | 5.25 s / 5.19 s (34,083) |
| micro joins | 25 Crosses_LGD_GAG | **335 / 323** (2,645) | timeout | 8.59 s / 8.59 s (2,645) | 1.86 s / 1.79 s (2,639 *) |
| micro joins | 26 Touches_GAG_GAG | 1.78 s / 1.77 s (1,022) | 237 s / - (1,022) | **1.33 s / 1.22 s** (1,022) | 3.30 s / 3.34 s (1,192 *) |
| micro joins | 27 Overlaps_GAG_CLC | 5.49 s / 5.51 s (17,005 *) | timeout | timeout | **5.14 s / 5.05 s** (17,160) |
| micro aggregations | 28 Extent_GAG | 289 / 158 (1) | error [13] | 9.2 / 4.5 (325, 325 unbound) | error [14] |
| micro aggregations | 29 Union_GAG | 660 / 599 (1) | error [15] | 3.3 / 3.1 (325, 325 unbound) | error [16] |
| macro reversegeocoding | 0 Find_Closest_Populated_Place | 266 / 261 (1) | 203 / 118 (1) | **177 / 102** (1) | error [17] |
| macro reversegeocoding | 1 Find_Closest_Motorway | 260 / 249 (1, 1 unbound) | 110 / 78 (1, 1 unbound) | 103 / 44 (1, 1 unbound) | error [18] |
| macro mapsearch | 0 Thematic_Search | 9.4 / 7.3 (1) | 7.1 / 5.0 (1) | **7.6 / 3.7** (1) | 73 / 77 (1) |
| macro mapsearch | 1 Get_Around_POIs | **16 / 8.5** (13) | 187 / 177 (13) | 285 / 290 (13) | 133 / 121 (13) |
| macro mapsearch | 2 Get_Around_Roads | 20 / 32 (132, 60 unbound) | 203 / 226 (132, 60 unbound) | 1.04 s / 794 (132, 60 unbound) | 78 / 75 (132, 60 unbound) |
| macro rapidmapping | 0 Get_CLC_areas | **700 / 709** (30,453) | 8.06 s / 8.05 s (30,453) | 14 s / 13 s (30,453) | timeout |
| macro rapidmapping | 1 Get_highways | **87 / 86** (4,559) | 166 / 169 (4,559) | 180 / 157 (4,559) | 375 / 295 (4,559) |
| macro rapidmapping | 2 Get_municipalities | **648 / 649** (248) | 1.33 s / 1.35 s (248) | 1.22 s / 708 (248) | error [19] |
| macro rapidmapping | 3 Get_hotspots | 2.98 s / 3.00 s (902,195, 902,195 unbound) | 20 s / 20 s (902,195, 902,195 unbound) | 27 s / 27 s (902,195, 902,195 unbound) | 29 s / 28 s (902,195, 902,195 unbound) |
| macro rapidmapping | 4 Get_coniferous_forests_in_fire | **14 / 13** (50) | 13 s / 13 s (50) | 903 / 582 (50) | 979 / 949 (50) |
| macro rapidmapping | 5 Get_road_segments_affected_by_fire | 366 / 368 (17,275) | timeout | timeout | error [20] |
| macro computestatistics | 0 Count_CLC_categories | **22 / 8.1** (12) | 5.98 s / 5.96 s (12) | 5.99 s / 5.75 s (12) | 647 / 625 (12) |
| macro computestatistics | 1 Count_GeoNames_categories | **9.5 / 9.0** (8) | 253 / 158 (8) | 279 / 238 (8) | 99 / 97 (8) |
| macro computestatistics | 2 Count_GeoNames_categories_in_ContinuousUrbanFabric | **64 / 25** (1) | 15 s / 15 s (1) | 191 / 187 (1) | 131 / 130 (1) |

Errors:

1. QLever 1 Boundary_CLC: Not supported: Function "<http://www.opengis.net/def/function/geosparql/boundary>" is currently not supported by QLever.
2. QLever 3 ConvexHull_CLC: Not supported: Function "<http://www.opengis.net/def/function/geosparql/convexHull>" is currently not supported by QLever.
3. Jena GeoSPARQL 4 Buffer_GeoNames: HTTP 500: Function 'BufferFF' takes three arguments
4. QLever 4 Buffer_GeoNames: Not supported: Function "<http://www.opengis.net/def/function/geosparql/buffer>" is currently not supported by QLever.
5. Jena GeoSPARQL 5 Buffer_LGD: HTTP 500: Function 'BufferFF' takes three arguments
6. QLever 5 Buffer_LGD: Not supported: Function "<http://www.opengis.net/def/function/geosparql/buffer>" is currently not supported by QLever.
7. GraphDB 6 Area_CLC: HTTP 500: Query evaluation error: Unknown function 'http://www.opengis.net/def/function/geosparql/metricArea'
8. Jena GeoSPARQL 14 Within_GeoNames_Point_Buffer: HTTP 500: Function 'BufferFF' takes three arguments
9. QLever 14 Within_GeoNames_Point_Buffer: Not supported: Function "<http://www.opengis.net/def/function/geosparql/buffer>" is currently not supported by QLever.
10. QLever 15 GeoNames_Point_Distance: Unsupported unit of measurement for distance.
11. QLever 16 Disjoint_GeoNames_GivenPolygon: Not supported: Function "<http://www.opengis.net/def/function/geosparql/sfDisjoint>" is currently not supported by QLever.
12. QLever 17 Disjoint_LGD_GivenPolygon: Not supported: Function "<http://www.opengis.net/def/function/geosparql/sfDisjoint>" is currently not supported by QLever.
13. GraphDB 28 Extent_GAG: HTTP 500: Query evaluation error: Unknown function 'http://www.opengis.net/def/function/geosparql/aggBoundingBox'
14. QLever 28 Extent_GAG: Not supported: Function "<http://www.opengis.net/def/function/geosparql/aggBoundingBox>" is currently not supported by QLever.
15. GraphDB 29 Union_GAG: HTTP 500: Query evaluation error: Unknown function 'http://www.opengis.net/def/function/geosparql/aggUnion'
16. QLever 29 Union_GAG: Not supported: Function "<http://www.opengis.net/def/function/geosparql/aggUnion>" is currently not supported by QLever.
17. QLever 0 Find_Closest_Populated_Place: Unsupported unit of measurement for distance.
18. QLever 1 Find_Closest_Motorway: Unsupported unit of measurement for distance.
19. QLever 2 Get_municipalities: Not supported: Function "<http://www.opengis.net/def/function/geosparql/boundary>" is currently not supported by QLever.
20. QLever 5 Get_road_segments_affected_by_fire: Not supported: Function "<http://www.opengis.net/def/function/geosparql/difference>" is currently not supported by QLever.
