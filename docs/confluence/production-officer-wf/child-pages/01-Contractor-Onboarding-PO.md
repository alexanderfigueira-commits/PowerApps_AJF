# Contractor Onboarding into Mermaid - PO

> **This is the focus of the analysis** (PM direction, 2026-12-07). Today the contractor works outside Mermaid: offers, cost and invoices reach the Production Office by [e-mail, confirm] and are typed in by the team. Onboarding means the contractor gets their own access to Mermaid and does their part of each mission there.
>
> The numbering, financial Insights and resource weighting changes are context: they matter here only where they touch what the contractor sees or does.

## 1. Why onboard the contractor

| Today | With the contractor in Mermaid |
|---|---|
| Offers, cost estimates and invoices arrive outside Mermaid and are re-typed | The contractor enters them in the mission directly |
| The Production Office chases the contractor for missing information | Mermaid reminds the contractor automatically (2 days after completion for the cost) |
| Nobody sees at a glance what is missing per mission | Completion % and a flag show the missing steps to both sides |
| The financial process waits for information nobody is tracking | The mission cannot move to invoicing until the contractor's steps are done |

## 2. Who the contractor users are

| Question | Working assumption | To confirm |
|---|---|---|
| One contractor company or several? | One, under the new contract starting 1 March 2027 | H1 |
| How many people at the contractor use Mermaid? | A few: a coordinator plus [crew / finance] | H2 |
| Do they have an EC account? | External accounts (EU Login / `ext.ec.europa.eu`), like AV Central Deposit external users | H3 |
| Who at the contractor sends offers, who sends invoices? | Possibly different people (coordinator vs finance) | H4 |

## 3. Access and roles

### 3.1 Proposed roles

| Role | Who | Can do |
|---|---|---|
| CONTRACTOR COORDINATOR | Contractor's main contact(s) | See missions assigned to the contractor, submit offers, mark steps done, enter the estimated cost, upload the final invoice, reply to messages |
| CONTRACTOR FINANCE [if needed] | Contractor's billing person | Enter the estimated cost and upload invoices only |
| PRODUCTION OFFICE | Production Office team | Everything they do today, plus accept / return contractor input |
| FINANCE VIEWER | Spyridon VALSAMIS, Alain, Laura | Insights and all financial fields |

### 3.2 What the contractor sees and does not see

| Information | Contractor | Why |
|---|---|---|
| Missions assigned to their company | Sees | Their work |
| Missions of other contractors (if any) or internal missions | **Does not see** | Confidentiality |
| Mission details (date, place, description, contacts) | Sees | Needed to do the job |
| Their own offer amount, estimated cost, invoice ref, invoice file | Sees and enters | They provide it |
| Actual amount and difference % | [Sees for own missions? confirm, H8] | Could be sensitive |
| Basket order, allocated budget, remaining budget, forecast | **Does not see** | BR-3 restricted |
| Insights (financial and statistics), College reporting | **Does not see** | BR-3 restricted |
| Internal Production Office notes, difficulty weights, resource ranking | **Does not see** | Internal |
| Completion % and missing steps of their missions | Sees | So they know what to do |

> The contractor's limits must hold at data level (SharePoint permissions per item or separate lists), not only on screen. A contractor who opens the SharePoint list directly must see the same thing as in the app.

### 3.3 Getting access [to verify with the Power Platform owner]

| Topic | Point to settle |
|---|---|
| Account | Guest (B2B) accounts in the EC tenant, or existing EU Login external accounts |
| Licence | External users need a Power Apps licence to run the app (assigned in the EC tenant or brought from their own organisation) [verify current licensing] |
| SharePoint | External sharing must be allowed on the Mermaid site; contractor permissions scoped to their items |
| Request for access | Who asks for it (Production Office), who approves, how long it takes |
| Offboarding | Access removed when a person leaves the contractor or the contract ends |

## 4. The contractor journey per mission

Diagram (FigJam, with the open questions pinned to each step): https://www.figma.com/board/Gl3toWJr62XdvAtDmdSP0I

The step weights are a proposal (question G8).

| Step | What happens | Contractor action in Mermaid | Notification to contractor | Completion % |
|---|---|---|---|---|
| 1 | Production Office books the mission (MR number) | None | New mission assigned: MR-xxxxx | 20% |
| 2 | Contractor quotes | Submit the offer (amount, document) | Reminder if no offer after [x] days | 40% |
| 3 | Production Office accepts the offer and commits it on the basket order | None; sees "Offer accepted" | Offer accepted / returned with a message | 60% |
| 4 | Mission takes place | [Confirm completion? H10] | None | – |
| 5 | Completion date reached | Enter the estimated mission cost within 2 days | On the completion date: "Enter the cost within 2 days"; [reminder on day 2, escalation to the Production Office after, G11] | 80% |
| 6 | Invoicing | Upload the final invoice and its reference | Reminder if no invoice after [x] days [confirm] | 100% |

Rule: until step 5 is done, the financial process for the mission cannot continue.

## 5. Onboarding the contractor (the rollout itself)

| Step | Owner | Notes |
|---|---|---|
| Agree roles and visibility (sections 3.1, 3.2) | Product owner | Sign off before build |
| Create accounts, licences and permissions | Power Platform owner | Test with one contractor account first |
| Build the contractor screens and flows | Analyst / developer | Contractor home: "My missions" with completion % and what to do next |
| Test with the contractor (pilot on a few missions) | Production Office + contractor | Check they see only their missions and no financial data |
| Short guide and training session for the contractor | Analyst | One page: how to quote, enter cost, upload invoice |
| Go live for the new contract (1 March 2027?) | Product owner | Align with the MR-00000 numbering reset [confirm, H12] |
| Support channel | Production Office | Who the contractor contacts when stuck |

## 6. Risks specific to onboarding

| Risk | Impact | Mitigation |
|---|---|---|
| Contractor sees restricted financial data | High | Permissions at data level; test with a real contractor account before go-live |
| Licences or guest access not ready in time | High | Start the access request early; it is outside the app team's control |
| Contractor does not adopt the app and keeps sending e-mails | Medium | Make Mermaid the only accepted channel in the contract [confirm]; short training |
| Contractor staff turnover leaves active accounts | Medium | Offboarding step and periodic access review |
