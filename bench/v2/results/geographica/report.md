| Engine | Load (s) | Index / start (s) | On disk |
|---|---|---|---|
| tripletrail | 2.2 | 0.5 | 580 MiB |
| GraphDB | 21.1 | 14.8 | 671 MiB |
| Jena GeoSPARQL | 18.5 | 3.2 | 1,256 MiB |
| QLever | 11.6 | 0.3 | 220 MiB |

| Engine | Answered | Answered, some values unbound | Timeout | Error | Fastest complete answer |
|---|---|---|---|---|---|
| tripletrail | 40 | 3 | 0 | 0 | 36 |
| GraphDB | 26 | 3 | 11 | 3 | 0 |
| Jena GeoSPARQL | 31 | 6 | 3 | 3 | 3 |
| QLever | 25 | 3 | 1 | 14 | 1 |

43 queries; timeout 300 s. Cold / best warm time in ms (`s` = seconds), row count in brackets.

| Workload | Query | tripletrail | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| micro nontopological | 1 Boundary_CLC | **1.52 s / 1.49 s** (44,834) | timeout | 22 s / 22 s (44,834) | error [1] |
| micro nontopological | 2 Envelope_CLC | **199 / 205** (44,834) | 6.84 s / 5.31 s (44,834) | 5.88 s / 5.89 s (44,834) | 319 / 254 (44,834) |
| micro nontopological | 3 ConvexHull_CLC | **523 / 539** (44,834) | 11 s / 11 s (44,834) | 7.75 s / 7.76 s (44,834) | error [2] |
| micro nontopological | 4 Buffer_GeoNames | **202 / 190** (21,990) | 1.56 s / 1.41 s (21,990) | error [3] | error [4] |
| micro nontopological | 5 Buffer_LGD | **733 / 718** (12,097) | 4.72 s / 4.61 s (12,097) | error [5] | error [6] |
| micro nontopological | 6 Area_CLC | 630 / 130 (44,834) | error [7] | 60 / 30 (44,834, 44,834 unbound) | 175 / 168 (44,834, 14 unbound) |
| micro selections | 7 Equals_LGD_GivenLine | **26 / 2.4** (1) | 1.67 s / 1.62 s (1) | 518 / 105 (1) | 24 / 23 (1) |
| micro selections | 8 Equals_GAG_GivenPolygon | 338 / 324 (1) | 577 / 563 (1) | **602 / 70** (1) | 74 / 71 (1) |
| micro selections | 9 Intersects_LGD_GivenPolygon | **55 / 14** (216) | 9.51 s / 9.39 s (216) | 124 / 111 (216) | 47 / 47 (216) |
| micro selections | 10 Intersects_CLC_GivenLine | **9.1 / 3.9** (20) | 7.57 s / 7.58 s (20) | 5.48 s / 5.41 s (20) | 540 / 531 (20) |
| micro selections | 11 Overlaps_CLC_GivenPolygon | **43 / 15** (132) | 40 s / 40 s (132) | 5.74 s / 5.70 s (132) | 741 / 688 (132) |
| micro selections | 12 Crosses_LGD_GivenLine | **87 / 1.3** (14) | 269 / 272 (14) | 147 / 44 (14) | 63 / 60 (14) |
| micro selections | 13 Within_GeoNames_GivenPolygon | **23 / 8.2** (136) | 17 s / 17 s (136) | 590 / 142 (136) | 26 / 25 (136) |
| micro selections | 14 Within_GeoNames_Point_Buffer | **102 / 102** (1) | 902 / 877 (150 *) | error [8] | error [9] |
| micro selections | 15 GeoNames_Point_Distance | **16 / 2.4** (153) | 201 / 128 (153) | 103 / 74 (153) | error [10] |
| micro selections | 16 Disjoint_GeoNames_GivenPolygon | **171 / 172** (21,854) | 17 s / 17 s (21,854) | 581 / 313 (21,854) | error [11] |
| micro selections | 17 Disjoint_LGD_GivenPolygon | **218 / 214** (11,881) | 10 s / 9.85 s (11,881) | 584 / 433 (11,881) | error [12] |
| micro joins | 18 Equals_GeoNames_DBPedia | **9.9 / 8.2** (91) | timeout | 272 s / - (0 *) | 74 / 68 (91) |
| micro joins | 19 Intersects_GeoNames_LGD | **9.0 / 9.0** (0) | timeout | timeout | 272 / 242 (0) |
| micro joins | 20 Intersects_GeoNames_GAG | **49 / 41** (18,689) | timeout | 9.04 s / 8.08 s (18,689) | 1.62 s / 1.59 s (18,689) |
| micro joins | 21 Intersects_LGD_GAG | **32 / 32** (13,318) | timeout | 5.14 s / 4.99 s (13,318) | 1.80 s / 1.75 s (13,321 *) |
| micro joins | 22 Within_GeoNames_GAG | **46 / 43** (18,689) | timeout | 17 s / 17 s (18,689) | 1.59 s / 1.59 s (18,689) |
| micro joins | 23 Within_LGD_GAG | **34 / 34** (10,673) | timeout | 8.13 s / 7.81 s (10,673) | 1.74 s / 1.77 s (10,676 *) |
| micro joins | 24 Within_CLC_GAG | **386 / 355** (34,083) | timeout | 42 s / 40 s (34,083) | 5.23 s / 5.10 s (34,083) |
| micro joins | 25 Crosses_LGD_GAG | **324 / 330** (2,645) | timeout | 8.63 s / 8.14 s (2,645) | 1.69 s / 1.66 s (2,639 *) |
| micro joins | 26 Touches_GAG_GAG | 1.96 s / 1.99 s (1,022) | 161 s / - (1,022) | **1.25 s / 1.20 s** (1,022) | 3.19 s / 3.16 s (1,192 *) |
| micro joins | 27 Overlaps_GAG_CLC | 5.39 s / 5.26 s (17,005 *) | timeout | timeout | **5.00 s / 5.01 s** (17,160) |
| micro aggregations | 28 Extent_GAG | 251 / 157 (1) | error [13] | 4.3 / 2.8 (325, 325 unbound) | error [14] |
| micro aggregations | 29 Union_GAG | 562 / 613 (1) | error [15] | 5.9 / 5.7 (325, 325 unbound) | error [16] |
| macro reversegeocoding | 0 Find_Closest_Populated_Place | 238 / 232 (1) | 193 / 136 (1) | **167 / 106** (1) | error [17] |
| macro reversegeocoding | 1 Find_Closest_Motorway | 235 / 224 (1, 1 unbound) | 91 / 75 (1, 1 unbound) | 79 / 50 (1, 1 unbound) | error [18] |
| macro mapsearch | 0 Thematic_Search | **4.2 / 2.6** (1) | 7.3 / 4.4 (1) | 11 / 7.7 (1) | 56 / 55 (1) |
| macro mapsearch | 1 Get_Around_POIs | **14 / 5.1** (13) | 182 / 179 (13) | 321 / 282 (13) | 84 / 72 (13) |
| macro mapsearch | 2 Get_Around_Roads | 14 / 9.2 (132, 60 unbound) | 180 / 177 (132, 60 unbound) | 1.18 s / 805 (132, 60 unbound) | 34 / 32 (132, 60 unbound) |
| macro rapidmapping | 0 Get_CLC_areas | **731 / 745** (30,453) | 203 s / - (30,453) | 15 s / 15 s (30,453) | timeout |
| macro rapidmapping | 1 Get_highways | **60 / 59** (4,559) | 162 / 157 (4,559) | 190 / 164 (4,559) | 195 / 199 (4,559) |
| macro rapidmapping | 2 Get_municipalities | **615 / 593** (248) | 2.57 s / 2.60 s (248) | 1.46 s / 950 (248) | error [19] |
| macro rapidmapping | 3 Get_hotspots | 3.23 s / 3.22 s (902,195, 902,195 unbound) | 93 s / 93 s (902,195, 902,195 unbound) | 36 s / 36 s (902,195, 902,195 unbound) | 29 s / 29 s (902,195, 902,195 unbound) |
| macro rapidmapping | 4 Get_coniferous_forests_in_fire | **8.1 / 6.6** (50) | 11 s / 11 s (50) | 1.01 s / 626 (50) | 847 / 830 (50) |
| macro rapidmapping | 5 Get_road_segments_affected_by_fire | 338 / 333 (17,275) | timeout | timeout | error [20] |
| macro computestatistics | 0 Count_CLC_categories | **13 / 4.7** (12) | 4.69 s / 4.74 s (12) | 5.46 s / 5.43 s (12) | 595 / 570 (12) |
| macro computestatistics | 1 Count_GeoNames_categories | **5.8 / 5.0** (8) | 171 / 159 (8) | 297 / 241 (8) | 66 / 63 (8) |
| macro computestatistics | 2 Count_GeoNames_categories_in_ContinuousUrbanFabric | **39 / 25** (1) | 12 s / 12 s (1) | 211 / 205 (1) | 78 / 77 (1) |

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
