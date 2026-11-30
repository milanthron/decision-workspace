# DWS production opportunity storage and tracking
Release: FACTORIA-CR-DWS-20261129-01

## Authoritative structure
- State operations: STATE OPS → 2026 → month folders → opportunity packet.
- Federal operations: FEDERAL OPS → 2026 → month folders → opportunity packet.
- Each opportunity has one identifiable tracking record and one packet folder.
- The production indexes are 00 — STATE OPPORTUNITY INDEX and 00 — FEDERAL OPPORTUNITY INDEX.
- DWS Workflow Test - DIR Opportunities is test-only and is not production.

## Production index order
The first fourteen columns are fixed:
1. Record ID
2. Opportunity
3. Agency
4. Solicitation ID
5. Notice Type
6. Source Link
7. Packet Folder
8. Next Action Link
9. Next Action Details
10. Posted
11. Response Due
12. Discovery Status
13. Initial Triage
14. Recommended Posture

Additional governed columns follow: Report Status, Report Link, Appendix A Link, Relationship Intelligence Sync, Blockers.

## Link and persistence rules
Use descriptive clickable labels for links; retain full URLs in machine-readable artifacts. The spreadsheet is the index, and packet documents remain in the linked Drive folder. Formal analysis is incomplete until report, manifest, section-link registry, Appendix A, relationship register, and tracking fields are read back successfully.

## Workflow invariants
Use the governed source catalog and previous-weekday daily lookback, capped at three calendar days. Apply company-profile exclusions only; do not invent size or unclear-role exclusions. Preserve default SUB/PARTNER posture and RFI triage rules. Quick-analysis and report-only runs do not mutate persistent history without authorization.
