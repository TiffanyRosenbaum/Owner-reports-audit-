# Report format

Save the same content as `reports/YYYY-MM-DD.md`. Also write the spreadsheet and the dashboard (see CLAUDE.md). Email the full report every day, in the email body, to the recipients in CLAUDE.md Settings. Recipients do NOT have Claude accounts, so never rely on an Artifact or dashboard link. Send with Gmail send_message and an htmlBody: a SAMPLE-free email with a data-status box, four number tiles (red lines, yellow lines, red unpaid $, red paid $), then the same sections as reports/YYYY-MM-DD.md as plain HTML tables (dollars at risk, red unpaid, red already paid, red settings, yellow, resident-pays utilities top 15, open items, resolved). Use one <style> block and plain tables; keep the body under 100 KB (Gmail clips longer mail). Do not attach files (too large to send). If the data pull failed or is incomplete, still send and say so at the very top. Use:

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
