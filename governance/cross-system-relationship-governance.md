# DWS cross-system relationship governance
Release: FACTORIA-CR-DWS-20261129-01
Scope: DWS, Evidra, LISearch, HubSpot

## System responsibilities
| System | Governing responsibility |
|---|---|
| DWS | Procurement-driven discovery; prime/subcontractor landscape research; opportunity-specific qualification; relationship-intelligence history; contract and award intelligence. |
| Evidra | Broader business-opportunity research; company offering alignment; business-development qualification; evidence-based prospect development. |
| LISearch | Professional contact discovery; LinkedIn research; professional relationship intelligence. |
| HubSpot | Qualified company/contact records; relationship management; approved business-development activities; engagement and communication history. |

## Shared identity and handoff contract
All handoffs use the existing stable company identity where available. A handoff must carry:
- company_id or identity_status (VERIFIED, PARTIALLY_VERIFIED, REVIEW_REQUIRED, UNVERIFIED).
- legal_name, verified domain/website, aliases, and source provenance.
- opportunity_id and originating system.
- evidence[] with source URL/label, observed date, and claim or finding.
- relationship types, opportunity-specific disposition, restrictions/conflicts, and next action.
- qualification_status, crm_eligibility, routing_status, and synchronization_status.
- historical observation references; never overwrite prior opportunity assessments.

## Boundaries
DWS owns procurement and award intelligence. Evidra owns broader business-prospect qualification. LISearch owns professional contact discovery. HubSpot is downstream of qualification and routing, not the discovery register. Do not create a competing company identity system or redundant scheduler. Discovery alone does not authorize CRM creation, outreach, bids, or teaming commitments.

## Qualification and synchronization
A company/contact may be handed to HubSpot only when existing CRM qualification and routing rules are satisfied, identity is sufficiently verified, required evidence is attached, and the synchronization status is explicitly recorded. Incomplete offering fit, unresolved contact routing, or missing owner details remain field-level gaps; they do not silently become approval. Every intended sync is read back by stable ID, with partial or failed association recorded as failed handoff.

## Privacy
The central DWS register is private. Do not publish private company intelligence, contact records, private workspace links, or register URLs to public GitHub. GitHub stores schemas, workflow rules, and non-sensitive governance only.
