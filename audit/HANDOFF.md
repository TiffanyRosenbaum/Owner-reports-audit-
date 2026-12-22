# Handoff notes (written 2026-12-21)

Read this with CLAUDE.md, then every file in audit/.

## Decisions made with Tiffany
- Daily email goes to Tiffany@, Finance@, Connie@ rosenbaumrealtygroup.com. Gmail send works (tested 2026-12-21).
- Recipients do NOT have Claude accounts. Never rely on claude.ai Artifact links for them (a private Artifact link needs a Claude login; a public link was rejected as too risky because the data has owner names and account numbers).
- Format: a SHORT email plus a real link to a Google Sheet built from the audit xlsx, shared with Finance@ and Connie@ (view). Details in audit/REPORT_FORMAT.md. Tiffany did not like the full report pasted in the email body.
- Email button: use a table cell with a solid background (styled spans were stripped, Tiffany saw no button).
- Sample emails sent to Tiffany only on 2026-12-21 used the 2026-10-01 numbers; none went to Finance or Connie.

## Blocked
- Google Drive and Google Sheets are connected on Tiffany's account but were NOT enabled in the session that wrote this, so no sheet could be made. A new session (and the daily routine's connector list) must have Google Drive and Google Sheets switched on.
- Before the first share to Finance@ and Connie@, show Tiffany the file name and people and get her yes.

## Not in the repo (lost)
- The scripts that built the 2026-10-01 reports (CSV loader, utility-vs-occupancy classifier, matching-reference finder, spreadsheet/markdown/dashboard writers, dashboard template) lived only in the session's temporary folder and are gone. What remains: the rules (audit/RULES.md, RENTVINE_DATA.md, APPFOLIO.md) and the finished outputs in reports/ (xlsx, dashboard HTML, markdown, baseline JSON). A new run must rebuild the pipeline from the rules, or reverse-engineer it from the 2026-10-01 xlsx tab layout (Gaps, Findings, Matching references, Utilities vs occupancy, AppFolio bills, Open items, Markup pairs, Blank property lines, First-time vendors, Contract and inactive, Water and sewer spikes, Fee-rate check, Data tie-out).
- Save any new scripts into a tools/ folder in the repo so they survive.

## Still open from the audit
- AppFolio Jan-Aug bills and renewals not audited (about one month per run).
- AppFolio resident-pays utilities checked for only a few properties.
- Rentvine unit-management-fee report blocked until a fee income account is set in accounting settings (cannot be fixed by this read-only audit).
- Latest audit is 2026-10-01; no run since.
- The repo has about 40 other claude/* branches from other sessions or runs; not reviewed.

## New clock (2026-12-22)
From 2027-01-01 the audit window starts Jan 1 and grows one day per run (through yesterday). See CLAUDE.md Settings.
