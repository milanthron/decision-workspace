# DWS Test Backlog

**Updated:** 2026-11-30

This backlog records workflow behavior that still needs to be tested or connected. It does not change runtime behavior by itself.

## Workflow item 1 — Find or receive candidates

### Not fully exercised

1. **Governed source-catalog lookup**
   - Load the active source catalog before discovery.
   - Confirm the source is authorized for research.
   - Preserve the catalog entry and source provenance in the candidate record.
   - Confirm that a catalog entry does not grant account access or collection authority.

2. **Evidra-to-DWS handoff**
   - Evidra discovers or receives a candidate.
   - Evidra passes the normalized candidate to DWS.
   - DWS receives the candidate without losing source links, dates, identifiers, or provenance.
   - Record handoff status and timestamp.

3. **Multi-source discovery**
   - Test SAM.gov.
   - Test Texas ESBD and Texas DIR.
   - Test relevant agency procurement and forecast pages.
   - Test prime contractor vendor or subcontractor portals.
   - Test public award data.
   - Test optional authorized indexes and saved searches.

4. **Candidate deduplication**
   - Detect the same opportunity found through more than one source.
   - Preserve all source links while maintaining one canonical candidate.
   - Record conflicting dates or identifiers for review.

5. **Source limitation handling**
   - Record when a source is inaccessible, stale, incomplete, login-gated, or missing attachments.
   - Continue with available metadata without inventing missing fields.
   - Route the candidate for owner review when source limitations affect triage.

6. **Initial candidate record persistence**
   - Confirm where the normalized candidate is stored before second-pass analysis.
   - Verify that the record can be retrieved by agency, source, solicitation number, title, and publication date.
   - Confirm that first-pass discovery does not write to Drive unless explicitly authorized.

7. **Boundary between discovery and second pass**
   - Verify that first-pass discovery does not perform historical award research, vendor-registration reconciliation, or full document analysis.
   - Verify that those actions begin only after owner selection.

## Completed for the DIR test

- Recent-first discovery window applied.
- Candidate metadata captured.
- Initial profile comparison performed.
- Sub/Partner posture preserved.
- Candidate links presented for owner review.
- No document downloads or Drive writes performed.

## Approved end-to-end workflow acceptance tests

1. **Mode boundary test**
   - Run quick analysis and confirm no persistent history mutation.
   - Run report-only and confirm no persistent history mutation.
   - Run formal analysis with authorized writeback and verify report, relationship register, tracker, and history readback.

2. **Targeted document-review test**
   - Identify the minimum solicitation documents needed for a subcontractor or prime decision.
   - Confirm unnecessary packet files are not processed.
   - Preserve evidence references and unknowns.

3. **Discovery-lookback test**
   - Confirm recurring daily discovery uses only the previous weekday and no more than three calendar days.
   - Confirm Monday covers since Friday.
   - Confirm secondary sources are not treated as official verification.

4. **Pursuit-rule test**
   - Confirm SUB/PARTNER is the default posture.
   - Confirm PRIME or BOTH requires evidence-based justification.
   - Confirm size, unclear role, or apparent prime-only scope does not create an arbitrary exclusion.
   - Confirm RFI outputs remain RESPOND, MONITOR, or PASS.

5. **Relationship-intelligence test**
   - Confirm mentor-protégé opportunities are prioritized where verified.
   - Confirm repeated discovery reuses the identity and appends observations.
   - Confirm owner review remains the final approval gate.

## Later workflow tests

- Workflow item 2 processing after candidate receipt.
- Vendor/subcontractor registration reconciliation.
- Agency approved-vendor and contract-holder checks.
- Prime and subcontractor landscape research.
- Historical predecessor and award research.
- Full DWS report and decision output.
