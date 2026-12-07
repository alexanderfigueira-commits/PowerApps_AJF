# Process and Workflow - PO

> Current Mission Request process in Mermaid and the changes this work brings. Source: note "Mermaid Statistics & Financial Information requirements".

## 1. Current workflow (as described in the note)

1. A mission request (MR) is booked in Mermaid. [Who books it: Production Office or requester? confirm]
2. The contractor submits an **offer** for the mission.
3. The Production Office **accepts the offer** and **commits** the amount against the **basket order** of the contract.
4. The mission takes place.
5. The contractor sends the **final invoice**, which often differs from the offer (up or down).
6. [Who checks and pays the invoice, and where it is recorded today: confirm]

Gap: steps 3 and 5 are not compared anywhere in Mermaid, so the basket order shows commitments, not real consumption.

## 2. New workflow

### 2.1. Steps and completion percentage (Phase 2b, to assess)

The weights per step are a proposal to agree with the Production Office.

| Step | Actor | Action | Output | Completion % [proposal] |
|---|---|---|---|---|
| 1 | [Production Office] | Book the mission (MR number, Cost, Ares reference) | MR created | 20% |
| 2 | Contractor | Submit the offer | Offer amount | 40% |
| 3 | Production Office | Accept the offer and commit it on the basket order | Committed amount | 60% |
| 4 | Contractor | After the completion date, enter the estimated mission cost (within 2 days, automatic reminder) | Estimated amount | 80% |
| 5 | Contractor | Send the final invoice | Invoice ref, actual amount, difference % | 100% |

A mission below 100% after its completion date shows a flag in the Production Office default list view.

### 2.2. Notifications

| When | Who | Message |
|---|---|---|
| Completion date | Contractor | Enter the estimated mission cost within 2 days; the financial process cannot go further without it |
| Completion date + 2 days, still empty [proposed] | Production Office | Cost missing for MR-xxxxx |

### 2.3. Numbering

From 1 March 2027 (new contract), every new MR gets the next number from MR-00000. MRs from the old contract keep their number. [How do we tell them apart: prefix, contract column? see G1]
