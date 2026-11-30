# Discovery acceptance tests
Use synthetic fixtures only; no live opportunity ingestion.
1. All required sources successful, zero counts, valid evidence => COMPLETE.
2. Omitted source => PARTIAL, DWS-D001.
3. Access denied => PARTIAL, DWS-D003; counts null.
4. Missing evidence => PARTIAL, DWS-D009.
5. Raw or reviewed count mismatch => PARTIAL, DWS-D013.
6. Wrong date window => PARTIAL, DWS-D005.
7. Missing endpoint => PARTIAL, DWS-D012.
8. Index/site write failure => PARTIAL, DWS-D010/D011.
9. Repeat stable ID => no duplicate.
10. Verify private log readback and email summary; no production mutation during tests.
11. Verify authoritative skill and automation use same registry and standard; validate every endpoint and site read-only activity view before release.
