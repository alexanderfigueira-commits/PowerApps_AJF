# Form Field Specifications - PO

> New and changed fields in Mermaid. Fields marked 🔒 are financial and only visible to the restricted group (BR-3).

| Section | Field | Type | Mandatory | Rule / validation | Editable by | Visible to | Phase |
|---|---|---|---|---|---|---|---|
| Mission | MR number | Text, auto | Auto | MR-00000, sequential from 1 March 2027 | Nobody | All | 1 |
| Booking | Cost 🔒 | Number (EUR, 2 decimals) [confirm] | [Yes at booking?] | ≥ 0 | Production Office | Restricted group | 2 |
| Booking | Ares reference | Text | [At which step?] | Format Ares(YYYY)NNNNNNN [confirm] | Production Office | [All or restricted?] | 2 |
| Financial | Estimated amount 🔒 | Number (EUR) | Yes, within 2 days of completion | ≥ 0 | Contractor / Production Office | Restricted group (+ contractor for own mission?) | 2 |
| Financial | Actual amount 🔒 | Number (EUR) | Yes to reach 100% | ≥ 0 | Production Office | Restricted group | 2 |
| Financial | Difference % 🔒 | Calculated | Auto | (actual − estimated) / estimated × 100 | Nobody | Restricted group | 2 |
| Financial | Invoice reference 🔒 | Text | Yes to reach 100% | [ ] | Production Office / Contractor | Restricted group | 2 |
| Financial | Invoice file 🔒 | Attachment | [ ] | PDF | Contractor / Production Office | Restricted group | 2 |
| Financial | Basket order 🔒 | Lookup | Yes | Links the mission to the contract budget | Production Office | Restricted group | 2 |
| Progress | Completion % | Calculated | Auto | From completed steps (see 02) | Nobody | Production Office (+ contractor?) | 2b |
| Planning | Work type | Choice | [ ] | Administrative, Reporting, Meetings, Missions, Complex [confirm list] | Production Office | Management | Final |
| Planning | Difficulty weight | Number 1–5 | [ ] | 1 = easiest | Management | Management | Final |

> Open point: the note mentions both a "Cost" field in the booking form and an "estimated amount". Are they the same value (the accepted offer) or two different ones? See question G3.
