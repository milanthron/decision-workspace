# DWS Workflow Update — 2026-11-28

This change set applies the approved Decision Workspace workflow rules to the repository's core analyzer and triage add-ons.

## Changes

- Initial discovery is limited to notices originally published within the previous 30 calendar days.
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
