-- KNN on geography: the index (<->) orders candidates by sphere distance, so take 50 of them and
-- keep the 10 nearest by spheroid distance (tripletrail-bench#113)
SELECT iri FROM (
  SELECT iri, geom FROM signal
  ORDER BY geom::geography <-> ST_GeogFromText('SRID=4326;{{pt_wkt}}') LIMIT 50
) k ORDER BY ST_Distance(geom::geography, ST_GeogFromText('SRID=4326;{{pt_wkt}}'), true) LIMIT 10
