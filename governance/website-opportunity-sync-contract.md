# DWS website opportunity synchronization contract — v0.2 (intake-only)
Status: GOVERNED BEHAVIOR; deployed interface remains unverified. Supersedes v0.1 recurring-upsert assumptions.

## Responsibility boundary
The website opportunity card is an intake/navigation entry, not the live analytical record. Create it once during authorized discovery/intake using a stable Record ID and links to the source, packet and document locations. The authoritative index, evaluation document, Appendix A and private relationship register own evolving analysis, status and evidence. Existing cards must not be routinely updated or read back during evaluation stages or scheduled research cycles.

## When website writes are allowed
1. Authorized creation of a missing initial card during intake.
2. Explicit owner request to modify a card.
3. Necessary correction to card identity or essential access links.
For cases 2–3, use authenticated update-only by stable Record ID, verify readback and no duplicates. Do not silently create a replacement. For case 1, verify absence by Record ID before creation and read back after creation.

## Stage completion
After initial card creation is verified, website write access is NOT a mandatory evaluation-stage gate unless a card modification is authorized/required above. Do not block ARGOS Prime Landscape closure solely because an existing card cannot be updated. Document and index writes, report timing, relationship history, and any independent governance/deduplication requirements remain mandatory. GitHub synchronization does not wait on website updates.

## Deduplication
Preserve one canonical active Record ID and historical discovery evidence. The ARCHIVE-DISCOVERY- prefix is a provisional convention, not an independently verified production identity schema; do not rewrite archived records without schema verification.

## Deployment acceptance, when intake/card edits are in scope
Verify authenticated create-if-absent, get-by-Record-ID, update-only, stable identity, duplicate prevention and readback for interactive intake and scheduled discovery. Do not require these operations for analysis stages that leave an existing card unchanged. Never place private relationship intelligence or credentials in public GitHub.

Related issue: https://github.com/milanthron/decision-workspace/issues/1 — re-scope from mandatory recurring website synchronization to intake creation and exceptional corrections.
