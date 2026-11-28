# DWS and Site Future Updates

**Updated:** 2026-11-28

This backlog records approved or requested future capabilities that should remain available for later implementation. Items are not active until explicitly selected.

## Skill backlog

### Vendor/subcontractor registration ledger

Maintain a governed record of organizations where Cintman has registered or submitted a vendor, supplier, subcontractor, partner, reseller, or supplier-diversity profile.

Suggested fields:

- Organization name and canonical ID
- Registration type
- Portal or vendor-program name
- Official registration URL
- Registration status: VERIFIED, NOT_FOUND, NEEDS_REVIEW, or EXPIRED
- Date checked or submitted
- Account/profile URL
- Capabilities, categories, NAICS/NIGP/PSC selections
- Contact or procurement role
- Source evidence
- Notes and next action

### Second-pass reconciliation

For every newly discovered prime, subcontractor, reseller, or relevant agency:

- Compare it against the registration ledger.
- Identify whether Cintman is already registered.
- Find the official vendor, supplier, subcontractor, partner, reseller, or approved-vendor portal when no registration is recorded.
- Add the official link and registration opportunity to the second-pass output.
- Do not create accounts, submit registrations, accept terms, or modify profiles without explicit owner authorization.

### Organization profile enrichment

Create a structured profile for relevant organizations that stores vendor-registration links, supplier-diversity information, agency contract-holder or approved-vendor evidence, procurement contacts, and related portal links.

## Site backlog

### Vendor and subcontractor registration workspace

Add a future workspace where the owner can:

- View the registration ledger
- See organizations already registered with
- Review newly discovered registration opportunities
- Open official registration links
- Track registration status and owner follow-up
- Maintain organization profiles and portal/contact information

The site should support review and tracking first. Account creation and registration submission remain owner-authorized actions.

## Governance

These are future implementation items. No vendor or subcontractor registrations were created or changed by this update.

- Workflow test backlog: [DWS_TEST_BACKLOG.md](DWS_TEST_BACKLOG.md)

### Opportunity packet folder link

Each opportunity record should include:

- `opportunity_folder_url`
- `opportunity_folder_id`
- `packet_storage_status`: NOT_CREATED, CREATED_EMPTY, PARTIAL, or READY_FOR_ANALYSIS
- `packet_files_present`
- `last_packet_check`

The spreadsheet and site should expose the folder link so the owner can place solicitation PDFs and attachments in the designated folder. DWS should read accessible PDFs and other supported documents from that folder when the opportunity reaches READY_FOR_FULL_ANALYSIS.
