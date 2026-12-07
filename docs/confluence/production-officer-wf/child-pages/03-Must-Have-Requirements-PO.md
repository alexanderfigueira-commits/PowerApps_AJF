# Must Have Requirements - PO

> The requirements grouped by type, each with its acceptance criteria. Source: note "Mermaid Statistics & Financial Information requirements" (received 2026-12-07). Open questions live in the client question list (00).

## 1.0. Contractor onboarding requirements (focus)

| ID | Category | Requirement | Acceptance criteria | Priority |
|---|---|---|---|---|
| CO-1 | Access | Contractor users sign in to Mermaid with an external EC account | A contractor user can open the app with their own account; no shared accounts | Must |
| CO-2 | Visibility | Contractor sees only missions assigned to their company | Test with a contractor account: no other mission visible, in the app or in SharePoint | Must |
| CO-3 | Confidentiality | Contractor never sees basket order, budget, forecast, Insights, internal notes or weights | Same test as CO-2 for every restricted field (BR-3) | Must |
| CO-4 | Offer | Contractor submits the offer (amount + document) in the mission | Production Office sees it and can accept or return it with a message | Must |
| CO-5 | Cost | Contractor enters the estimated mission cost after the completion date | Field available from the completion date; mandatory to move on | Must |
| CO-6 | Invoice | Contractor uploads the final invoice and its reference | Mission reaches 100% when the invoice is in | Must |
| CO-7 | Notifications | Contractor is notified of new missions, accepted or returned offers, cost due (completion date, 2 days to respond), invoice due | E-mail sent at each event to the contractor contact(s) | Must |
| CO-8 | Progress | Contractor sees completion % and the missing steps of each mission | "My missions" shows % and next action | Should |
| CO-9 | Offboarding | Access removed when a person leaves or the contract ends | Removed user cannot sign in; periodic access review | Must |
| CO-10 | Adoption | Short guide and training for the contractor before go-live | Guide published; pilot on [x] missions passed | Should |

## 1.1. Business requirements

| ID | Category | Requirement | Acceptance criteria | Priority | Phase | Source |
|---|---|---|---|---|---|---|
| BR-1 | Financial monitoring | Monitor the real consumption of the basket order per contract | Committed, invoiced and remaining amounts visible per basket order | Must | 2 | Alain |
| BR-2 | Forecasting | Forecast consumption until the end of the contract | Forecast shown in Insights [method to agree] | Must | 2 | Alain |
| BR-3 | Confidentiality | Financial information visible **only** to the Production Office team, Spyridon VALSAMIS, Alain and Laura | Any other user, including contractors and requesters, cannot see the financial fields or Insights, in the app or in SharePoint | **Must** | 2 | Note |
| BR-4 | Resource allocation | Allocate missions fairly based on difficulty and workload | Ranking per resource available to management | Could | Final | Management |

## 1.2. Functional requirements

| ID | Category | Requirement | Acceptance criteria | Priority | Phase | Status |
|---|---|---|---|---|---|---|
| FR-1 | Numbering | Mission Requests numbered MR-00000, sequential, starting with the new contract on 1 March 2027 | First MR created on or after 1 March 2027 gets MR-00000; no gaps or duplicates | Must | 1 | To assess |
| FR-2 | Reporting | "All commissioners" option in reporting | Option available | Must | – | **Done as "College"** |
| FR-3 | Booking form | Numeric **Cost** field in each mission booking form | Accepts numbers only, in EUR [confirm], 2 decimals | Must | 2 | New |
| FR-4 | Booking form | **Ares reference** and **Invoice reference** per mission | Both fields stored and shown in the mission | Must | 2 | New |
| FR-5 | Financial | Estimated amount, actual amount, difference % and actual invoice per mission | Difference % = (actual − estimated) / estimated × 100, calculated, not typed | Must | 2 | New |
| FR-6 | Insights | New Financial section under Insights | Shows FR-5 data per mission and totals per basket order; only for BR-3 users | Must | 2 | New |
| FR-7 | Progress | Completion percentage per MR, increasing with each completed step, 100% when the contractor sends the final invoice | Percentage matches the agreed step list (see 02) | Should | 2b | To assess |
| FR-8 | Progress | Flag or icon in the Production Office default list view for missions with missing mandatory steps | Icon visible without opening the mission | Should | 2b | To assess |
| FR-9 | Notification | On the mission completion date, the contractor is notified to enter the estimated mission cost within 2 days | E-mail sent on the completion date; the financial process cannot continue until the cost is entered | Should | 2b | To assess; needs contractor in Mermaid |
| FR-10 | Resource allocation | Weight factor 1 to 5 per mission and work type (administrative, reporting, meetings, missions, complex) | Management can set and change weights | Could | Final | Future |
| FR-11 | Resource allocation | Ranking per resource = weights of missions completed in a period (e.g. one month) | Ranking shown to management [formula to agree] | Could | Final | Future |

## 1.3. Technical requirements

| ID | Category | Requirement | Acceptance criteria | Priority | Source |
|---|---|---|---|---|---|
| TR-1 | Tech stack | Changes built in the existing Mermaid application [confirm: Power Apps, SharePoint, Power Automate?] | Passes IT security review | Must | [ ] |
| TR-2 | Security | Financial data protected at data level, not only hidden on screen | A user outside BR-3 cannot read the data through SharePoint or a connector | Must | BR-3 |
| TR-3 | Numbering | Numbering is safe when two users create an MR at the same time | No duplicate MR numbers in a concurrency test | Must | FR-1 |
