| Engine | Load (s) | Index / start (s) | On disk |
|---|---|---|---|
| tripletrail | 2.2 | 0.6 | 582 MiB |
| GraphDB | 24.6 | 17.6 | 726 MiB |
| Jena GeoSPARQL | 18.3 | 3.2 | 1,256 MiB |
| QLever | 11.7 | 0.5 | 222 MiB |

| Engine | Answered | Answered, some values unbound | Timeout | Error | Fastest complete answer |
|---|---|---|---|---|---|
| tripletrail | 40 | 3 | 0 | 0 | 35 |
| GraphDB | 27 | 3 | 10 | 3 | 1 |
| Jena GeoSPARQL | 32 | 5 | 3 | 3 | 3 |
| QLever | 25 | 3 | 1 | 14 | 1 |

43 queries; timeout 300 s. Cold / best warm time in ms (`s` = seconds), row count in brackets.

| Workload | Query | tripletrail | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| micro nontopological | 1 Boundary_CLC | **1.80 s / 1.72 s** (44,834) | 16 s / 12 s (44,834) | 17 s / 17 s (44,834) | error [1] |
| micro nontopological | 2 Envelope_CLC | **231 / 228** (44,834) | 6.47 s / 6.34 s (44,834) | 8.33 s / 6.18 s (44,834) | 456 / 346 (44,834) |
| micro nontopological | 3 ConvexHull_CLC | **574 / 585** (44,834) | 7.64 s / 7.59 s (44,834) | 7.75 s / 7.48 s (44,834) | error [2] |
| micro nontopological | 4 Buffer_GeoNames | **226 / 216** (21,990) | 942 / 641 (21,990) | error [3] | error [4] |
| micro nontopological | 5 Buffer_LGD | **819 / 813** (12,097) | 2.25 s / 1.88 s (12,097) | error [5] | error [6] |
| micro nontopological | 6 Area_CLC | **697 / 150** (44,834) | error [7] | 18 s / 17 s (44,834) | 200 / 144 (44,834, 14 unbound) |
| micro selections | 7 Equals_LGD_GivenLine | **59 / 2.0** (1) | 289 / 203 (1) | 573 / 122 (1) | 28 / 26 (1) |
| micro selections | 8 Equals_GAG_GivenPolygon | 362 / 361 (1) | 668 / 623 (1) | **582 / 96** (1) | 118 / 126 (1) |
| micro selections | 9 Intersects_LGD_GivenPolygon | **104 / 32** (216) | 240 / 198 (216) | 138 / 93 (216) | 85 / 83 (216) |
| micro selections | 10 Intersects_CLC_GivenLine | **20 / 5.9** (20) | 6.08 s / 5.93 s (20) | 5.68 s / 5.72 s (20) | 536 / 494 (20) |
| micro selections | 11 Overlaps_CLC_GivenPolygon | **95 / 25** (132) | 6.21 s / 6.27 s (132) | 5.98 s / 6.07 s (132) | 744 / 775 (132) |
| micro selections | 12 Crosses_LGD_GivenLine | **113 / 2.3** (14) | 185 / 179 (14) | 159 / 32 (14) | 43 / 26 (14) |
| micro selections | 13 Within_GeoNames_GivenPolygon | **64 / 16** (136) | 162 / 114 (136) | 540 / 172 (136) | 56 / 50 (136) |
| micro selections | 14 Within_GeoNames_Point_Buffer | **138 / 108** (1) | 734 / 715 (150 *) | error [8] | error [9] |
| micro selections | 15 GeoNames_Point_Distance | **33 / 3.5** (153) | 132 / 133 (153) | 80 / 68 (153) | error [10] |
| micro selections | 16 Disjoint_GeoNames_GivenPolygon | **221 / 221** (21,854) | 217 / 245 (21,854) | 513 / 278 (21,854) | error [11] |
| micro selections | 17 Disjoint_LGD_GivenPolygon | 247 / 271 (11,881) | **293 / 246** (11,881) | 496 / 346 (11,881) | error [12] |
| micro joins | 18 Equals_GeoNames_DBPedia | **10 / 17** (91) | timeout | 267 s / - (0 *) | 60 / 55 (91) |
| micro joins | 19 Intersects_GeoNames_LGD | **20 / 18** (0) | timeout | timeout | 258 / 235 (0) |
| micro joins | 20 Intersects_GeoNames_GAG | **88 / 65** (18,689) | timeout | 9.68 s / 8.18 s (18,689) | 1.62 s / 1.58 s (18,689) |
| micro joins | 21 Intersects_LGD_GAG | **63 / 61** (13,318) | timeout | 5.83 s / 5.21 s (13,318) | 1.81 s / 1.72 s (13,321 *) |
| micro joins | 22 Within_GeoNames_GAG | **71 / 61** (18,689) | timeout | 17 s / 17 s (18,689) | 1.65 s / 1.59 s (18,689) |
| micro joins | 23 Within_LGD_GAG | **67 / 57** (10,673) | timeout | 8.35 s / 8.37 s (10,673) | 1.77 s / 1.75 s (10,675 *) |
| micro joins | 24 Within_CLC_GAG | **406 / 383** (34,083) | timeout | 44 s / 41 s (34,083) | 5.02 s / 4.98 s (34,083) |
| micro joins | 25 Crosses_LGD_GAG | **339 / 318** (2,645) | timeout | 9.45 s / 8.57 s (2,645) | 1.68 s / 1.67 s (2,642 *) |
| micro joins | 26 Touches_GAG_GAG | 1.79 s / 1.80 s (1,022) | 166 s / - (1,022) | **1.29 s / 1.25 s** (1,022) | 2.86 s / 2.86 s (1,192 *) |
| micro joins | 27 Overlaps_GAG_CLC | 5.40 s / 5.40 s (17,005 *) | timeout | timeout | **4.88 s / 4.82 s** (17,160) |
| micro aggregations | 28 Extent_GAG | 302 / 157 (1) | error [13] | 11 / 4.2 (325, 325 unbound) | error [14] |
| micro aggregations | 29 Union_GAG | 656 / 666 (1) | error [15] | 3.4 / 3.4 (325, 325 unbound) | error [16] |
| macro reversegeocoding | 0 Find_Closest_Populated_Place | 272 / 266 (1) | 196 / 110 (1) | **212 / 103** (1) | error [17] |
| macro reversegeocoding | 1 Find_Closest_Motorway | 266 / 223 (1, 1 unbound) | 103 / 97 (1, 1 unbound) | 98 / 47 (1, 1 unbound) | error [18] |
| macro mapsearch | 0 Thematic_Search | **9.3 / 4.1** (1) | 7.8 / 10 (1) | 6.8 / 4.9 (1) | 34 / 35 (1) |
| macro mapsearch | 1 Get_Around_POIs | **20 / 11** (13) | 186 / 171 (13) | 304 / 276 (13) | 84 / 74 (13) |
| macro mapsearch | 2 Get_Around_Roads | 25 / 24 (132, 60 unbound) | 198 / 166 (132, 60 unbound) | 1.22 s / 844 (132, 60 unbound) | 79 / 75 (132, 60 unbound) |
| macro rapidmapping | 0 Get_CLC_areas | **872 / 756** (30,453) | 8.36 s / 8.28 s (30,453) | 13 s / 12 s (30,453) | timeout |
| macro rapidmapping | 1 Get_highways | **90 / 88** (4,559) | 130 / 99 (4,559) | 177 / 142 (4,559) | 385 / 300 (4,559) |
| macro rapidmapping | 2 Get_municipalities | **654 / 620** (248) | 1.11 s / 1.06 s (248) | 1.22 s / 682 (248) | error [19] |
| macro rapidmapping | 3 Get_hotspots | 3.87 s / 3.56 s (902,195, 902,195 unbound) | 17 s / 17 s (902,195, 902,195 unbound) | 24 s / 24 s (902,195, 902,195 unbound) | 29 s / 29 s (902,195, 902,195 unbound) |
| macro rapidmapping | 4 Get_coniferous_forests_in_fire | **12 / 10** (50) | 14 s / 13 s (50) | 957 / 621 (50) | 991 / 962 (50) |
| macro rapidmapping | 5 Get_road_segments_affected_by_fire | 387 / 381 (17,275) | timeout | timeout | error [20] |
| macro computestatistics | 0 Count_CLC_categories | **17 / 8.5** (12) | 6.16 s / 6.12 s (12) | 5.67 s / 5.68 s (12) | 523 / 508 (12) |
| macro computestatistics | 1 Count_GeoNames_categories | **15 / 9.2** (8) | 152 / 118 (8) | 288 / 224 (8) | 42 / 40 (8) |
| macro computestatistics | 2 Count_GeoNames_categories_in_ContinuousUrbanFabric | **70 / 34** (1) | 250 / 244 (1) | 230 / 188 (1) | 92 / 92 (1) |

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
