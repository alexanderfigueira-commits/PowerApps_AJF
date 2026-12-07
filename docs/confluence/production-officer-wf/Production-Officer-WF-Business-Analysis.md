# Production Officer WF (Mermaid) – Business Analysis

| Page property | Value |
|---|---|
| Document type | Business analysis: onboarding the contractor into Mermaid |
| Focus | **Contractor onboarding** (PM direction, 2026-12-07). Numbering, financial Insights and resource weighting are context. |
| Status | Draft: first input received (note "Mermaid Statistics & Financial Information requirements"), waiting for client answers |
| Version | 0.2 |
| Last updated | 2026-12-07 |
| Page owner | [name] |
| Product owner | [name, Production Office] |
| Requested by | Alain [surname, role] (financial monitoring and forecasting) |
| Approvers | [Product owner] · [Production Office team lead] · [Power Platform / SharePoint owner] |
| Related pages | Client question list (00) · **Contractor Onboarding (01)** · Process and Workflow (02) · Must Have Requirements (03) · Form Field Specifications (04) · Data Model SharePoint (05) · UX and Wireframes (06) · Technical Analysis Decisions (09) |

> **How to read this page.** Same structure as the AV Central Deposit analysis. Items in **[square brackets]** are facts we do not have yet; most map to a question in the client question list (00). Nothing in brackets is an estimate.
>
> **Source.** Sections 1 to 4 and the requirements come from the note "Mermaid Statistics & Financial Information requirements". Where the note says "to be assessed", the requirement is marked as such.

---

## 1. Executive summary

**Mermaid** is the application the **Production Office** uses to manage **Mission Requests (MR)**: a mission is booked, a **contractor** sends an offer, the Production Office accepts it and commits the amount against a **basket order** (a budget allocated to the contract).

Today the committed amount is the offer, but the final invoice is often quite different, up or down. Management cannot see the real consumption of the basket order or forecast it.

**The focus of this analysis is onboarding the contractor into Mermaid.** Today the contractor works outside the app and the Production Office re-types and chases their information. Once onboarded, the contractor will see their own missions, submit offers, enter the estimated mission cost within 2 days of completion (with an automatic reminder), upload the final invoice and see what is still missing through a completion percentage. They must never see the restricted financial information (basket order, budget, Insights).

Details: child page **01 Contractor Onboarding**.

Related changes, kept as context because they shape what the contractor does or must not see:
1. **New MR numbering** from MR-00000 with the new contract on 1 March 2027.
2. **Financial information** per mission and an **Insights** section, visible only to a restricted group.
3. **Mission progress status**: completion % and alerts, described in the note as essential once the contractor is integrated.
4. **Later**: resource allocation based on mission difficulty.

## 2. Business context and problem statement

| Today | Consequence |
|---|---|
| The amount committed on the basket order is the contractor's initial offer | The committed amount does not reflect what is really spent |
| The final invoice often differs a lot from the offer (up or down) | No reliable view of how much of the basket order is left |
| Estimated and actual costs are not recorded per mission in Mermaid [confirm where they live today] | Consumption cannot be monitored or forecast |
| Nothing tells the contractor or the Production Office that a mission still misses mandatory steps | The financial process gets stuck; follow up is manual |
| Workload is counted by number of missions, not by difficulty | Resource allocation is not balanced |

**Problem statement.** The Production Office needs to see, per mission and per basket order, what was estimated, what was really invoiced and how much budget is left, so it can monitor consumption and forecast the rest of the contract. [Confirm wording with the product owner.]

## 3. Objectives and success measures

| # | Objective | Measure | Baseline | Target |
|---|---|---|---|---|
| O1 | Clean numbering per contract | All MRs under the new contract numbered from MR-00000 | n/a | 100% from 1 March 2027 |
| O2 | Know the real cost of each mission | % of completed missions with estimated and actual amount filled | [ ] | [ ] |
| O3 | Monitor and forecast basket order consumption | Insights shows committed, invoiced and remaining amount per basket order | n/a | Available to the restricted group |
| O4 | Missions are closed on time | % of contractors entering the cost within 2 days after the completion date | [ ] | [ ] |
| O5 | Fewer missions stuck before invoicing | Missions below 100% completion [x] days after the completion date | [ ] | [ ] |

## 4. Scope

### 4.1 In scope: contractor onboarding

- Contractor access to Mermaid: accounts, licences, roles, permissions, offboarding.
- Contractor view: "My missions", limited to missions assigned to their company.
- Contractor actions: submit offer, enter estimated mission cost (within 2 days of completion), upload final invoice and reference.
- Completion % and missing step flags, shown to the contractor and in the Production Office default list view.
- Notifications to the contractor (new mission, offer accepted or returned, cost due, invoice due).
- Data level protection so the contractor never sees restricted financial information (BR-3).
- Pilot, guide and training for the contractor.

### 4.2 Context (related changes, analysed only where they touch onboarding)

- MR-00000 numbering from 1 March 2027 (contractor sees the MR number).
- Cost, Ares reference, invoice reference, estimated vs actual amount, difference %, Insights financial section (restricted group).
- Financial information visible **only** to the Production Office team, Spyridon VALSAMIS, Alain and Laura.

### 4.3 Already done
- "All commissioners" option in reporting, delivered as **"College"**.

### 4.4 Later phases ("Final Phase")
- Resource allocation based on mission difficulty: a weight (1 to 5) per mission and work type, combined with the number of missions a resource completes in a period (e.g. one month), gives a ranking for allocation.

### 4.5 Out of scope
- [Integration with the finance system or the basket order system itself, confirm]
- [Payment of invoices, confirm]

## 5. Stakeholders

### 5.1 Stakeholder analysis

| Stakeholder | Role in the process | Interest / need | Influence | Name(s) |
|---|---|---|---|---|
| Production Office team | Books missions, accepts offers, commits amounts, follows up | Real cost per mission, budget left, missions with missing steps | High | [ ] |
| Management (requester of the financial monitoring) | Monitors consumption and forecasts | Accurate consumption and forecast | High | Alain [surname, role] |
| Financial information viewers | See the financial section | Restricted access | High | Spyridon VALSAMIS, Laura [surname, role] |
| **Contractor (key user of this phase)** | Sends offers, carries out missions, enters estimated cost, sends invoice, all inside Mermaid | Simple access, sees only their missions, clear reminders of what is missing | High for adoption | [company, contact] |
| Mission requesters (Commissioners / cabinets?) [confirm] | Ask for missions | [ ] | [ ] | [ ] |
| Power Platform / SharePoint owner | Lists, roles, flows | Maintainable solution | Medium | [ ] |

### 5.2 RACI

| Activity | Product owner | Production Officer | Analyst / developer | Power Platform owner | Requesters |
|---|---|---|---|---|---|
| Business rules and priorities | A | C | R | I | C |
| Build and configuration | A | C | R | C | I |
| Testing | A | R | C | I | C |
| Go-live and communication | A | C | C | C | I |

## 6. Users, roles and permissions

| Role | What they can do | Sees financial information |
|---|---|---|
| PRODUCTION OFFICE | Books and manages missions, accepts offers, records costs and invoices | Yes |
| FINANCE VIEWER (Spyridon VALSAMIS, Alain, Laura) | Sees Insights and the financial fields [can they edit? confirm] | Yes |
| CONTRACTOR | Enters the estimated mission cost after completion, sends the final invoice [once integrated in Mermaid] | [Own missions only? confirm] |
| REQUESTER [confirm the role exists in Mermaid] | [ ] | No |

## 7. As-is process

See child page 02, section 1.

## 8. To-be process

See child page 02, section 2.

## 9. Requirements

See child page 03.

## 10. Data model

See child page 05.

## 11. Integrations and automation

| Flow | Trigger | Who receives what | Status |
|---|---|---|---|
| Contractor cost reminder | Mission completion date reached and estimated cost empty | Contractor: enter the estimated mission cost within 2 days | Phase 2b, to assess |
| Overdue cost alert [proposed] | 2 days after completion date, cost still empty | Production Office (and contractor again?) [confirm] | Proposed |

## 12. Reporting and KPIs

Existing reporting: "College" option (all Commissioners) delivered.

New **Insights > Financial** section (restricted group only):
- per basket order: allocated amount, committed (sum of accepted offers), invoiced (sum of actual amounts), remaining, forecast [method to agree];
- per mission: estimated, actual, difference %, invoice reference, Ares reference;
- filters: period, contractor, mission type, Commissioner / College [confirm].

## 13. Non-functional requirements

Accessibility, data protection (personal data in requests?), retention, languages, external users. [ ]

## 14. Assumptions, constraints, dependencies

| Type | Item |
|---|---|
| Assumption | Same stack as AV Central Deposit: Power Apps canvas, SharePoint lists, Power Automate [confirm] |
| Constraint | [ ] |
| Dependency | [ ] |

## 15. Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Guest access and licences for the contractor not ready in time | Medium | High | Start the access request early (see 01, section 3.3) |
| Contractor does not adopt Mermaid | Medium | High | Pilot, one page guide, Mermaid as the only channel |
| Financial data seen by people outside the restricted group | Medium | High | Separate list or columns with their own permissions, not only hidden in the app (see TD) |
| Numbering reset clashes with existing MR numbers | Medium | Medium | Keep the contract in the record and decide the format before 1 March 2027 |
| Contractor is not in Mermaid yet, so the 2 day cost rule cannot be enforced | High | Medium | Phase 2b depends on contractor integration; manual entry by the Production Office until then |
| Scope is not clear before the build starts | Medium | High | Answer the client question list and sign off sections 1 to 6 first |

## 16. Open questions and decisions

Tracked in child page 00 (client question list). Decisions are copied here once taken.

| # | Date | Decision | Taken by |
|---|---|---|---|
| | | | |

## 17. Glossary

| Term | Meaning |
|---|---|
| Mermaid | The Production Office application for mission requests |
| MR | Mission Request, numbered MR-00000 |
| Basket order | Budget allocated to a contract, against which mission amounts are committed |
| Offer | The contractor's quote for a mission; today the committed amount |
| Ares | The Commission document registry; Ares reference of the mission file |
| College | Reporting option grouping all Commissioners |
| Production Officer | [Definition agreed with the client] |
| WF | Workflow |
