# DWS Research automation governance
Release: FACTORIA-CR-DWS-20261129-01

## Authoritative automation
- Automation: DWS Research
- Existing automation ID: Automation_f02729cc9e4c8191a04f47a750e4f204
- Schedule: Monday through Friday, 11:00 AM
- Time zone: America/Chicago
- Scheduler rule: update this automation in place; do not create a redundant DWS scheduler.

## Run contract
- One-time first-run exception: on 2026-11-30 at 1:30 PM America/Chicago, discover across the preceding 21 calendar days. After that run, discover only since the previous scheduled run, with a maximum three-calendar-day lookback. Monday covers since Friday; Tuesday through Friday cover the prior scheduled interval.
- Use the governed source catalog and verify qualifying notices against authoritative sources.
- Use production State/Federal indexes, year/month packet storage, and descriptive clickable artifact links.
- Preserve quick-analysis, report-only, formal-analysis, and production-workflow persistence boundaries.
- Discovery-only runs must not mark formal analysis, report generation, Appendix A, relationship-register synchronization, or owner approval complete.
- Relationship intelligence is incorporated at discovery and formal landscape stages through stable-identity deduplication, dated observations, historical preservation, and opportunity-scoped restrictions.
- No discovery-only CRM creation, outreach, bids, teaming commitments, or registrations.
- **Mandatory same-run website completion gate:** After a qualifying opportunity is persisted to the production index and its authorized packet link is available, upsert it into the existing DW Site Opportunities browser and Opportunity detail card using the production Record ID as the stable key. Complete the site write and readback before sending the run-completion email or marking the run complete. Reuse existing records on repeat discovery; never create duplicates. Treat Drive and the production index as authoritative.
- Use the existing site's source repository and publishing workflow. Inspect the current source and deployed version; do not assume the governance repository is the site application. Update the correct source/year/month group and matching detail card, preserve site access settings, validate the diff, push the exact source commit, package the configured static output, save and deploy a version of the existing site, then verify the deployed version and rendered row/card. Do not create a replacement site or scheduler.
- Do not stop at the absence of a direct record CRUD tool. Check the site's source repository, publishing tools, and browser readback path. If write or readback fails, retain the production index/packet writes, record DWS-D011, mark the run PARTIAL, report the exact failure and links, and never claim site propagation or defer it silently.

## Notification contract
After each run, email Jerry a confirmation before any downstream analysis or other progression. Include qualifying candidates, the next authorized action, the count and list of new or updated site records, production-index/packet/site writeback results, source links, production opportunity-folder and packet-folder links, and links to every artifact created or updated. If no candidates qualify, send a brief no-candidate result and the next review action. Report failed writes, unresolved identities, missing evidence, owner-review dependencies, site-write failures, and other blockers explicitly.

## Reference fixture
Texas Private Cloud Services — DIR-CPO-STS-603 is the validation fixture. Atos and Kyndryl are preliminary priority candidates; NTT DATA is a conflict-screening hold; Capgemini is excluded from active pursuit pending clarification; Deloitte and KPMG are adjacent ecosystem candidates. These are not confirmed bidders or verified teaming commitments. The owner-reviewed report is immutable until explicit report-revision authorization.
