# Contractor Onboarding into Mermaid

**Status:** Draft for review. Version 2, rewritten 2026-12-07 with the technical-writing pass.
**Audience:** Production Office team, product owner, Power Platform owner, the contractor's coordinator.
**Focus:** This is the main subject of the analysis (agreed with the project manager, 2026-12-07). The other Mermaid changes (numbering, financial Insights, resource weighting) appear only where they affect what the contractor sees or does.

---

## 1. What this page covers

Today the contractor works outside Mermaid. Offers, cost estimates and invoices reach the Production Office by email, and the team types them into Mermaid. Onboarding gives the contractor their own access to Mermaid, so they do their part of each mission there.

This page answers four questions:

1. Who are the contractor users, and how do they get access?
2. What can they see and do?
3. What do they do on each mission, and when are they reminded?
4. How do we roll this out safely?

Open questions are marked with an ID such as **H3**. All of them are collected in section 8.

---

## 2. Terms used in this page

| Term | Meaning in this page |
|---|---|
| Mission | One piece of work booked by the Production Office. Each mission has an MR number. |
| MR number | The identifier of a mission, such as MR-00001. The numbering rule changes on 1 March 2027 (see question G1 in the client question list). |
| Contractor user | A person at the contractor company who signs in to Mermaid. |
| Completion % | The share of a mission's steps that are done. Each step has a weight (section 7). |
| Offer | The contractor's price proposal for a mission. |
| Estimated cost | The contractor's forecast of what the mission will cost. |
| Invoice | The final bill for a mission, with its reference and file. |

---

## 3. Why onboard the contractor

| Today | With the contractor in Mermaid |
|---|---|
| Offers, cost estimates and invoices arrive by email and are typed in again | The contractor enters them in the mission directly |
| The Production Office chases missing information by email | Mermaid reminds the contractor automatically |
| Nobody sees at a glance what is missing on a mission | Completion % and a flag show the missing steps to both sides |
| The financial process waits for information nobody is tracking | The financial process for a mission cannot move on until the contractor's steps are done |

---

## 4. Who the contractor users are

We are working on these assumptions. Each one needs confirmation before build.

| Question | Working assumption | Open question |
|---|---|---|
| How many contractor companies? | One, under the new contract starting 1 March 2027 | **H1** |
| How many people at the contractor will use Mermaid? | A few: a coordinator and possibly a finance contact | **H2** |
| Do they already have an EC or EU Login account? | Probably not. They would be external (guest) users, as with AV Central Deposit. | **H3** |
| Who sends offers, and who sends invoices? | Possibly different people | **H4** |

---

## 5. Roles and what each role can see

### 5.1 Roles

| Role | Who | What they can do |
|---|---|---|
| Contractor coordinator | Main contact at the contractor | See their missions, submit offers, mark steps done, enter the estimated cost, upload invoices, reply to messages |
| Contractor finance | Billing contact at the contractor (only if needed) | Enter the estimated cost and upload invoices. Nothing else. |
| Production Office | Production Office team | Everything they do today, plus accept or return contractor input |
| Finance viewer | Spyridon Valsamis, Alain, Laura | Insights and all financial fields |

### 5.2 What the contractor can and cannot see

| Information | Contractor can see it? | Reason |
|---|---|---|
| Missions assigned to their company | Yes | This is their work |
| Missions of other companies or internal missions | No | Confidentiality |
| Mission details: date, place, description, contacts | Yes | They need these to do the job |
| Their own offer, estimated cost, invoice reference and invoice file | Yes, they enter these | They provide them |
| Actual amount and difference % on their own missions | To decide (**H8**) | May be sensitive |
| Basket order, allocated budget, remaining budget, forecast | No | Restricted (requirement BR-3) |
| Insights, financial and statistics, College reporting | No | Restricted (BR-3) |
| Internal notes, difficulty weights, resource ranking | No | Internal to the Production Office |
| Completion % and missing steps on their missions | Yes | So they know what to do next |

**Rule:** These limits must hold at data level, through SharePoint permissions per item or separate lists. Hiding fields in the app is not enough. A contractor who opens the SharePoint list directly must see the same limits as in the app.

---

## 6. Getting access

### 6.1 What we know

- Microsoft's guidance for canvas apps shared with guests says that Entra B2B external collaboration must be enabled on the tenant where the app lives. It is on by default, but an admin may have changed it. Source: [Share a canvas app with guest users](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/share-app-guests)
- An admin or Guest Inviter adds the guest in Microsoft Entra ID.
- The guest needs a Power Apps licence that covers the connectors the app uses. A SharePoint user licence alone does not let the app run.
- Per-user and per-app plans cover standard and premium connectors. The licence included with Office covers standard connectors only.

### 6.2 What to confirm

| Topic | Point to settle | Owner |
|---|---|---|
| Licence type and who pays | Which licence each contractor user gets, and who pays for it. The licence depends on the connectors Mermaid uses (**G2**). Payment is the most likely cause of delay (**H5**). | Product owner and Power Platform owner |
| SharePoint sharing | External sharing must be allowed on the Mermaid site, with permissions scoped to the contractor's items | Power Platform owner |
| Requesting access | Who asks (Production Office), who approves, and how long it takes | Product owner |
| Removing access | Access ends when a person leaves the contractor or the contract ends | Production Office |

---

## 7. What the contractor does on each mission

Diagram (FigJam, with the open questions pinned to each step): https://www.figma.com/board/Gl3toWJr62XdvAtDmdSP0I

The step weights are our proposal. The client must approve them (question G8).

| Step | What happens | What the contractor does in Mermaid | Reminder to the contractor | Completion % |
|---|---|---|---|---|
| 1 | Production Office books the mission | Nothing. The mission appears under "My missions". | "New mission assigned: [MR number]" | 20% |
| 2 | Contractor quotes | Submits the offer: amount and document | Reminder if no offer after [x] days | 40% |
| 3 | Production Office accepts the offer and commits it on the basket order | Nothing. They see "Offer accepted", or "Returned" with a message. | Message when the offer is accepted or returned | 60% |
| 4 | The mission takes place | Confirms completion (**H10**) | None | Not counted |
| 5 | Completion date reached | Enters the estimated mission cost within 2 days | On the completion date: "Enter the cost within 2 days". Reminder on day 2. Escalation to the Production Office after that (**G11**). | 80% |
| 6 | Invoicing | Uploads the final invoice and its reference | Reminder if no invoice after [x] days (timing to agree with the client, **H11**) | 100% |

**Rule:** Until step 5 is done, the financial process for the mission cannot continue.

---

## 8. Open questions

These IDs match the client question list (00-Client-Question-List-PO.md). Ask the project manager first, then the client. Answers update the sections above.

| ID | Question | Why it matters |
|---|---|---|
| H1 | Is there one contractor company or several? | Decides whether we need separate data scopes per company |
| H2 | How many people at the contractor will use Mermaid? | Drives licence cost and the test plan |
| H3 | Do they already have an EC or EU Login account? | Decides the account setup route |
| H4 | Who sends offers, and who sends invoices? | Decides the roles in section 5 |
| G2 | What does Mermaid look like today, including its connectors and flows? | Decides which licence each user needs |
| H5 | Who pays for and assigns the contractor's licences? | Most likely cause of delay |
| H8 | Can the contractor see the actual amount and the difference % on their own missions? | Sets the visibility rule |
| H9 | Can the contractor message the Production Office inside a mission? | Sets the contractor's features |
| H10 | Does the contractor confirm that the mission took place, or does the Production Office? | Changes step 4 |
| H11 | Which notifications does the contractor need, and to which mailbox? | Sets the reminder rules in section 7 |
| H14 | Can we pilot with the contractor on a few missions before go-live? | Sets the rollout in section 9 |
| H12 | Does the contractor go live with the new contract on 1 March 2027, and does that match the MR numbering reset? | Sets the rollout date |
| G8 | Does the client approve the step weights in section 7? | Drives the completion % |
| G11 | Who handles a missed cost entry after the escalation? | Sets the last reminder |

---

## 9. Rolling out the onboarding

| Step | Owner | Notes |
|---|---|---|
| Agree roles and visibility (sections 5.1 and 5.2) | Product owner | Sign off before any build |
| Create accounts, licences and permissions | Power Platform owner | Test with one contractor account first |
| Build the contractor screens and flows | Analyst or developer | Contractor home page: "My missions", with completion % and the next step for each |
| Pilot on a few missions | Production Office with the contractor | Check they see only their missions and no financial data |
| Short guide and training for the contractor | Analyst | One page: how to send an offer, enter the cost, upload an invoice |
| Go live with the new contract | Product owner | Align with the numbering reset |
| Support contact | Production Office | Who the contractor contacts when stuck |

---

## 10. Risks

| Risk | Impact | How we reduce it |
|---|---|---|
| The contractor sees restricted financial data | High | Permissions at data level. Test with a real contractor account before go-live. |
| Licences or guest access are not ready in time | High | Start the access request early. This is outside the app team's control. |
| The contractor keeps sending email instead of using Mermaid | Medium | Make Mermaid the only accepted channel, if the contract allows it. Short training. |
| Contractor staff leave but keep their accounts | Medium | An offboarding step and a regular access review |
