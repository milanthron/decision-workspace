# Universal Opportunity Detail Completion Standard

**Proposal:** GIR-2026-12-29-02  
**Effective:** 2026-12-29  
**Owner:** Factoria governance  
**Applies to:** Decision Workspace (DW), all opportunity intake routes, production indexes, Google Drive packet storage, working analysis Docs, and the DW Site presentation layer.

## Rule

Whenever an opportunity is received, discovered, imported, manually entered, or identified through any source, DW must complete the opportunity-detail package before the opportunity can be reported as complete, advanced to the next interactive stage, or presented as a completed site card.

This rule applies equally to:

- Gmail or other email intake
- SAM.gov or another official source
- recurring research or saved searches
- Evidra or another research handoff
- manual entry
- spreadsheet or system import
- a referral, prime, subcontractor, or partner lead
- a correction or replay of an existing record

Intake route does not change the completion contract.

## Required detail package

Every qualifying opportunity must have:

1. A stable production Record ID.
2. A canonical production-index row using the fixed DWS tracking fields.
3. An official or controlling source link, with secondary discovery sources retained as context.
4. A production opportunity folder in the governed year/month Drive structure.
5. A distinct packet folder linked to the production record.
6. A working analysis Google Doc linked from the record.
7. Research notes separated into readable sections, not a single undifferentiated string. At minimum use Source and verification, Scope and fit, Response mechanics or dates, Next action, and Open facts or guardrails when applicable.
8. A next-action link and explicit next-action details.
9. A copy-ready continuation command beginning exactly with `@dw `. The command must include the stable Record ID, completed stage, next stage, source link, production and packet links, analysis link, recommended posture, guardrails, unresolved facts, intended writebacks, and readback requirements.
10. Discovery status, initial triage, recommended posture, report status, blockers, and relationship-intelligence sync status.
11. A synchronized DW Site opportunity card keyed by the stable Record ID.
12. Readback verification of the Drive folders, working Doc, production-index row, and site card before reporting completion.

## Completion gate

The opportunity is **DETAIL COMPLETE** only when all required package fields exist and readback succeeds.

If a required item is missing, the record must remain visibly incomplete. The system must not silently substitute browser-local state, a long notes string, a generic DWS link, or an unlinked folder.

The DW Site is a presentation surface. Drive and the production index remain authoritative. A site card cannot be used to prove completion unless its stable Record ID matches the production record and its links read back successfully.

## Recursive stage behavior

Every interactive stage must:

1. Create or revise the working analysis Doc.
2. Persist the production record.
3. Synchronize the site card by stable Record ID.
4. Read back the Doc, index row, and site card.
5. End with a copy-ready continuation command beginning `@dw ` unless the workflow is terminal.

A continuation command is part of the stage output, not an optional convenience.

## Change routing and dependents

Changes to this standard, DW schemas, scoring, outputs, workflow stages, or site-card fields route through Factoria change review and impact-check. Registered dependents include:

- DW skill and governed workflow documents
- Federal and State production opportunity indexes
- Google Drive year/month and packet-folder structure
- working analysis Docs
- DW Site opportunity browser and detail cards
- recurring discovery and import handoffs
- any future connector or API writeback

## Acceptance checks

A release satisfies this standard only if:

- a simulated manual, email, official-source, research-handoff, and import intake all produce the same required field set;
- notes render as separated sections;
- production and packet folder links are present;
- the working analysis link is present;
- the continuation command is present and begins with `@dw `;
- missing package items produce an incomplete warning;
- the existing Navy record reads back correctly in the index, Drive, Doc, and site;
- no browser-local-only data is required to see the result.
