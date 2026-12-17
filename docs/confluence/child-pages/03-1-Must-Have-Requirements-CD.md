# Must Have Requirements - CD

> The requirements grouped by type, each with its acceptance criteria and its status in the app (version FINAL240, December 2026).
> The open questions that used to sit inside this table have moved to Open questions and decisions log.

## 1.1. Business requirements

| ID | Category | Requirement | Acceptance criteria | Status | How it is met |
|---|---|---|---|---|---|
| BR-1 | Compliance | Track all submissions so none are lost in email | 100% of submissions logged in the system | Met | Every request gets a number (`YY-NNNN`) and a status; every archive a number (`<request>-NN`) |
| BR-2 | Efficiency | Reduce email back and forth | No more than 2 clarification emails per submission | Met in the app; to measure | Questions and answers in the Message Center; the Validations tab catches missing data before submit. Baseline and measurement: [to set up] |

## 1.2. Functional requirements

| ID | Category | Requirement | Acceptance criteria | Status | How it is met |
|---|---|---|---|---|---|
| FR-1 | Form | Dynamic form for video, photo and podcast, with different fields per type | Form validates mandatory fields before submit | Met | Four-tab wizard; fields per media type; *Save Media* and Submit blocked until the Validations checklist passes |
| FR-2 | Tickets | Auto create a ticket per submission with a unique ID | Ticket ID sent to the submitter within a minute | Met | Number shown on submit; confirmation e-mail to the requester (flow 1). Delivery time: [to measure] |
| FR-4 | Rights | Form includes rights metadata and a checklist for legal documents | 95% of submissions include rights holder and licence type | Met in the app; to measure | Contract case mandatory; documents asked per case (Case 1; Cases 2-5 when ticked; Case 6 declaration); rights declarations; FTP option |
| FR-5 | Reporting | Dashboard showing number of submissions, status and turnaround time | Reports filterable by DG, format and date | Partly met | Dashboards with counts by status and average time to publication; Request Management filters by status, type, dates, DG; PDF report per request. Per-DG statistics: Phase 3 |

### Requirements added during the build and the tests

| ID | Category | Requirement | Acceptance criteria | Status |
|---|---|---|---|---|
| FR-6 | Review | Approval on demand inside the request details | Approved / Pending / Rejected without leaving the request; message required for Pending / Rejected | Met |
| FR-7 | Communication | Message Center per request with read receipts and new-message flags | A new message from the other side shows a red icon until it is read | Met |
| FR-8 | Notifications | E-mail at each step and reminders | Submitted, decision, resubmitted, assignment, new message, unread 24 h, waiting 7 days | Met |
| FR-9 | Reporting | PDF report per request saved in SharePoint | Preview, print, file saved in `AV-CD-Exports`, download link | Met |
| FR-10 | Usability | Pre-filled DG and contact; text limits shown; dates with month names | As per test plan cases | Met |

## 1.3. Technical requirements

| ID | Category | Requirement | Acceptance criteria | Status | How it is met |
|---|---|---|---|---|---|
| TR-1 | Tech stack | Built on Power Apps for the form, Power Automate for the workflow, SharePoint for the data | System passes IT security review | Built; review [date / result] | Canvas app, 8 notification flows + PDF flow, 4 SharePoint lists + 1 library |
| TR-2 | Authentication | EU Login for all users, including external users where access is shared | 100% of users authenticate through the 365 Power Platform authentication system | Met | Microsoft 365 sign-in; roles from `AV-CD-RolesPermissionsList`; external accounts recognised by `ext.ec.europa.eu` |
