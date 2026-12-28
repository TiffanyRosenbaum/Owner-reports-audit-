# Coverage checklist (a run is complete only when all boxes are ticked)

## Cached Rentvine months (data/bills/)
- [x] 2026-01  [x] 2026-02  [x] 2026-03  [x] 2026-04  [x] 2026-05  [x] 2026-06  [x] 2026-07  [x] 2026-08 (all tied 2026-11-23)
- [x] 2026-09 (tied 4,054 rows)  [x] 2026-10 (re-pulled 2026-11-30, tied 4,619 rows)  [x] 2026-11 (re-pulled 2026-11-30, tied 3,759 rows; re-pull again next run)
All Jan-Nov cached; Oct and Nov re-pulled 2026-11-30.
- [x] 2026-11 re-pulled 2026-12-14 (3,970 rows, tied; grew from 3,759)  [x] 2026-12 (1-14, 3,108 rows, tied; re-pull again next run). Property (576) and lease (1,665) CSVs saved in data/rentvine/ (2026-12-14).

## Every full audit
- [x] Row counts and totals tie to report header for every month
- [x] analyze_full.py run (audit/scripts/analyze_full.py + build_findings.py + build_outputs.py; inputs: property and lease report CSVs) on all months combined
- [~] Check 1 renewals: 4 of 8 suspect units verified + OI-010; unpaid renewals not individually verified; AppFolio fees not linkable
- [x] Check 2 fee settings name-vs-config + AppFolio Phase 1 (effective-rate review NOT run)
- [x] Check 3 account map (first-time vendor >$500 NOT run) across all months
- [x] Check 4 duplicates (Rentvine) across all months (reference, account+service month, vendor/property/amount)
- [~] Check 5 utilities: occupancy for ALL bills done; spikes vs trailing 3 months only (last-year baseline NOT pulled)
- [~] (2026-12-14: AppFolio Nov re-pull returned only 194 of ~1,375 lines and a full-month Dec request timed out; Dec 1-14 pulled as two weeks inline (91 lines), reviewed by eye, NOT cached; fee settings re-pulled, 688 props/245 flagged unchanged; renewals NOT re-pulled) (2026-11-30: Oct 1,566 and Nov 1,375 lines re-pulled; AppFolio fee settings/renewals NOT re-pulled) AppFolio bills Jan-Nov cached in data/appfolio/bills/ (completeness UNCONFIRMED; AppFolio occupancy/electric/spike checks not run)
- [x] Every OPEN_ITEMS row re-checked
- [x] Report .md, .xlsx, dashboard .html, baseline .json saved; committed and pushed
- [~] Drive: 11 monthly ledger sheets "Bills YTD 2026-MM" + audit xlsx uploaded (split approved; no single combined master sheet). 2026-11-30: Oct and Nov sheets re-uploaded, 11-23 versions renamed '(superseded 2026-11-23 pull)', 'Owner Statement Audit 2026-11-30' xlsx added
- [x] 2026-12-14: Drive: Bills YTD 2026-11 and 2026-12 re-uploaded (old ones renamed superseded) and 'Owner Statement Audit 2026-12-14' added; still no single master sheet
- [x] Dashboard Artifact published (https://claude.ai/artifact/SfXdUHfCdH3RbLf3uTghdA, v6 = 2026-12-14)  - [x] Email sent 2026-12-14  - [x] Push notification sent 2026-12-14
- 2026-12-21 (Monday FULL): Nov (3,997 rows) and Dec 1-21 (3,341 rows) re-pulled and tied; property (579) and lease (1,691) CSVs saved in data/rentvine/ (2026-12-21). [~] AppFolio: Dec 1-21 returned 83 vendor-only lines inline (not cached, reviewed by eye); Oct/Nov not re-pulled; fee settings/renewals NOT re-pulled. [ ] Drive/email/Artifact/push ticks: see bottom of file.
- RUN 2026-12-14 = INCOMPLETE (AppFolio unconfirmed; no master Drive sheet; checks listed in report top)
- 2026-12-21: [x] Drive: Bills YTD 2026-11 and 2026-12 re-uploaded (old ones renamed superseded 2026-12-21), 'Owner Statement Audit 2026-12-21' added; still no single master sheet. [x] Dashboard Artifact updated (https://claude.ai/artifact/SfXdUHfCdH3RbLf3uTghdA, v7 = 2026-12-21). [x] Email sent 2026-12-21. [x] Files committed and pushed. [x] Push notification sent 2026-12-21.
- RUN 2026-12-21 = INCOMPLETE (AppFolio unconfirmed: Dec 1-21 vendor-only inline, Oct/Nov/fees/renewals not re-pulled; no master Drive sheet; Check 2 effective-rate, Check 3 first-time vendor not run)
- 2026-12-28 (Monday FULL): [x] Nov (3,997 rows) and Dec 1-28 (3,797 rows) re-pulled and tied; property (580) and lease (1,696) CSVs saved; Nov/Dec 2025 pulled to data/bills-2025/ for spike baseline. [x] Full analysis on all 12 months. [x] Check 1: 10/22 double renewal fees all 8 verified; OI-010 re-checked. [~] Check 2 effective rate: rough November estimate only. [~] Check 3 first-time vendor: Nov-Dec only. [x] Check 4 (plus two-vendor same-amount / same-account-month checks). [~] Check 5 spikes: last-year baseline for Nov/Dec only. [ ] AppFolio: NOT pulled (connector sign-in refused). [x] Open items re-checked (OI-013/014/015 not: AppFolio). [x] Report, xlsx, dashboard, baseline saved. [~] Drive: audit sheet + Nov/Dec ledgers uploaded; single master 'Bills YTD' NOT uploaded (over size limit). [ ] Sheet not shared with Finance/Connie (needs Tiffany's yes). [x] Dashboard Artifact updated.
- 2026-12-28: [x] Email sent to Tiffany, Finance, Connie. [x] Files committed and pushed (branch claude/upbeat-archimedes-ockjxg, which now holds the full cache and scripts). [x] Push notification sent.
- RUN 2026-12-28 = INCOMPLETE

