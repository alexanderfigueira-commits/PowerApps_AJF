# Technical Analysis Decisions - PO

> This page records **how** each requirement will be built and **why**. Empty until the requirements are agreed. Decisions are copied from AV Central Deposit only when the client confirms they apply.

## 1. Guiding principles (proposed, same as AV Central Deposit)

1. **Use what the Commission already has.** Microsoft 365 only: Power Apps, SharePoint, Power Automate.
2. **The app enforces the rules.** SharePoint stores the data; the app decides what is valid.
3. **Simple before clever.** One way to do each thing.
4. **Nothing is lost.** Every request, decision and comment is stored with who and when.
5. **Every release can be rolled back.**

## 2. Decisions

| ID | Requirement | Decision | Why | We do not |
|---|---|---|---|---|
| TD-01 | TR-1 | [ ] | [ ] | [ ] |
| TD-02 (proposed) | BR-3, TR-2 | Financial data in a **separate SharePoint list** with unique permissions for the restricted group | Hiding fields on screen does not stop someone reading the list directly | Store the financial columns in the main MR list |
| TD-03 (proposed) | FR-5 | Difference % is **calculated**, never typed | One source of truth, no typing errors | Let users enter the percentage |
| TD-04 (proposed) | FR-1, TR-3 | MR number generated from a sequence with a Contract column, so the reset on 1 March 2027 does not clash with old numbers | Unique and traceable per contract | Reuse the SharePoint ID as the MR number |
