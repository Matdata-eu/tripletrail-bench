| Engine | Load (s) | Index / start (s) | On disk |
|---|---|---|---|
| tripletrail | 2.2 | 0.6 | 580 MiB |
| GraphDB | 21.2 | 14.6 | 671 MiB |
| Jena GeoSPARQL | 17.8 | 3.2 | 1,256 MiB |
| QLever | 12.0 | 0.5 | 220 MiB |

| Engine | Answered | Answered, some values unbound | Timeout | Error | Fastest complete answer |
|---|---|---|---|---|---|
| tripletrail | 40 | 3 | 0 | 0 | 34 |
| GraphDB | 26 | 3 | 11 | 3 | 1 |
| Jena GeoSPARQL | 31 | 6 | 3 | 3 | 4 |
| QLever | 25 | 3 | 1 | 14 | 1 |

43 queries; timeout 300 s. Cold / best warm time in ms (`s` = seconds), row count in brackets.

| Workload | Query | tripletrail | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| micro nontopological | 1 Boundary_CLC | **1.70 s / 1.64 s** (44,834) | timeout | 20 s / 16 s (44,834) | error [1] |
| micro nontopological | 2 Envelope_CLC | **256 / 246** (44,834) | 10 s / 5.91 s (44,834) | 6.47 s / 6.21 s (44,834) | 400 / 267 (44,834) |
| micro nontopological | 3 ConvexHull_CLC | **598 / 575** (44,834) | 11 s / 11 s (44,834) | 8.15 s / 7.61 s (44,834) | error [2] |
| micro nontopological | 4 Buffer_GeoNames | **232 / 221** (21,990) | 1.88 s / 1.71 s (21,990) | error [3] | error [4] |
| micro nontopological | 5 Buffer_LGD | **817 / 802** (12,097) | 5.08 s / 4.96 s (12,097) | error [5] | error [6] |
| micro nontopological | 6 Area_CLC | 670 / 171 (44,834) | error [7] | 96 / 43 (44,834, 44,834 unbound) | 217 / 180 (44,834, 14 unbound) |
| micro selections | 7 Equals_LGD_GivenLine | **61 / 2.7** (1) | 1.81 s / 1.77 s (1) | 604 / 104 (1) | 53 / 48 (1) |
| micro selections | 8 Equals_GAG_GivenPolygon | 369 / 364 (1) | 633 / 655 (1) | **706 / 71** (1) | 134 / 137 (1) |
| micro selections | 9 Intersects_LGD_GivenPolygon | **108 / 32** (216) | 11 s / 11 s (216) | 148 / 128 (216) | 107 / 110 (216) |
| micro selections | 10 Intersects_CLC_GivenLine | **24 / 8.9** (20) | 8.19 s / 8.21 s (20) | 5.90 s / 5.85 s (20) | 587 / 569 (20) |
| micro selections | 11 Overlaps_CLC_GivenPolygon | **96 / 31** (132) | 44 s / 44 s (132) | 6.43 s / 6.22 s (132) | 817 / 798 (132) |
| micro selections | 12 Crosses_LGD_GivenLine | **109 / 3.3** (14) | 308 / 298 (14) | 182 / 37 (14) | 83 / 84 (14) |
| micro selections | 13 Within_GeoNames_GivenPolygon | **54 / 16** (136) | 19 s / 19 s (136) | 646 / 179 (136) | 67 / 57 (136) |
| micro selections | 14 Within_GeoNames_Point_Buffer | **134 / 136** (1) | 984 / 897 (150 *) | error [8] | error [9] |
| micro selections | 15 GeoNames_Point_Distance | **37 / 5.1** (153) | 242 / 125 (153) | 95 / 69 (153) | error [10] |
| micro selections | 16 Disjoint_GeoNames_GivenPolygon | **248 / 242** (21,854) | 19 s / 19 s (21,854) | 549 / 281 (21,854) | error [11] |
| micro selections | 17 Disjoint_LGD_GivenPolygon | **274 / 275** (11,881) | 11 s / 11 s (11,881) | 473 / 339 (11,881) | error [12] |
| micro joins | 18 Equals_GeoNames_DBPedia | **20 / 19** (91) | timeout | 242 s / - (0 *) | 108 / 108 (91) |
| micro joins | 19 Intersects_GeoNames_LGD | **23 / 22** (0) | timeout | timeout | 339 / 312 (0) |
| micro joins | 20 Intersects_GeoNames_GAG | **95 / 75** (18,689) | timeout | 9.75 s / 8.50 s (18,689) | 1.76 s / 1.71 s (18,689) |
| micro joins | 21 Intersects_LGD_GAG | **61 / 69** (13,318) | timeout | 5.39 s / 5.50 s (13,318) | 1.91 s / 1.89 s (13,321 *) |
| micro joins | 22 Within_GeoNames_GAG | **78 / 70** (18,689) | timeout | 18 s / 17 s (18,689) | 1.68 s / 1.71 s (18,689) |
| micro joins | 23 Within_LGD_GAG | **56 / 61** (10,673) | timeout | 8.77 s / 8.73 s (10,673) | 1.86 s / 1.84 s (10,676 *) |
| micro joins | 24 Within_CLC_GAG | **433 / 380** (34,083) | timeout | 43 s / 43 s (34,083) | 5.12 s / 5.09 s (34,083) |
| micro joins | 25 Crosses_LGD_GAG | **330 / 325** (2,645) | timeout | 9.06 s / 9.12 s (2,645) | 1.78 s / 1.79 s (2,639 *) |
| micro joins | 26 Touches_GAG_GAG | 1.88 s / 1.95 s (1,022) | 179 s / - (1,022) | **1.24 s / 1.23 s** (1,022) | 3.26 s / 3.31 s (1,192 *) |
| micro joins | 27 Overlaps_GAG_CLC | 5.41 s / 5.45 s (17,005 *) | timeout | timeout | **5.07 s / 5.00 s** (17,160) |
| micro aggregations | 28 Extent_GAG | 284 / 188 (1) | error [13] | 9.2 / 4.3 (325, 325 unbound) | error [14] |
| micro aggregations | 29 Union_GAG | 720 / 698 (1) | error [15] | 5.9 / 5.7 (325, 325 unbound) | error [16] |
| macro reversegeocoding | 0 Find_Closest_Populated_Place | 268 / 263 (1) | 211 / 144 (1) | **184 / 104** (1) | error [17] |
| macro reversegeocoding | 1 Find_Closest_Motorway | 262 / 245 (1, 1 unbound) | 125 / 99 (1, 1 unbound) | 80 / 48 (1, 1 unbound) | error [18] |
| macro mapsearch | 0 Thematic_Search | 9.4 / 9.2 (1) | **11 / 4.1** (1) | 8.7 / 6.4 (1) | 78 / 77 (1) |
| macro mapsearch | 1 Get_Around_POIs | **30 / 14** (13) | 212 / 202 (13) | 309 / 272 (13) | 133 / 114 (13) |
| macro mapsearch | 2 Get_Around_Roads | 35 / 16 (132, 60 unbound) | 215 / 205 (132, 60 unbound) | 1.14 s / 756 (132, 60 unbound) | 80 / 77 (132, 60 unbound) |
| macro rapidmapping | 0 Get_CLC_areas | **824 / 712** (30,453) | 182 s / - (30,453) | 13 s / 12 s (30,453) | timeout |
| macro rapidmapping | 1 Get_highways | **86 / 66** (4,559) | 200 / 162 (4,559) | 172 / 149 (4,559) | 369 / 294 (4,559) |
| macro rapidmapping | 2 Get_municipalities | 664 / 651 (248) | 2.80 s / 2.67 s (248) | **1.24 s / 648** (248) | error [19] |
| macro rapidmapping | 3 Get_hotspots | 3.41 s / 3.41 s (902,195, 902,195 unbound) | 82 s / 82 s (902,195, 902,195 unbound) | 23 s / 23 s (902,195, 902,195 unbound) | 28 s / 28 s (902,195, 902,195 unbound) |
| macro rapidmapping | 4 Get_coniferous_forests_in_fire | **14 / 14** (50) | 12 s / 12 s (50) | 932 / 610 (50) | 971 / 956 (50) |
| macro rapidmapping | 5 Get_road_segments_affected_by_fire | 368 / 370 (17,275) | timeout | timeout | error [20] |
| macro computestatistics | 0 Count_CLC_categories | **22 / 8.6** (12) | 5.18 s / 5.20 s (12) | 6.03 s / 5.97 s (12) | 640 / 613 (12) |
| macro computestatistics | 1 Count_GeoNames_categories | **17 / 17** (8) | 184 / 153 (8) | 397 / 227 (8) | 95 / 96 (8) |
| macro computestatistics | 2 Count_GeoNames_categories_in_ContinuousUrbanFabric | **62 / 53** (1) | 13 s / 13 s (1) | 194 / 207 (1) | 135 / 134 (1) |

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
