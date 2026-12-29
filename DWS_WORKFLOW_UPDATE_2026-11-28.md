# DWS Workflow Update — 2026-11-30

This change set applies the approved Decision Workspace workflow rules to the repository's core analyzer and triage add-ons.

## Changes

- Recurring daily discovery searches only since the previous weekday, with a maximum three-calendar-day lookback. Initial or on-demand discovery remains recent-first and must not become a broad historical scan without authorization.
- First pass is link-first and metadata-first; no document downloads or Drive writes.
- Full analysis follows owner selection and attachment of relevant material.
- Recent vendor and partner landscape research defaults to a 12-month lookback.
- Predecessor contract and award research may extend farther back when the selected opportunity's contract duration or recompetition history requires it.
- Broad historical site scans are not performed.
- Historical awards and subcontractors are used in the second pass for a selected recent candidate.
- Default posture is SUB/PARTNER as well as PRIME.
- Only active company-profile exclusions and hard stops may exclude a candidate.
- Large opportunities, apparent prime-only opportunities, adjacent NAICS/PSC, unclear initial roles, and existing curriculum/material requirements do not by themselves exclude a candidate.
- Retained candidates must include a potential Cintman role, value added, likely counterpart, capability wedge, evidence needed, and guardrails or eligibility concerns.
- Prime Landscape prioritizes evidence-backed Mentor-Protégé programs, primes seeking protégés or small-business partners, relevant smaller subcontractors, HUB partners, and resellers.
- Unsupported relationships and contacts remain unverified rather than inferred.

## Updated source files

- `rfp_analyzer.txt`
- `Prime_Landscape_Addon.json.txt`
- `RFI-Triage-Intellegence.txt`

## Schedule amendment

The recurring DWS research schedule now runs Monday through Friday at 11:00 AM America/Chicago.

For new-opportunity discovery, each run searches only since the previous scheduled run, with a maximum lookback of three calendar days:

- Monday covers notices published since Friday.
- Tuesday through Friday cover notices published since the prior scheduled run.
- The 30-day and broad historical windows do not apply to recurring new-opportunity discovery.
- Historical predecessor, award, and subcontractor research remains a separate second-pass activity.
- Each run sends the owner a next-step email with candidate links, status, blockers, and the action needed to move each candidate forward.

## Folder and document link handoff

When a DWS workflow step authorizes folder or document creation, use the DWS Google Drive folder structure and existing opportunity or packet folders as the storage and review path. Record the opportunity-folder URL, packet-folder URL, and links to each document or spreadsheet created or updated. The post-run email must include those links alongside the source link, candidate status, blockers, and next step. Routine discovery still remains link-first and metadata-first and does not create packet documents unless explicitly authorized.

## Production transition

The DWS workflow is now live. Scheduled research uses the production Google Drive structure under the DWS root folder, including State Ops and Federal Ops year/month folders and their production opportunity key spreadsheets. Retired test workbooks and test spreadsheets must not be used, updated, or cited. Qualifying candidates are linked to production opportunity folders and included in the post-run email with source, folder, packet, and created/updated document links.

## Canonical profile and website sync

The company profile is canonical in the governed profile JSON and its regenerated human-readable mirror. The Decision Workspace website is a read-only presentation layer and must not write profile changes back to the canonical record.

When an owner updates the profile through ChatGPT or another authorized LLM system:

1. Validate the proposed change, evidence, affected sections, and downstream scoring or guardrail impact.
2. Update the canonical profile JSON first.
3. Regenerate the profile mirror and append the dated change-log entry.
4. Reconcile the updated profile to the governed Drive/Project/Library copies.
5. Update the website profile payload, profile version, and last-synchronized timestamp.
6. Publish the site and verify that the read-only view reflects the new profile.

The website must display a clear instruction that profile changes are made through the LLM governance workflow. This provider-neutral contract applies whether the authorized system is ChatGPT, Claude, Gemini, or another approved LLM.

## Current profile synchronization record

As of 2026-11-28, the canonical active profile records these key-personnel credentials as VERIFIED: PMP #1953276, CSP-SM, and PMC-VI. The website payload was corrected to match that canonical state after a stale embedded payload displayed CLIENT-ATTESTED labels. The deployed read-only site is now synchronized to the canonical profile. Future profile updates must regenerate the site payload from the canonical profile rather than editing an independent website copy.

## Profile page navigation

The read-only profile view presents each primary section as a collapsible disclosure: Identity & Contact; Positioning & Pursuit Strategy; Capabilities & Offerings; Procurement Identifiers; Evidence & Credibility; Delivery, Capacity & Economics; Guardrails & Decision Settings; and Enabled DWS Add-ons. A centered, sticky jump navigation remains available while scrolling and opens the selected disclosure without routing the user to another application view.

The profile view retains the Company Profile navigation label and profile version. It displays a separate governed-page notice stating that the page can only be modified through the command-line workflow. The notice includes an Open Factoria to edit the profile action. The action opens ChatGPT with only `@factoria` prefilled, so the user can enter the requested change without implying that any change has already been made.

The site uses browser Back and Forward navigation as the primary history controls; no competing in-app Back button is displayed.

## Workflow guide and future updates

The Workflows & Intakes page now reflects the approved thirteen-step DWS sequence: discover or receive; capture metadata; deduplicate and verify; align and triage; stage the packet; review only needed documents; perform detailed evaluation; research primes and relationship intelligence; recommend decision and posture; generate the report; persist relationship intelligence; update tracking and history under the selected mode; and route to owner review and approval. Quick analysis and report-only execution do not modify persistent history unless authorized. It also explains supported intake types, selective review boundaries, and the distinction between the canonical profile and the read-only Site.

The page includes a human-readable color legend: blue for inputs, metadata, source material, evidence, or analysis; gold for verification, screening, triage, or attention; green for human-approved or usable review stages; and red for decisions, risks, exclusions, or control boundaries. Color is always paired with a text label.

The site now includes a first visual workflow map. Detailed linked maps for individual stages remain future work.

## Approved end-to-end opportunity workflow

The production workflow is governed as a thirteen-step sequence:

1. Discover or receive the opportunity through the governed source catalog.
2. Capture minimum metadata.
3. Deduplicate and verify against the authoritative source.
4. Align to the active company profile and perform initial triage.
5. Stage the production opportunity and packet links when authorized.
6. Review only the solicitation documents necessary for the pursuit decision.
7. Perform detailed analytical evaluation.
8. Research prime contractors and relationship intelligence, prioritizing verified mentor-protégé paths.
9. Recommend a decision and pursuit posture, with SUB/PARTNER as the default.
10. Generate the applicable analytical report and supporting artifacts.
11. Persist Appendix A and private relationship intelligence.
12. Update opportunity tracking and compact history only under the selected mode and authorization.
13. Route the result to owner review and approval.

Execution boundaries:

- Quick analysis/comparison provides decision guidance and does not change persistent history unless explicitly authorized.
- Report-only execution generates the report without changing opportunity history unless explicitly authorized.
- Formal analysis performs the applicable report, relationship-intelligence, and authorized history gates.
- Production workflow uses the governed source catalog, production Drive/index structure, targeted packet review, and owner-review gate.
- Secondary sources remain discovery leads; official sources control verification.
- Do not create registrations, send outreach, submit bids, or write CRM records without a separate approved handoff.

## Current site additions

The current Decision Workspace deployment also includes:

- Opportunities as a collapsible navigation group containing Opportunity Intake, Opportunity Queue, and History.
- Help & Information as a collapsible navigation group containing Workflows & Intakes.
- Company Profile as a standalone navigation item.
- Internal-owner chat actions on the Dashboard and below Decision Review: Open Factoria session and Open DWS session. Both open ChatGPT with only the relevant skill mention prefilled.
- Collapsible controls that start closed after refresh.
- Browser Back and Forward as the primary navigation controls.

## Opportunity workflow map

The visual map shows the opportunity path from discovery through recording:

```mermaid
flowchart TD
  A[Discover or receive] --> B[Capture and normalize]
  B --> C[Deduplicate, verify, and triage]
  C --> G1{Approval Gate 1: select for deeper review}
  G1 --> D[Stage and review needed materials]
  D --> E[Evaluate and recommend SUB, PRIME, BOTH, or RFI path]
  E --> G2{Approval Gate 2: record pursuit decision}
  G2 --> F[Record report, history, evidence, and next step]
```

Application touchpoints represented in the map include the governed source catalog, SAM.gov, Texas ESBD/DIR, agency forecast pages, prime portals, Evidra research, DWS, the canonical profile JSON and mirror, Google Drive and Sheets, Gmail notifications, and governed CRM connections such as HubSpot. Factoria remains the governance layer for profile, site, and workflow changes.


The workflow map now places touchpoints inside each stage box and uses representative visual badges for systems and artifacts, including SAM.gov, Texas ESBD/DIR, agency forecasts, prime portals, Evidra, DWS, canonical profile records, Google Drive, packet files, Compliance, Pricing, Gmail, and HubSpot. The badges are visual markers rather than substitute logos or claims of vendor endorsement.

## Workflow map view

The Opportunity Workflow Map is now a separate item under Help & Information in the DWS navigation. Workflows & Intakes remains the explanatory workflow guide, while the separate map view presents the visual stage boxes, approval gates, and in-box application badges.

The map follows the governed production pattern: each stage is a distinct box; touchpoints remain inside the related box; approval gates are visually distinct; representative application markers are paired with text labels; and color is supported by a legend rather than used alone.


## Universal opportunity-detail completion gate

Effective 2026-12-29 under Factoria proposal GIR-2026-12-29-02, every intake route now follows one opportunity-detail completion contract. Email, official-source discovery, recurring research, manual entry, imports, referrals, research handoffs, and corrections must all produce the stable production Record ID, canonical index row, official source link, production opportunity folder, packet folder, working analysis Doc, separated research-note sections, next-action details, copy-ready `@dw ` continuation command, status/triage/posture/blocker fields, and synchronized site card. The record is not complete until Drive, Doc, index, and site readback succeeds. Missing items must be shown as incomplete rather than inferred from browser-local state. See `governance/OPPORTUNITY_DETAIL_COMPLETION_STANDARD.md` for the required fields, recursive stage behavior, acceptance checks, and registered dependents.
