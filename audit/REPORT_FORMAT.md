# Report format

Save the same content as `reports/YYYY-MM-DD.md`. Also write the spreadsheet and the dashboard (see CLAUDE.md). Daily email (decided 2026-12-21 with Tiffany): a SHORT email plus a link to a Google Sheet. Recipients (see CLAUDE.md Settings) do NOT have Claude accounts, so never link to a claude.ai Artifact or dashboard. Do not attach files (too large to send) and do not paste the whole report into the body.
1. Build a Google Sheet from `reports/YYYY-MM-DD-audit.xlsx` (all tabs) with the Google Drive and Google Sheets connectors, so the team can filter by property, vendor, GL account and paid status.
2. Share the sheet (view access) with Finance@rosenbaumrealtygroup.com and Connie@rosenbaumrealtygroup.com. The first time, show Tiffany the file name and the two people and wait for her yes; after her yes, repeat daily without asking.
3. Send the email with Gmail send_message and an htmlBody: a data-status box, four number tiles (red lines, yellow lines, red unpaid $, red paid $), a real clickable button to the sheet (use a table cell with a solid background color; styled spans get stripped by Gmail), the top 5-6 red unpaid items (property, issue, vendor and ref, GL account, amount, action), one line each for resident-pays utilities and open items, and a SAMPLE-free footer. Use inline styles.
4. If Drive or Sheets is unavailable, still send the short email, say at the top that the sheet link is missing, and do not guess a link.
5. If the data pull failed or is incomplete, still send and say so at the very top.
Use:

Subject: "Owner Statement Audit — <Mon DD> — 🔴 <n> red / 🟡 <n> yellow" (or "✅ No red flags")

Body, in this order:
1. DATA STATUS (Rentvine rows checked; AppFolio coverage; any failures or checks not run)
2. Dollars at risk: total RED unpaid $ and RED already-paid $
3. 🔴 RED — FIX TODAY (unpaid first). Each item: Owner — Property, Unit / what is wrong / vendor, acct, ref, amount, date / what was checked / action / link
4. 🟡 YELLOW — PLEASE REVIEW
5. 💧 POSSIBLE LEAKS / UTILITY SPIKES (and resident-pays utilities billed to owners)
6. 🔁 OPEN ITEMS STILL OPEN (with days open from the first-seen date in audit/OPEN_ITEMS.md)
7. ✅ RESOLVED SINCE LAST REPORT (compare to the previous reports/baseline-*.json)
8. 📋 WATCH LIST CHANGES (new or changed non-8%/10% only)
9. Caught-and-voided count; known exceptions skipped count

Keep it to what a person must act on. Count both "lines" and "grouped items" and say which one a number is.
