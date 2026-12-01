# DWS website opportunity synchronization contract — implementation specification v0.1
Status: PROPOSED / NOT DEPLOYED. Issue: https://github.com/milanthron/decision-workspace/issues/1

## Identity and authority
- Canonical identity: exact immutable production Record ID, scoped to the authoritative opportunity index. Do not use solicitation number or display title alone as a key.
- The Federal Opportunity Index is the authoritative production record; the website is a downstream projection, not the source of truth.
- The website service must expose authenticated get-by-Record-ID and idempotent upsert-by-Record-ID to both interactive DW and scheduled DWS Research service identities. Least privilege, audit logging and secret management belong in deployment, not prompts or this public repository.
- The service must return the stable ID, revision/version, operation outcome (created/updated/unchanged), and readback timestamp. A missing card must not silently create a new one when the requested operation is update-only.
- Preserve source links and private-document access controls; do not publish private relationship-register data or confidential contents on a public card.

## Safe execution
1. Read authoritative index row and verify uniqueness of its active Record ID; if multiple active rows, stop for reconciliation.
2. Read existing website card by stable Record ID. For an existing record, use update-only with revision guard; for an absent record, use create-if-absent only when explicitly authorized by workflow.
3. Upsert only approved fields: identity, source and packet links with appropriate access controls, current workflow stage, disposition, next action, evidence/report links and blocker summary. Never convert an unknown to verified.
4. Read back by Record ID, compare every required field, and verify only one matching card exists. On conflict, refetch and reconcile; do not blindly retry a create.
5. Persist sync outcome and timestamp to the authorized tracking record. Do not advance completion gates on failed website write/readback.
6. Repeated execution with identical source revision must be a no-op, and a repeated update must never create a duplicate card.

## Archive/deduplication governance
- Retain historical discovery observations, original source and dates; one canonical active row per Record ID.
- An archive alias such as ARCHIVE-DISCOVERY-<record-id> is a provisional local convention, NOT established as an authoritative standard. Verify with the actual DWS production identity schema before normalizing or migrating archived rows.
- Record original stable ID in audit metadata; do not overwrite a canonical row or delete historical evidence.

## Verification matrix
- Interactive identity: authenticated read, update-only, readback, repeat update, zero duplicates.
- Scheduled identity: same checks with its own permissions, without creating a second fixture.
- Failure tests: 401/403, timeout, stale revision, duplicate active index row, duplicate site card, missing card, partial write.
- Reconciliation: website fields match index, report and appendix references; private register remains private.
- Evidence: deployment environment/version, execution identity class (not tokens), test IDs, before/after revision, readback results, timestamps and owner of unresolved blockers.

This document is an implementation contract, not evidence that the DWS Site is deployed or accessible.
