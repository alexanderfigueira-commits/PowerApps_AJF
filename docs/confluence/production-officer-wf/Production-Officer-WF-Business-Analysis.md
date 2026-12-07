# Production Officer WF – Business Analysis

| Page property | Value |
|---|---|
| Document type | Business analysis (new application, discovery phase) |
| Status | Discovery: first draft, waiting for client answers |
| Version | 0.1 |
| Last updated | 2026-12-07 |
| Page owner | [name] |
| Product owner | [name, service, DG] |
| Approvers | [Product owner] · [Production Officer team lead] · [Power Platform / SharePoint owner] |
| Related pages | Client question list (00) · Process and Workflow (02) · Must Have Requirements (03) · Form Field Specifications (04) · Data Model SharePoint (05) · UX and Wireframes (06) · Technical Analysis Decisions (09) |

> **How to read this page.** It follows the same structure as the AV Central Deposit analysis. Items in **[square brackets]** are facts we do not have yet. Most of them map to a question in the client question list (00). Nothing in brackets is an estimate.

---

## 1. Executive summary

[Two or three sentences: who asks for what, who handles it, and what the application changes. Fill after the kick-off meeting.]

Working assumption, to be confirmed: **Production Officer WF** is a workflow application where a **requester** asks for an audiovisual production, a **Production Officer** assesses, plans and follows it up, and an **approver** [confirm] validates it before it moves on.

## 2. Business context and problem statement

| Today | Consequence |
|---|---|
| [How requests arrive today: e-mail, Word form, phone, Teams] | [ ] |
| [Where the status is tracked today: Excel, mailbox, nowhere] | [ ] |
| [How approvals happen today] | [ ] |
| [How workload and deadlines are seen today] | [ ] |

**Problem statement.** [One sentence, agreed with the product owner.]

## 3. Objectives and success measures

| # | Objective | Measure | Baseline | Target |
|---|---|---|---|---|
| O1 | One channel for every request, with a unique number | % of requests received through the app | [ ] | [ ] |
| O2 | Complete information at the first submission | % of requests handled without a back and forth | [ ] | [ ] |
| O3 | Faster handling | Days from submission to decision / delivery | [ ] | [ ] |
| O4 | Clear ownership | % of requests with an assigned Production Officer within [x] days | [ ] | [ ] |
| O5 | [ ] | [ ] | [ ] | [ ] |

## 4. Scope

### 4.1 In scope

- [ ]

### 4.2 Out of scope

- [ ]

### 4.3 Later phases

- [ ]

## 5. Stakeholders

### 5.1 Stakeholder analysis

| Stakeholder | Role in the process | Interest / need | Influence | Name(s) |
|---|---|---|---|---|
| Requester (DG / unit) | Asks for a production | [ ] | [ ] | [ ] |
| Production Officer | Assesses, plans, follows up | [ ] | High | [ ] |
| Approver / head of unit | Validates [budget / priority / content] | [ ] | High | [ ] |
| Contractor / production company | Delivers the production [confirm] | [ ] | [ ] | [ ] |
| Product owner | Owns the rules and priorities | [ ] | High | [ ] |
| Power Platform / SharePoint owner | Lists, roles, flows | [ ] | Medium | [ ] |

### 5.2 RACI

| Activity | Product owner | Production Officer | Analyst / developer | Power Platform owner | Requesters |
|---|---|---|---|---|---|
| Business rules and priorities | A | C | R | I | C |
| Build and configuration | A | C | R | C | I |
| Testing | A | R | C | I | C |
| Go-live and communication | A | C | C | C | I |

## 6. Users, roles and permissions

| Role | What they can do | Source of the role |
|---|---|---|
| REQUESTER | [ ] | [ ] |
| PRODUCTION OFFICER | [ ] | [ ] |
| APPROVER [confirm] | [ ] | [ ] |
| ADMINISTRATOR [confirm] | [ ] | [ ] |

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
| [ ] | [ ] | [ ] | To define |

## 12. Reporting and KPIs

[Which dashboards, for whom, which numbers.]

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
| Scope is not clear before the build starts | Medium | High | Answer the client question list and sign off sections 1 to 6 first |

## 16. Open questions and decisions

Tracked in child page 00 (client question list). Decisions are copied here once taken.

| # | Date | Decision | Taken by |
|---|---|---|---|
| | | | |

## 17. Glossary

| Term | Meaning |
|---|---|
| Production Officer | [Definition agreed with the client] |
| WF | Workflow |
