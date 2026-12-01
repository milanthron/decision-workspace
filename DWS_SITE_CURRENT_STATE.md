# DWS Site Current State and Dashboard Review

Updated: 2026-11-28

## Current dashboard state

The published Decision Workspace dashboard currently includes:

- Centered Dashboard heading
- Open Factoria session
- Open DWS session
- Add Opportunity
- Active opportunities
- Review ready
- Respond
- Profile readiness
- Full-width Recent opportunities list

The dashboard does not duplicate the workflow guide or decision loop. Those remain under Help & Information.

## Dashboard information to consider next

These are recommendations for review only. They are not implemented by this record.

1. **Needs attention**
   - Opportunities waiting for owner review
   - Missing source links, dates, packet files, or key evidence
   - Unresolved profile or eligibility gaps

2. **Time pressure**
   - Deadlines in the next 7 days
   - Deadlines in the next 30 days
   - Notices that are aging beyond the active research window

3. **Research freshness**
   - Last DWS research run
   - New candidates since the last run
   - Sources or records needing verification

4. **Pursuit posture**
   - SUB opportunities
   - Partner or mentor-protege targets
   - PRIME opportunities only when the profile supports that path
   - RFI items marked RESPOND, MONITOR, or PASS

5. **Evidence and packet status**
   - Candidates with enough metadata for triage
   - Candidates awaiting selective packet review
   - Candidates with a Drive folder or missing document location

6. **Decision history**
   - Recent Go, No-Go, Monitor, and Pass decisions
   - A compact reason or next action for each
   - Links back to the opportunity record and evidence

## Design constraint

The dashboard should remain a decision surface rather than a second workflow guide. The first screen should emphasize current action, timing, attention items, and the small set of records that need the owner's next decision.


## 2026-12-01 implementation verification

- The existing private DW Decision Workspace site is at deployed version 53. The source application change for the ARGOS fixture is in the existing Site source repository and advances the existing record in place by production Record ID `FED-2026-12-01-HM047627ARGOS`.
- The detail card now exposes the analysis Doc link, Stage 2 Fit/Feasibility recommendation, unresolved NAICS mismatch, owner decision gate, and a copy-ready `@dw ` continuation prompt. The site source commit is `ced4100820e920395e10c782e33e647d294200d6`; production deployment succeeded and browser readback confirmed the updated detail card after reload.
- This site presentation is downstream of the production Federal Opportunity Index and the ARGOS packet. It is not an alternate source of truth.
- The active DW runtime skill now gates every authorized analysis stage on a native packet Doc, production index write, website upsert, and readback, then emits the recursive continuation prompt. The deployed-site changes and runtime skill are separate implementations; this repository records the governed behavior and verification evidence.
- ARGOS analysis Doc: https://docs.google.com/document/d/1Qo7rUbhAfXOolkCDbFjeK1n5PW8To5jNC9UbIPaWtaM/edit
- Federal index: https://docs.google.com/spreadsheets/d/10YGVhqbO2vOPOnY5d7G0z0a3gAkrnrzZe6rqc5BWxYE/edit
