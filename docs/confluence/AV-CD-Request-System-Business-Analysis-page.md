# AV Central Deposit Request System - Business Analysis

> The AV Central Deposit Request System is the single intake point for audiovisual productions sent to the Central Deposit team. It replaces the old split process, where the request came by email, the files by FTP and the metadata in a separate sheet, with one ticketed form. Every submission is tracked from the moment it arrives to the moment it is published or archived.
>
> This space holds the business analysis for the system: the workflow, the form and field specifications, the data model, the wireframes and the development plan.

**Status (2 December 2026):** live in production and being tested by the DGs. The Central Deposit team tested it in November (54 test cases); all their suggestions (15 improvements) are delivered.

**PRODUCTION APP:** [Central_Deposit_APPFINAL - Power Apps link] · current version FINAL240

Each item below is a child page of this one.

- **01 Overview and Scope:** current state, future state and the three pain points the system solves.
- **02 Process and Workflow:** the request lifecycle and how a request moves through the system.
- **03 Requirements:** the must have requirements and the open questions and decisions log.
  - Must have requirements
  - Open questions and decisions log
- **04 Form and Field Specifications:** the shared request header and the field lists for video, photo and podcast.
- **05 Data Model:** the SharePoint lists and library.
- **06 UX and Wireframes:** the screens and the UX findings.
- **07 Reference Documents:** the source files and links.
- **08 Development Plan:** 3 phases, 3 deadlines, one clear timeline.

---

## 1. Overview and Scope

### 1.1. Current state (before the system)

Today a request arrives split across three separate places:

- The request itself comes by email.
- The files (videos, subtitles and so on) come by FTP.
- The metadata comes in a separate sheet and information seems dispersed.

### 1.2. Future state (delivered)

- **One form, one ticket per request.** Every submission is logged, gets a unique number (`YY-NNNN`, e.g. 26-0006) and carries a clear status the requester can see: Draft, Processing, Pending (need info), Approved, Partially approved, Rejected, Published.
- **Metadata captured in the form**, per media type (video, photo, podcast), and downloadable as a branded **PDF report** saved automatically in SharePoint (`AV-CD-Exports`), with a download link.
- **Legal documents attached in the same place**, with automatic validations per contract case: Case 1 always needs its documents; Cases 2 to 5 when their signed document is ticked; Case 6 is a declaration; documents can also travel by FTP (the checklist reminds what to include).
- **One conversation per request** in the Message Center, with read receipts and new messages flagged.

**In scope:** requests and media files from Draft to Published or Archive only; review and decision by the Central Deposit team; Message Center; e-mail notifications and reminders; dashboards; PDF reports; two roles (ADMINISTRATOR, REQUESTOR).
**Out of scope:** publication on the web portal and registration in Beluga (the app records the Beluga reference only); the FTP transfer itself (the app records the path); migration of historical deposits [confirm].

### 1.3. The three pain points

The **Power Apps form** exists to solve the three main problems.

| Pain point | What it meant | How the system solves it today | Status |
|---|---|---|---|
| **Hard to track** | The requester cannot see where their media is, and the team loses sight of its own queue. | Unique number and visible status per request; Request Management list with filters; operational dashboards; time in the current status on every request (amber after 7 days waiting). See 02 Process and Workflow. | Delivered |
| **Missing progress information** | Quality control status is invisible to anyone outside the team. | Validations checklist per media file; decisions with a message (Pending / Rejected) in the Message Center; new messages flagged in red; e-mails at each step. See 06 UX and Wireframes. | Delivered |
| **Missing reports and statistics** | There is no view of volume, status or bottleneck reasons. | KPI dashboard (requests by status, average processing time for administrators); PDF report per request. Pending-rate and archive KPIs still to add. See 06 UX and Wireframes and 03.1 Must have requirements. | Partly delivered (Phase 3) |

## 2. Process and Workflow

The request lifecycle and how a request moves through the system.

| # | Who | Step | What the system does |
|---|---|---|---|
| 1 | Requester | Creates the request: title, description (max 500 characters), DG / Agency, contacts | Number assigned; DG pre-filled from the Microsoft 365 department; the user is pre-selected as Official contact (EC staff) or Contractor (external) |
| 2 | Requester | Adds media files and fills Info, Metadata, Legal & Docs | Fields depend on the media type; "Copy from previous media item" pre-fills a file of the same type |
| 3 | Requester | Fixes what the Validations tab shows, saves the media file | *Save Media* blocked until the checklist passes |
| 4 | Requester | Submits | Status **Processing**; e-mails to the Central Deposit team and confirmation to the requester |
| 5 | Administrator | Reviews, writes in the Message Center | The other side sees the new message flagged; reminders after 7 days |
| 6 | Administrator | Ticks the ready media files and decides inside the request: **Approved**, **Pending** or **Rejected** (message required for Pending / Rejected) | Partially approved when only some files are ticked; e-mail to the requester |
| 7 | Requester | If Pending: edits and resubmits | Back to Processing |
| 8 | Administrator | Adds the Beluga reference; the material is published on the AV Portal, or kept as Archive only | The in-app Publish button is hidden today: how **Published** is recorded is an open question |
| 9 | Requester or administrator | Exports the request | PDF saved in SharePoint, named `<request date yyyymmdd>-<number>_<Type>.pdf` |

**Notifications (Power Automate):** submitted, status changed, resubmitted, assignment, new message, unread messages (daily), overdue reminders (Processing or Pending for 7+ days). During the DG test phase, e-mails go only to the requester and the Central Deposit team; the Official and Contractor contacts are not notified yet.

Diagrams: attach `01-end-to-end-process.png` and `02-request-status-model.png`.

For more details.

## 3. Requirements

This section holds what the business asked for and what is still open.

- **Must have requirements.** The business, functional and technical requirements with their acceptance criteria. Each one links forward to the field spec and the screen that satisfies it. Summary today:

| Area | Must have | Status |
|---|---|---|
| Requests | One form, unique number, draft, submit with checks, resubmit after Pending, deep link | Delivered |
| Media files | Fields per type, validations gate *Save Media*, text limits (500 / 255) shown, modern date pickers with month names | Delivered |
| Legal and rights | Contract case mandatory, documents per case, rights declarations, no AI voice-over, FTP option | Delivered (file-name validation of attachments in backlog) |
| Review and decision | Approve / Pending / Reject inside the request, per-media approval, assignment, publish, Beluga reference | Delivered |
| Communication | Message Center, read receipts, new-message flags, e-mails and reminders | Delivered |
| Reporting | PDF report per request saved in SharePoint; dashboards | Delivered; extra KPIs in Phase 3 |
| Security | Two roles from the roles list, edit locks per status | Delivered |

- **Open questions and decisions log.** A single place for every question still open and every decision already taken, including Bernardo's answers and the points still to settle with Nastassja.

| Type | Item | Status |
|---|---|---|
| Decision | Publication end date optional for video, photo and podcast | Taken (Bernardo) |
| Decision | Producer (DG/Agency) as free text for video and podcast | Taken (Bernardo) |
| Decision | Optional Thumbnail (00:00:00) field for video | Taken (Bernardo) |
| Decision | Contact pre-selected by account type (external staff as Contractor) | Taken (Bernardo) |
| Decision | Documents needed: Case 1; Cases 2-5 when the signed document is ticked; none for Case 6 | Taken (Bernardo) |
| Open | Which e-mails should the Official and Contractor contacts receive after the DG phase? | [Nastassja] |
| Open | Can a rejected request be resubmitted? | [ ] |
| Open | Role of a user who is not in the roles list | [ ] |
| Open | Keep the request number `YY-NNNN`, or add the date? | [ ] |
| Open | Retention of personal data and PDF reports | [ ] |
| Open | Priority of the form upload (Word form to Draft) and of the attachment validation by file name | [ ] |

## 4. Form/Field Specifications

The full field lists for the form.

The structure follows a simple rule: anything shared across media types is written once and linked, anything specific to a media type lives on its own page.

- **4.1 Request header.** The fields common to every request, no matter the media type: request title, request description (max 500), DG / Agency (pre-filled), Contact (Official DG/Agency, mandatory), Contact (Contractor, optional), Archive only.
- **4.2 Video archive fields.** Title, description (max 500), filming date, production end date, publication start date, publication end date (optional), place, language version(s), type of product, Producer (DG/Agency, free text), executive producer, script / shotlist (max 255), credits (max 255), Thumbnail (00:00:00) (optional, hh:mm:ss), VTT subtitles (SRT refused).
- **4.3 Photo archive fields.** Title, description (max 500), capture date, publication dates (optional), place, photo caption / short description (max 500), photographer, contracting authority / producer, contractor / agency, FTP delivery path.
- **4.4 Podcast archive fields.** Podcast title, description of the podcast (max 500), recording date, production end date, publication start date, publication end date (optional), place, language version(s), Producer (DG/Agency, free text), season and episode number, title and summary of the episode (max 255), credits (max 255), podcast visual (required for Season 1, Episode 1), episode visual, audio files.
- **4.5 Contract cases and rights matrix.** The six contract cases and the rights declarations are identical across video, photo and podcast, so they are described once here. The three media pages point to this page instead of repeating it.

| Case | Meaning | Box to tick | Documents required |
|---|---|---|---|
| 1 | Media produced via a direct or framework service contract | Signed framework contract * | Yes, unless sent by FTP |
| 2 | Media produced via a direct service contract | Signed direct contract | If ticked, unless sent by FTP |
| 3 | Media produced within a low value contract | Signed low value contract | If ticked, unless sent by FTP |
| 4 | Media from a third party with exclusive rights | Signed assignment of rights | If ticked, unless sent by FTP |
| 5 | Media from a third party with non-exclusive rights | Signed licence agreement | If ticked, unless sent by FTP |
| 6 | Produced in-house by an official or contractual agent | Declaration that the media has been produced in execution of his/her duties | No (the tick is the declaration) |

Rights declarations for every case: third-party rights, recognisable persons (model release), music (licence), pre-existing rights (annex), subtitles; AI-generated voice-over is not accepted.

For more details.

## 5. Data Model

> SharePoint lists provide the DB structure.

The data sits in two linked SharePoint lists: one for the request, one for the archives (media files) inside it. One request has many archives, linked by the request number. Two more lists and one library support them.

| List / library | Holds | Key columns |
|---|---|---|
| `AV-CD-Requests` | One row per request | RequestNumber, RequestTitle, Description, Status, DG, DG_Agency_Contact, Contractor_Contact, Assignee, CoAssignee, SubmittedOn, ReviewedDate, ArchivedOnly |
| `AV-CD-Mediafiles` | One row per archive (media file) | ParentRequest, CD_MediaNumber, ProductionTitle, MediaType, ContractCase, rights ticks, MediaApproved, BelugaReference, ContractingAuthority (producer text), FTPPath, ThumbnailTimecode, attachments |
| `AV-CD-Notes` | Message Center | ParentRequest, NoteText, AuthorRole, AuthorEmail, ReadBy, ReadOn |
| `AV-CD-RolesPermissionsList` | Roles | User, Role (ADMINISTRATOR / REQUESTOR) |
| `AV-CD-Exports` (library) | PDF reports | One file per request, with version history |

Diagram: attach `06-data-model.png`.

For more details.

## 6. UX and Wireframes

> Clarifying why each wireframe was chosen, balancing minimal clicks with gathering the information we need.

| Screen | Purpose |
|---|---|
| Request Management | All requests with filters (status, type, dates, Beluga, DG); time in status and new-message icons |
| Request details | Request header, media list with APPROVED ticks, Message Center, decision bar (administrators), Submit / Resubmit, Publish |
| Media file: Info, Metadata, Legal & Docs, Validations | One tab per step; Validations lists what is missing, with a Fix button that opens the right tab |
| Review | Administrator review queue |
| Dashboards (requester, administrator, KPI) | Workload, status counts, new messages |
| Export and print sheets | PDF preview, two layouts (2 media per page, or 1 per page with full texts), print and save |
| Help | Process and rules |

**UX findings from the Central Deposit tests (November 2026), all addressed:** character limits shown before they are reached; dates shown with the month name (no day/month confusion); new messages flagged on the dashboards and in the list; time in status instead of the shooting date; correct texts for the contract cases; the right contact pre-selected for external staff; Beluga reference and thumbnail time printed in the PDF.

For more details.

## 7. Reference Documents

### 7.1. Source field definitions

| Document | What it covers |
|---|---|
| Central deposit metadata form, photo | The original photo field definitions from Bernardo |
| Central deposit metadata form, video | The original video field definitions |
| Central deposit metadata form, podcast | The original podcast field definitions |
| Bernardo Bortolotti, Central Deposit Form | The combined request form notes |
| Unhappy Path Central Deposit BA doc | Unhappy Path exploration document |

### 7.2. Delivery and test documents

| Document | What it covers |
|---|---|
| Test plan FINAL237 (54 cases) | Central Deposit test round, November 2026, with Bernardo's results |
| Retest plan FINAL240 (35 cases) | Retest of every improvement delivered after the test round |
| Flow specifications | The e-mail flows, triggers and recipients |
| Testing Feedback Improvements (presentation) | Stakeholder summary of the value-added features |
| Business analysis, as built (FINAL240) | Full analysis: requirements, rules, data, risks, traceability |

## 8. Development Plan

A three phase delivery. The phases line up with the three pain points identified.

Check on detail.

| Phase | Target | Theme | Pain point it closes | Status |
|---|---|---|---|---|
| 1 | 31 July 2026 | Basic functional intake and ticketing | Hard to track (intake) | Done |
| 2 | 31 October 2026 | Review, rights, notifications, tracking | Missing progress information | Done; tested by the Central Deposit team in November; live in production, DG testing since [date] |
| 3 | January 2027 | Reporting and statistics | Missing reports and statistics | In progress: PDF reports, KPI dashboard and time in status delivered early; pending-rate and archive KPIs to come |

**Next steps:** collect the DGs' feedback and fine-tune; decide the contacts' notifications; agree the wider rollout [date]; prioritise the form upload and the attachment validation by file name.
