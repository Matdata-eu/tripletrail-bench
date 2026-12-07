| Engine | Load (s) | Index / start (s) | On disk |
|---|---|---|---|
| tripletrail | 2.1 | 0.5 | 582 MiB |
| GraphDB | 24.8 | 17.9 | 671 MiB |
| Jena GeoSPARQL | 18.2 | 3.2 | 1,256 MiB |
| QLever | 10.4 | 0.3 | 221 MiB |

| Engine | Answered | Answered, some values unbound | Timeout | Error | Fastest complete answer |
|---|---|---|---|---|---|
| tripletrail | 40 | 3 | 0 | 0 | 36 |
| GraphDB | 26 | 3 | 11 | 3 | 1 |
| Jena GeoSPARQL | 31 | 5 | 3 | 4 | 2 |
| QLever | 25 | 3 | 1 | 14 | 1 |

43 queries; timeout 300 s. Cold / best warm time in ms (`s` = seconds), row count in brackets.

| Workload | Query | tripletrail | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| micro nontopological | 1 Boundary_CLC | **1.54 s / 1.48 s** (44,834) | 22 s / 20 s (44,834) | 22 s / 21 s (44,834) | error [1] |
| micro nontopological | 2 Envelope_CLC | **198 / 209** (44,834) | 8.47 s / 8.31 s (44,834) | 5.72 s / 5.70 s (44,834) | 277 / 235 (44,834) |
| micro nontopological | 3 ConvexHull_CLC | **551 / 547** (44,834) | 12 s / 12 s (44,834) | 7.50 s / 7.46 s (44,834) | error [2] |
| micro nontopological | 4 Buffer_GeoNames | **189 / 186** (21,990) | 1.41 s / 1.17 s (21,990) | error [3] | error [4] |
| micro nontopological | 5 Buffer_LGD | **704 / 707** (12,097) | 3.40 s / 3.32 s (12,097) | error [5] | error [6] |
| micro nontopological | 6 Area_CLC | **624 / 146** (44,834) | error [7] | 16 s / 15 s (44,834) | 112 / 111 (44,834, 14 unbound) |
| micro selections | 7 Equals_LGD_GivenLine | **24 / 2.7** (1) | 3.12 s / 3.06 s (1) | 467 / 116 (1) | 24 / 22 (1) |
| micro selections | 8 Equals_GAG_GivenPolygon | 324 / 314 (1) | 1.30 s / 1.24 s (1) | **541 / 68** (1) | 73 / 69 (1) |
| micro selections | 9 Intersects_LGD_GivenPolygon | **57 / 14** (216) | 23 s / 23 s (216) | 192 / 93 (216) | 42 / 45 (216) |
| micro selections | 10 Intersects_CLC_GivenLine | **12 / 4.0** (20) | 13 s / 13 s (20) | 5.15 s / 4.86 s (20) | 545 / 475 (20) |
| micro selections | 11 Overlaps_CLC_GivenPolygon | **42 / 14** (132) | 90 s / 90 s (132) | 592 / 629 (132) | 676 / 662 (132) |
| micro selections | 12 Crosses_LGD_GivenLine | **89 / 2.0** (14) | 435 / 431 (14) | 154 / 55 (14) | 62 / 57 (14) |
| micro selections | 13 Within_GeoNames_GivenPolygon | **25 / 8.6** (136) | 40 s / 40 s (136) | 498 / 164 (136) | 26 / 24 (136) |
| micro selections | 14 Within_GeoNames_Point_Buffer | **100 / 98** (1) | 1.55 s / 1.52 s (150 *) | error [8] | error [9] |
| micro selections | 15 GeoNames_Point_Distance | **15 / 3.1** (153) | 190 / 121 (153) | 105 / 83 (153) | error [10] |
| micro selections | 16 Disjoint_GeoNames_GivenPolygon | **175 / 167** (21,854) | 41 s / 40 s (21,854) | 524 / 351 (21,854) | error [11] |
| micro selections | 17 Disjoint_LGD_GivenPolygon | **228 / 226** (11,881) | 23 s / 23 s (11,881) | 568 / 471 (11,881) | error [12] |
| micro joins | 18 Equals_GeoNames_DBPedia | **11 / 9.0** (91) | timeout | timeout | 70 / 68 (91) |
| micro joins | 19 Intersects_GeoNames_LGD | **9.3 / 8.7** (0) | timeout | timeout | 249 / 226 (0) |
| micro joins | 20 Intersects_GeoNames_GAG | **45 / 40** (18,689) | timeout | error [13] | 1.57 s / 1.49 s (18,689) |
| micro joins | 21 Intersects_LGD_GAG | **31 / 30** (13,318) | timeout | 6.17 s / 5.23 s (13,318) | 1.65 s / 1.63 s (13,321 *) |
| micro joins | 22 Within_GeoNames_GAG | **42 / 39** (18,689) | timeout | 18 s / 17 s (18,689) | 1.49 s / 1.48 s (18,689) |
| micro joins | 23 Within_LGD_GAG | **33 / 33** (10,673) | timeout | 7.98 s / 8.01 s (10,673) | 1.59 s / 1.68 s (10,676 *) |
| micro joins | 24 Within_CLC_GAG | **359 / 341** (34,083) | timeout | 44 s / 43 s (34,083) | 4.83 s / 4.79 s (34,083) |
| micro joins | 25 Crosses_LGD_GAG | **309 / 330** (2,645) | timeout | 8.44 s / 8.19 s (2,645) | 1.57 s / 1.61 s (2,639 *) |
| micro joins | 26 Touches_GAG_GAG | 2.05 s / 2.11 s (1,022) | timeout | **1.44 s / 1.43 s** (1,022) | 3.06 s / 3.05 s (1,192 *) |
| micro joins | 27 Overlaps_GAG_CLC | 5.14 s / 5.05 s (17,005) | timeout | 102 s / - (17,005) | **4.79 s / 4.74 s** (17,160 *) |
| micro aggregations | 28 Extent_GAG | 256 / 154 (1) | error [14] | 6.3 / 3.9 (325, 325 unbound) | error [15] |
| micro aggregations | 29 Union_GAG | 615 / 630 (1) | error [16] | 3.9 / 3.2 (325, 325 unbound) | error [17] |
| macro reversegeocoding | 0 Find_Closest_Populated_Place | 245 / 231 (1) | **158 / 113** (1) | 173 / 126 (1) | error [18] |
| macro reversegeocoding | 1 Find_Closest_Motorway | 227 / 214 (1, 1 unbound) | 87 / 76 (1, 1 unbound) | 76 / 48 (1, 1 unbound) | error [19] |
| macro mapsearch | 0 Thematic_Search | **4.2 / 3.7** (1) | 6.2 / 4.4 (1) | 7.6 / 4.6 (1) | 55 / 55 (1) |
| macro mapsearch | 1 Get_Around_POIs | **16 / 5.3** (13) | 204 / 197 (13) | 318 / 293 (13) | 85 / 75 (13) |
| macro mapsearch | 2 Get_Around_Roads | 18 / 9.2 (132, 60 unbound) | 254 / 246 (132, 60 unbound) | 1.10 s / 855 (132, 60 unbound) | 31 / 29 (132, 60 unbound) |
| macro rapidmapping | 0 Get_CLC_areas | **754 / 696** (30,453) | 9.21 s / 9.15 s (30,453) | 15 s / 14 s (30,453) | timeout |
| macro rapidmapping | 1 Get_highways | **60 / 61** (4,559) | 149 / 136 (4,559) | 187 / 165 (4,559) | 194 / 186 (4,559) |
| macro rapidmapping | 2 Get_municipalities | **581 / 586** (248) | 1.81 s / 1.89 s (248) | 1.44 s / 922 (248) | error [20] |
| macro rapidmapping | 3 Get_hotspots | 3.35 s / 3.33 s (902,195, 902,195 unbound) | 21 s / 21 s (902,195, 902,195 unbound) | 35 s / 35 s (902,195, 902,195 unbound) | 26 s / 25 s (902,195, 902,195 unbound) |
| macro rapidmapping | 4 Get_coniferous_forests_in_fire | **6.8 / 5.8** (50) | 16 s / 16 s (50) | 1.05 s / 771 (50) | 971 / 835 (50) |
| macro rapidmapping | 5 Get_road_segments_affected_by_fire | 340 / 340 (17,275) | timeout | timeout | error [21] |
| macro computestatistics | 0 Count_CLC_categories | **16 / 6.0** (12) | 7.51 s / 7.51 s (12) | 5.16 s / 4.93 s (12) | 559 / 554 (12) |
| macro computestatistics | 1 Count_GeoNames_categories | **6.0 / 4.8** (8) | 187 / 178 (8) | 308 / 252 (8) | 69 / 66 (8) |
| macro computestatistics | 2 Count_GeoNames_categories_in_ContinuousUrbanFabric | **56 / 38** (1) | 20 s / 20 s (1) | 229 / 212 (1) | 85 / 79 (1) |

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
13. Jena GeoSPARQL 20 Intersects_GeoNames_GAG: ('Connection aborted.', RemoteDisconnected('Remote end closed connection without response'))
14. GraphDB 28 Extent_GAG: HTTP 500: Query evaluation error: Unknown function 'http://www.opengis.net/def/function/geosparql/aggBoundingBox'
15. QLever 28 Extent_GAG: Not supported: Function "<http://www.opengis.net/def/function/geosparql/aggBoundingBox>" is currently not supported by QLever.
16. GraphDB 29 Union_GAG: HTTP 500: Query evaluation error: Unknown function 'http://www.opengis.net/def/function/geosparql/aggUnion'
17. QLever 29 Union_GAG: Not supported: Function "<http://www.opengis.net/def/function/geosparql/aggUnion>" is currently not supported by QLever.
18. QLever 0 Find_Closest_Populated_Place: Unsupported unit of measurement for distance.
19. QLever 1 Find_Closest_Motorway: Unsupported unit of measurement for distance.
20. QLever 2 Get_municipalities: Not supported: Function "<http://www.opengis.net/def/function/geosparql/boundary>" is currently not supported by QLever.
21. QLever 5 Get_road_segments_affected_by_fire: Not supported: Function "<http://www.opengis.net/def/function/geosparql/difference>" is currently not supported by QLever.
