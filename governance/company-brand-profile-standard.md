# Reusable Company Brand Profile Standard v1.0

This standard governs company presentation independently from the company capability profile and DWS analytical report standard.

## Resolution order

Document generation resolves, in order:

1. Active company identity.
2. Active capability profile.
3. Active approved brand profile, when available.
4. Applicable DWS report standard.
5. Governed defaults for missing or unavailable brand fields.

The generator records the selected capability profile, brand profile, and report-standard versions in the machine-readable report manifest. External documents remain owner-reviewable drafts; generation never sends or publishes them automatically.

## Separation and privacy

Capability information controls what the company does and how opportunities are evaluated. Brand information controls presentation. DWS-STD-001 controls analytical content and organization. Do not merge these sources or overwrite federal/state capability information with commercial positioning.

Private contact data, asset provenance, private workspace links, and company-specific profiles remain in the private company workspace. Public GitHub may contain schemas, templates, defaults, and nonprivate implementation specifications only.

## Defaults and rendering limits

If a brand profile is missing, incomplete, or not approved, use a white or neutral background, Navy or readable neutral text, system-safe fallback fonts, descriptive links, no logo, no decorative fills, and accessible contrast. Report the fallback in the manifest or completion record. Do not invent assets or contact information.

If Newsreader, Hanken Grotesk, IBM Plex Mono, or another approved font is unavailable, use the declared fallback and disclose the substitution. Page numbering is automatic only where the generation environment supports it; otherwise disclose the limitation.

## Validation gates

- Validate the profile JSON against schemas/company-brand-profile.schema.json.
- Confirm the Markdown mirror represents the same version and approved values.
- Confirm profile resolution is independent of the report standard.
- Run a no-brand/default test and a differently branded test company through the same resolver.
- Confirm private fields are absent from public repository artifacts.
- Read back persisted private artifacts and generated manifest values.
