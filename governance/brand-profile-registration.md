# Factoria registration — reusable company brand profile

- Change identifier: FACTORIA-CR-DWS-20261129-01
- Governed system: Decision Workspace / DWS
- Registration status: IMPLEMENTED — READBACK VERIFIED
- Active profile version: 1.0.0
- Public schema: schemas/company-brand-profile.schema.json
- Public implementation standard: governance/company-brand-profile-standard.md
- Resolver reference: scripts/resolve_brand_profile.py
- Test reference: tests/brand-profile-resolution-test.json
- Private canonical JSON artifact: CLT__the-cintman-group__BRAND_PROFILE__ACTIVE__2026-11-30.json
- Private human-readable mirror: CLT__the-cintman-group__BRAND_PROFILE__ACTIVE__2026-11-30.md
- Private storage: existing Cintman company-profile folder
- Related capability profile: existing active Cintman capability profile; no duplicate capability record created
- Related analytical standard: DWS-STD-001 v1.3

## Dependencies and boundaries

The capability profile remains the source for company capabilities, evidence, qualifications, and opportunity evaluation. The brand profile controls presentation only. DWS-STD-001 controls analytical content and organization. Private contacts, asset provenance, and private workspace links are not stored in public GitHub.

Brand resolution uses the approved profile when available and governed defaults otherwise. External documents require owner review and are not automatically published or sent. The current owner-reviewed analytical report and the existing DWS Research scheduler were not modified.

## Verification

- JSON artifact readback: verified.
- Markdown mirror readback: verified.
- Public schema syntax and required structure: verified.
- Approved/default/alternate-company resolver test: passed.
- Public/private separation check: passed.
- Skill update and remote persistence: verified.
