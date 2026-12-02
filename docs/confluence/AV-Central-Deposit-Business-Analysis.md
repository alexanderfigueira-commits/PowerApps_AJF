# AV Central Deposit – Business Analysis (as built)

| Page property | Value |
|---|---|
| Document type | Business analysis (retroactive: documents the application as it runs in production) |
| Status | Draft for review |
| Version | 1.0 |
| Last updated | 2026-12-02 |
| Application version | FINAL240 (Power Apps canvas app) |
| Page owner | [name] |
| Product owner | [name, Audiovisual Service, DG COMM] |
| Approvers | [Product owner] · [AV Library / Central Deposit team lead] · [Power Platform / SharePoint owner] |
| Related pages | Stakeholder presentation "Testing Feedback Improvements" · Test plan FINAL237 · Retest plan FINAL240 · Flow specifications |

> **How to read this page.** It describes what the application does today (FINAL240, live in production and in testing with the DGs), why, and under which rules. Items in **[square brackets]** are facts the author does not have yet: fill them in or answer them in section 25. Nothing in brackets is an estimate.
>
> **Diagrams.** Attach the PNG files from the repository folder `docs/ba-diagrams/`: `01-end-to-end-process`, `02-request-status-model`, `03-submission-sequence`, `04-message-center`, `06-data-model`. Diagrams `05`, `07` and `08` also show the form upload and attachment-validation proposals (NR-A, NR-B), which are **not built** (section 17).

---

## 1. Executive summary

The Audiovisual Service receives audiovisual material (photo and reportage, video, podcast) produced for the Commission. Before the material is archived or published, the Central Deposit team (AV Library) checks its metadata, its contract situation and its legal documents.

**AV Central Deposit** is the single channel for this check:

- a **requester** describes the production and its media files, declares the rights and attaches or announces the legal documents;
- a Central Deposit **administrator** reviews the request, asks for information, approves (for publication or archive only) or rejects it, and records the Beluga reference;
- both sides talk in a **Message Center** attached to the request; e-mails and dashboards keep everyone informed; every request can be exported as a branded **PDF report** saved in SharePoint.

**Status (2026-12-02):** live in production and being tested by the DGs. The Central Deposit team ran 54 test cases (46 passed in the first round); their suggestions became 15 improvements, all delivered in FINAL238 to FINAL240.

## 2. Business context and problem statement

| Before the application | Consequence |
|---|---|
| Metadata arrived as Word forms by e-mail and was re-typed | Errors, delays, duplicated work |
| No single reference across e-mails | Hard to follow a request |
| Legal documents arrived in different formats, names and channels | No quick way to see whether a file was complete |
| Questions and answers lived in personal mailboxes | No shared history, no evidence that a message was read |
| No workload view | Late reviews were noticed late |
| No standard report of a request | Printing screen by screen; no archived record |

**Problem statement.** The Audiovisual Service needs one controlled, traceable channel to receive, check, decide on and archive audiovisual deposits, with complete metadata and legal evidence at the first submission.

## 3. Objectives and success measures

No target figure is assumed: baselines and targets are to be agreed with the product owner.

| # | Objective | Measure | Baseline | Target |
|---|---|---|---|---|
| O1 | One channel for every deposit, with a unique number | % of deposits received through the app | [ ] | [ ] |
| O2 | Complete metadata and documents at the first submission | % of requests decided without a Pending round | [ ] | [ ] |
| O3 | Faster review | Days from submission to decision (`ReviewedDate` − `SubmittedOn`) | [ ] | [ ] |
| O4 | Legal evidence kept with the media | % of approved media files with the required documents attached or announced via FTP | [ ] | [ ] |
| O5 | Traceable communication | % of decisions with a message; messages unread after 24 h | [ ] | [ ] |
| O6 | An archived record per request | % of decided requests with a PDF in the export library | [ ] | [ ] |

## 4. Scope

### 4.1 In scope (built)

- Requests and their media files (Photo / Reportage, Video, Podcast), from Draft to Published or Archive only.
- Metadata per production type, contract cases 1 to 6, rights and declarations, legal annexes or FTP delivery.
- Review and decision by administrators: on the Review screen or **inside the request details** (approval on demand); assignment and co-assignment; Beluga reference.
- Message Center with read receipts, new-message flags and automatic refresh.
- E-mail notifications and reminders (Power Automate).
- Dashboards (requester, administrator, KPI) and the request list (Request Management).
- PDF reporting: preview, two layouts, saved in SharePoint with a download link.
- Two roles (ADMINISTRATOR, REQUESTOR) and the edit-lock rules.

### 4.2 Out of scope

- Publication on the web portal and registration in Beluga (the app records the Beluga reference; there is no integration).
- Transfer of the large media files (FTP; the app records the delivery path).
- Migration of historical deposits [confirm].

### 4.3 Analysed but not built (backlog, section 17)

- NR-A: upload of the filled production form to create a Draft request automatically.
- NR-B: validation of attachments by file name and by the ticked declarations.
- E-mail notifications to the Official DG/Agency and Contractor contacts.

## 5. Stakeholders

### 5.1 Stakeholder analysis

| Stakeholder | Role in the process | Interest / need | Influence | Name(s) |
|---|---|---|---|---|
| Requester, EC staff (DG / agency) | Creates and submits requests, answers questions | Guided form, clear messages, status visibility | Medium | [ ] |
| Requester, external contractor | Same, on behalf of a DG | Same; is pre-selected as Contractor contact | Low | [ ] |
| Central Deposit administrator (AV Library) | Reviews, decides, publishes, adds the Beluga reference | Complete files, one conversation per request, workload overview | High | [ ] |
| Assignee / co-assignee | The administrators in charge of one request | Only their requests' e-mails | High | [ ] |
| Product owner, Audiovisual Service management | Owns the rules and priorities | KPIs, compliance, adoption | High | [ ] |
| Power Platform / SharePoint owner | Lists, roles, flows, connections | Maintainable, documented solution | Medium | [ ] |
| Legal / contract officers (consulted) | Contract cases and required documents | Rules applied consistently | Medium | [ ] |
| DG test users | Test the app in production | Easy to use, fits their way of working | Medium | [ ] |
| Data protection and accessibility officers (consulted) | Review the non-functional requirements | Compliance | Medium | [ ] |

### 5.2 RACI

R = responsible, A = accountable, C = consulted, I = informed.

| Activity | Product owner | Central Deposit team | Developer / analyst | Power Platform owner | DG users |
|---|---|---|---|---|---|
| Business rules and priorities | A | C | R | I | C |
| Build and configuration of the app | A | C | R | C | I |
| SharePoint lists, permissions, flows | A | I | C | R | I |
| Testing (Central Deposit round) | A | R | C | I | I |
| Testing (DG round, in production) | A | C | C | I | R |
| Go-live decision and communication | A | C | C | C | I |
| Operations (support mailbox, decisions) | A | R | I | C | I |

## 6. Users, roles and permissions

### 6.1 Personas

| Persona | Typical task | What the app does for them |
|---|---|---|
| **EC requester** | Deposits a video produced by a contractor | DG / Agency pre-filled from their Microsoft 365 department; their name pre-selected as Official contact |
| **External requester** (e-mail with `ext.ec.europa.eu` or name ending "-EXT)") | Deposits on behalf of a DG | Their name pre-selected as Contractor contact; they pick the Official contact |
| **Administrator** | Reviews and decides | Decides inside the request details; sees new messages and waiting requests flagged; exports the PDF |

### 6.2 Roles

Roles come from the list `AV-CD-RolesPermissionsList`: `ADMINISTRATOR` and `REQUESTOR`. The role for a user who is not in the list is [to confirm, OQ-02].

### 6.3 Who can edit a request

| Viewer | Draft | Processing | Pending | Approved | Rejected | Published |
|---|---|---|---|---|---|---|
| Requester (creator) | edit | view | **edit** | view | view | view |
| Administrator who created the request | edit | edit | view | view (Beluga editable) | edit | view (Beluga editable) |
| Administrator who is not the creator | view | view | view | view | view | view |

Administrators decide through the decision bar (request details) or the Review screen; the table is about editing the request content. In reading mode, dates are shown as text ("24 Nov 2026").

## 7. As-is process (before the application)

1. The production team fills a Word metadata form and e-mails it with the documents.
2. The AV Library re-types the metadata, checks the documents and asks questions by e-mail.
3. The decision is communicated by e-mail; the material is archived or published; the Beluga reference is kept separately.

Pain points: see section 2.

## 8. To-be process (as built)

### 8.1 End-to-end flow

| # | Who | Step | System behaviour |
|---|---|---|---|
| 1 | Requester | Creates a request: title, description (max 500), DG / Agency, contacts | Number `YY-NNNN` assigned; DG and contact pre-filled |
| 2 | Requester | Saves the draft and adds media files | Media number `<request>-NN`; "Copy from previous media item" can pre-fill a file of the same type |
| 3 | Requester | Fills the tabs Info, Metadata, Legal & Docs | Fields depend on the production type (appendix A) |
| 4 | Requester | Opens Validations, fixes what fails (Fix opens the right tab), saves the media file | *Save Media* blocked until the checklist passes |
| 5 | Requester | Submits the request | Status Processing, `SubmittedOn` stamped; e-mails to administrators, support mailbox and requester |
| 6 | Administrator | Assigns, reviews, writes in the Message Center | New messages flagged to the other side; reminders after 7 days |
| 7 | Administrator | Ticks the ready media files and decides: Approved, Pending or Rejected (message required for Pending / Rejected) | Partially approved when only some files are ticked; e-mail to the requester |
| 8 | Requester | If Pending: edits and resubmits | Back to Processing; e-mails |
| 9 | Administrator | Records the Beluga reference; the material is published on the AV Portal, or kept as Archive only | The in-app Publish button is hidden in FINAL240; how Published is recorded is open (OQ-16) |
| 10 | Anyone with access | Exports the request as PDF | Saved in the `AV-CD-Exports` library, download link shown |

### 8.2 Request status model

| From | To | Who / trigger | E-mail (flow) |
|---|---|---|---|
| (new) | Draft | Requester saves | – |
| Draft | Processing | Requester submits | Flow 1 |
| Processing | Approved / Partially approved | Administrator decides | Flow 2 |
| Processing | Pending ("Need info") | Administrator asks for information | Flow 2 |
| Processing | Rejected | Administrator rejects | Flow 2 |
| Pending | Processing | Requester resubmits | Flow 3 |
| Rejected | Processing | [allowed? OQ-04] | – |
| Approved | Published | [open: the Publish button is hidden in FINAL240, OQ-16] | – |

Archive only is a flag on an approved request: kept, not published.

## 9. Functional requirements (as built)

Priority: M = must, S = should, C = could. Status: **Built**, **Partly** (gap stated), **Backlog** (analysed, not built).

### 9.1 Requests

| ID | Requirement | Pri | Status |
|---|---|---|---|
| REQ-01 | Create a request with title, description (max 500 characters, live counter), DG / Agency and the Official and Contractor contacts. | M | Built |
| REQ-02 | Unique request number `YY-NNNN`. | M | Built |
| REQ-03 | Save as Draft at any time; reopen later. | M | Built |
| REQ-04 | DG / Agency pre-filled from the user's Microsoft 365 department (the DG whose code starts the department, else its first 3 characters, else blank); can be changed. | S | Built |
| REQ-05 | Contact pre-selected by account type: EC staff as Official contact, external staff as Contractor. The Contractor contact is optional. | S | Built |
| REQ-06 | On Submit, every media file is checked, the status becomes Processing and the submission time is stored and read back. | M | Built |
| REQ-07 | Archive only can be requested; approved material is then kept, not published. | M | Built |
| REQ-08 | Requesters see their own requests; administrators see every request except other people's drafts. | M | Built |
| REQ-09 | A request opens from a link (`&RequestID=<ID>`) with the viewer's own permissions. | M | Built |
| REQ-10 | After Pending, the requester edits and resubmits. | M | Built |

### 9.2 Media files

| ID | Requirement | Pri | Status |
|---|---|---|---|
| MED-01 | Production types Photo / Reportage, Video, Podcast; fields per type (appendix A). | M | Built |
| MED-02 | Tabs Info, Metadata, Legal & Docs, Validations; *Save Media* blocked until validations pass; each failing row has a Fix button. | M | Built |
| MED-03 | Long texts: 500 characters (Description, Photo caption, Description of the podcast) or 255 (Summary of the episode, Script, Credits); the maximum is stated in the hint; a red line appears at the limit. | M | Built |
| MED-04 | Modern date pickers (one click) on all date fields; media file dates shown with the month name. | S | Built |
| MED-05 | Copy from a previous media file of the same type (attachments, Beluga reference and thumbnail are not copied). | S | Built |
| MED-06 | Producer (DG/Agency) as free text for Video and Podcast. | M | Built |
| MED-07 | Publication end date optional; when given, not earlier than the start date. | M | Built |
| MED-08 | Video: optional thumbnail time code `hh:mm:ss`, checked as typed, saved and printed. | C | Built |
| MED-09 | Podcast: season and episode; podcast visual required for Season 1, Episode 1 (hint and validation); VTT subtitles only (SRT refused). | M | Partly (file type checked; pixel sizes are guidance, OQ-11) |
| MED-10 | Beluga reference entered by administrators; read-only for requesters. | M | Built |

### 9.3 Legal and documents

| ID | Requirement | Pri | Status |
|---|---|---|---|
| LEG-01 | Contract case (1 to 6) mandatory for every media file. | M | Built |
| LEG-02 | Case 1: both mandatory contracts confirmed; documents required. | M | Built |
| LEG-03 | Cases 2 to 5: ticking the signed document of the case (direct contract, low value contract, assignment of rights, licence agreement) makes the documents required. Case 6: the tick is the declaration itself, no document. | M | Built |
| LEG-04 | Documents may travel with the media via FTP instead of being attached; Validations then shows a reminder row. | M | Built |
| LEG-05 | Rights and declarations (model release, music licence, pre-existing rights, subtitles); each "provided" follow-up appears when its declaration is ticked. | M | Built |
| LEG-06 | AI-generated voice-over not accepted (blocks the media file). | M | Built |
| LEG-07 | Attachments validated by file name against the declarations (NR-B). | M | Backlog |

### 9.4 Review and decision

| ID | Requirement | Pri | Status |
|---|---|---|---|
| REV-01 | Approval on demand: Approved, Pending, Rejected from the request details; a message is required for Pending and Rejected and is stored in the Message Center. | M | Built |
| REV-02 | APPROVED tick per media file, enabled only when the file is ready; Partially approved when only some files are ticked. | S | Built |
| REV-03 | Assignee and co-assignee per request. | M | Built |
| REV-04 | Publish an approved request; Archive only kept unpublished. | M | Partly (Archive only built; the Publish button is hidden, OQ-16) |
| REV-05 | Time in the current status shown per request in Request Management; amber after 7 days in Processing or Pending. | S | Built |

### 9.5 Message Center

| ID | Requirement | Pri | Status |
|---|---|---|---|
| MSG-01 | Notes between requester and administrators per request, with author, role and time. | M | Built |
| MSG-02 | Read receipts (who, when) when the Message Center is opened. | M | Built |
| MSG-03 | Automatic refresh every 15 seconds. | S | Built |
| MSG-04 | New messages from the other side flagged in red on both dashboards and in Request Management, with "N new message(s)" in the tooltip; NEW tag on unread messages in the Message Center. | S | Built |

### 9.6 Notifications

| ID | Requirement | Pri | Status |
|---|---|---|---|
| NOT-01 | E-mails for submission, decision, resubmission, assignment, new message, unread reminder and overdue reminders (section 13). | M | Built |
| NOT-02 | During the DG test phase, e-mails go only to the requester, the assigned administrators and the support mailbox. | M | Built |
| NOT-03 | Official DG/Agency and Contractor contacts notified. | [ ] | Backlog (OQ-12) |

### 9.7 Reporting and dashboards

| ID | Requirement | Pri | Status |
|---|---|---|---|
| RPT-01 | PDF report per request: on-screen preview, then print. | M | Built |
| RPT-02 | Two layouts: two media files per page, or one per page with the full descriptions. | S | Built |
| RPT-03 | Complete texts, Beluga reference and video thumbnail time printed; branded header and page numbers. | S | Built |
| RPT-04 | Print saves the PDF in the `AV-CD-Exports` library (flow AVCD_SavePrintPDF) and shows a download link; later visits offer "Download PDF". | M | Built |
| RPT-05 | File name `<request date yyyymmdd>-<number>_<Type>.pdf`; a new export replaces the previous file. | S | Built |
| DSH-01 | Operational dashboards for requester and administrator; KPI dashboard (average times for administrators only). | S | Built |

### 9.8 Security

| ID | Requirement | Pri | Status |
|---|---|---|---|
| SEC-01 | Roles from `AV-CD-RolesPermissionsList`. | M | Built |
| SEC-02 | Role-restricted buttons and screens hidden or disabled. | M | Built |
| SEC-03 | Data read and written with the signed-in user's own SharePoint permissions; requesters need Read on `AV-CD-Exports`. | M | Built |

## 10. Key user stories and acceptance criteria

| ID | User story | Acceptance criteria (Given / When / Then) |
|---|---|---|
| US-01 | As a requester, I want my DG and my name filled in, so that I type less. | Given an EC account with department COMM.A.4.007, when I start a new request, then DG / Agency shows "COMM - Communication" and I am the Official contact. |
| US-02 | As an external requester, I want to be recorded as the contractor. | Given an `ext.ec.europa.eu` account, when I start a new request, then I am the Contractor contact and the Official contact is empty until I pick one. |
| US-03 | As a requester, I want to know which documents are needed. | Given Case 2 with "Signed direct contract" ticked and no file, when I open Validations, then the documents row fails unless I tick the FTP option. Given Case 6, the row passes without a file. |
| US-04 | As a requester, I want to see text limits before I reach them. | When a description reaches 400 characters, the label shows "(n / 500)"; typing stops at 500. |
| US-05 | As a requester, I want to give the video thumbnail time. | When I type `1:23`, the box turns red and the validation fails; `00:01:23` passes; empty passes. |
| US-06 | As an administrator, I want to decide without leaving the request. | Given a request in Processing, when I click Pending without a message, I cannot proceed; with a message, the status changes and the requester is e-mailed. |
| US-07 | As a user, I want to notice new messages. | Given an unread message from the other side, the notes icon is red on the dashboard and in Request Management; after I open the Message Center it is no longer red. |
| US-08 | As an administrator, I want waiting requests to stand out. | Given a request in Processing for 7 days or more, its clock icon is amber and its tooltip says "Processing for N days". |
| US-09 | As any user, I want an archived PDF of a request. | When I print from the preview, the PDF is saved in `AV-CD-Exports` with the name `20261118-0006_Photo.pdf` and a download link is shown. |
| US-10 | As a requester, I want unambiguous dates. | Media file dates show the month name (e.g. Tue, Nov 24, 2026); in reading mode "24 Nov 2026". |

The full set of test cases is in the test plan (54 cases) and the retest plan (35 cases).

## 11. Business rules

### 11.1 Numbering, fields, dates

| ID | Rule |
|---|---|
| BR-01 | Request number `YY-NNNN` (unchanged); media number `<request>-NN`; PDF file name starts with the request date `yyyymmdd`. |
| BR-02 | Status values: Draft, Processing, Pending ("Need info"), Approved, Partially approved, Rejected, Published. |
| BR-03 | Text limits: request description 500; Description, Photo caption, Description of the podcast 500; Summary of the episode, Script, Credits 255; other single-line fields 255. |
| BR-04 | Publication end date optional; when given, not earlier than the start date. Production end date not earlier than the filming date. |
| BR-05 | Thumbnail time code, if given, matches `hh:mm:ss` (minutes and seconds 00-59). |
| BR-06 | Podcast visual (JPEG / PNG) required for Season 1, Episode 1; VTT subtitles only. |

### 11.2 Contract cases

| Case | Meaning (as shown in the app) | Box under the case | Documents required |
|---|---|---|---|
| 1 | Media produced via a direct or framework service contract | Signed framework contract * | Yes, unless FTP |
| 2 | Media produced via a direct service contract | Signed direct contract | If ticked, unless FTP |
| 3 | Media produced within a low value contract | Signed low value contract | If ticked, unless FTP |
| 4 | Media from a third party with exclusive rights | Signed assignment of rights | If ticked, unless FTP |
| 5 | Media from a third party with non-exclusive rights | Signed licence agreement | If ticked, unless FTP |
| 6 | Produced in-house by an official or contractual agent | Declaration that the photo / video / podcast has been produced in execution of his/her duties | No (the tick is the declaration) |

### 11.3 Decisions and reminders

| ID | Rule |
|---|---|
| BR-10 | Pending and Rejected need a written message (stored as a note). |
| BR-11 | A request reaches Processing only through Submit or Resubmit. |
| BR-12 | Decision date and reviewer recorded (`ReviewedDate`, `ReviewedByContact`). |
| BR-13 | Only ready media files can be ticked as approved. |
| BR-14 | Reminders: Processing or Pending for 7+ days, at most one every 3 days; a message unread for 24 hours triggers a reminder. |

## 12. Data model

| List / library | Purpose | Key columns |
|---|---|---|
| `AV-CD-Requests` | One row per request | RequestNumber, RequestTitle, Description, Status, DG, DG_Agency_Contact, Contractor_Contact, Assignee, CoAssignee, SubmittedOn, ReviewedDate, ReviewedByContact, ArchivedOnly, LastNotifiedStatus and the other flow markers |
| `AV-CD-Mediafiles` | One row per media file (linked by `ParentRequest` = RequestNumber) | CD_MediaNumber, ProductionTitle, MediaType, ContractCase, rights and "provided" ticks, MediaApproved, BelugaReference, ContractingAuthority (also the free-text producer for Video / Podcast), Producer (older person column), FTPPath, **ThumbnailTimecode** (new, single line of text), attachments |
| `AV-CD-Notes` | Message Center | Title / ParentRequest (request number), NoteText, AuthorRole, AuthorName, AuthorEmail, ReadBy, ReadOn |
| `AV-CD-RolesPermissionsList` | Roles | User, Role (ADMINISTRATOR / REQUESTOR), Colour |
| `AV-CD-Exports` (library, `/AVCDExports`) | PDF reports | File per request, version history |

Notes:
- Requests and media files are linked by the request number, not by a lookup column.
- SharePoint requires only the title; the **app** enforces the business rules.
- Lists must stay delegable and under the app's data row limit; index `Status`, `RequestNumber`, `ParentRequest`, `ReadOn` [confirm done].
- Data volumes today and expected: [requests per year], [media files per request].

## 13. Integrations and automation

| # | Flow | Trigger | Recipients |
|---|---|---|---|
| 1 | Request submitted | Status Processing, first time | Administrators (assignee / co-assignee, or all), support mailbox; confirmation to the requester |
| 2 | Status changed | Approved, Rejected, Pending | Requester, assignee, co-assignee, support mailbox (contacts not notified) |
| 3 | Resubmitted | Processing again after a review | Assignee (administrators if none), requester |
| 4 | Assignment | Assignee / co-assignee changed | New and previous (co-)assignee, requester |
| 5 | Second approval (optional) | Approved + Archive only | [deployed? confirm] |
| 6 | New message | Note created | The other party |
| 7 | Unread messages | Weekdays 09:00 | One reminder per message unread 24-48 h |
| 8 | Reminders | Weekdays 08:30 | Processing / Pending for 7+ days, at most one every 3 days |
| – | AVCD_SavePrintPDF | Called by the app on Print | Saves the PDF in `/AVCDExports`, returns the link |

Connectors: SharePoint, Office 365 Users, Office 365 Outlook (shared mailbox as sender), Power Automate. Flow package in production: [version, confirm]; the repository's latest is `CentralDepositFlows_1_1_0_16`.

## 14. Screens and navigation

| Screen | Purpose |
|---|---|
| RequestManagementScreen | List of requests with filters (status, type, dates, Beluga, DG); clock and notes icons |
| RequesDetailScreen | One request: data, contacts, media list with APPROVED ticks, Message Center, decision bar, Submit / Resubmit |
| ChildInfoScreen | Media file, Info tab (title, description, type fields, copy from previous, Beluga reference) |
| ChildMetaScreen | Media file, Metadata tab (dates, place, producer, season / episode, thumbnail) |
| ChildLegalScreen | Media file, Legal & Docs tab (contract case, declarations, attachments, FTP) |
| ChildValidScreen | Media file, Validations tab (checklist that gates *Save Media*) |
| ReviewScreen | Administrator review queue and decision |
| Dashboard-Ope-Requestor / Dashboard-Ope-Administrator | Operational dashboards with new-message flags |
| DashboardScreen | KPI dashboard |
| HomePrintScreen | Export: choose a request, date filters |
| PrintPhotoDetailScreen / PrintVideoDetailScreen / PrintPodcastDetailScreen | Print sheets and PDF preview per type |
| HelpScreen | Help |

## 15. Reporting and KPIs

| KPI | Definition | Where |
|---|---|---|
| Requests by status | Count per status for a period | Dashboards |
| Time to decision | `ReviewedDate` − `SubmittedOn` | KPI dashboard (administrators) |
| Time in status | Now − start of the current status | Request Management (clock icon) |
| Pending rate | Requests that went through Pending / requests decided | [to build] |
| Overdue reviews | Processing for 7+ days | Clock icon, flow 8 |
| Unread messages | Messages with `ReadOn` empty | Notes icons, flow 7 |
| Archived records | Decided requests with a PDF in `AV-CD-Exports` | [to build] |

## 16. Non-functional requirements

| ID | Area | Requirement / status |
|---|---|---|
| NFR-01 | Performance | Delegable filters; app data row limit; 15 s Message Center refresh; notes loaded when the dashboards open. Older App Checker performance notices accepted by decision. |
| NFR-02 | Accessibility | Accessible labels, tab order, focus borders; target: the institution's accessibility policy [audit date]. |
| NFR-03 | Security | Role list, edit locks, deep links re-check the role; flows run with [service account, confirm]. |
| NFR-04 | Audit | SharePoint versioning on requests; notes with author, time and read receipts; PDF version history. |
| NFR-05 | Usability | English interface; mandatory fields marked `*` and yellow border; validation rows say how to fix. |
| NFR-06 | Availability | Microsoft 365 service; no extra infrastructure. |
| NFR-07 | Data protection | Personal data (names, e-mails, model releases) on the SharePoint site; retention [OQ-07]. |
| NFR-08 | Maintainability | Every version kept (FINALnnn) with its build script; flows in a solution. |
| NFR-09 | Compatibility | Desktop browsers for data entry; mobile player for viewing. |

## 17. Gap analysis and backlog

| Gap / opportunity | Current state | Proposal | Value | Effort |
|---|---|---|---|---|
| Form upload (NR-A) | Requesters type everything | Upload the Word form to create a Draft | Less typing (O6) | [ ] |
| Attachment validation by name (NR-B) | Documents checked by eye | Rules by file name and declarations | Legal evidence (O4) | [ ] |
| Notify contacts | Only requester and Central Deposit notified | Decide after the DG phase which e-mails go to the contacts | Transparency | Low |
| Request number with date | `YY-NNNN`; only the PDF name has the date | Keep, or move to a dated number [decision] | Traceability | [ ] |
| Podcast visual pixel sizes | Guidance only | Enforce in the app or keep as guidance (OQ-11) | Quality | [ ] |
| Pending rate / archive KPIs | Not on the dashboards | Add cards | Management view | Low |
| Date filters | Short format (too narrow for month names) | Widen and use the month name | Consistency | Low |

## 18. SWOT

| Strengths | Weaknesses |
|---|---|
| One channel, numbered requests, full history; branded PDF archive; rules enforced by the app; built on existing Microsoft 365 | Canvas app limits (delegation, controls per screen); no Beluga integration; documents checked by eye |
| **Opportunities** | **Threats** |
| Form upload and attachment rules; KPIs for management; rollout to all DGs | Low adoption if e-mail deposits remain accepted; list growth affecting performance; rules not agreed with contract officers |

## 19. Assumptions, constraints, dependencies

- **Assumptions:** all users have Microsoft 365 accounts of the institution; administrators belong to the Central Deposit team; the SharePoint site hosts the data; the support mailbox can send the e-mails.
- **Constraints:** canvas app limits (delegation, data row limit); SharePoint attachments cannot be renamed in place; no Beluga integration.
- **Dependencies:** Microsoft 365 department attribute for the DG pre-fill; the external-account convention (`ext.ec.europa.eu`, "-EXT)") for the contractor pre-fill; requesters' Read access to `AV-CD-Exports`; flow connections owned by [account].

## 20. Risks

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| R1 | DG users keep sending deposits by e-mail | M | H | Communication, cut-off date, champions per DG | [ ] |
| R2 | Department attribute missing or not matching a DG | M | L | DG left empty with a yellow border; user picks it | [ ] |
| R3 | Lists grow and slow the app | L | M | Indexes, delegable filters, archiving | [ ] |
| R4 | E-mails reach the wrong people | L | H | Recipient rules fixed; contacts not notified during the DG phase | [ ] |
| R5 | Business rules change (contract cases, documents) | M | M | Rules documented here; change through the product owner | [ ] |
| R6 | Flow connection owner leaves | L | H | Service account, documented connections | [ ] |
| R7 | Accessibility findings remain | M | M | Audit and fix by parts | [ ] |

## 21. Change impact, communication and training

| Group | What changes for them | Communication / training |
|---|---|---|
| DG requesters | Deposits through the app instead of e-mail and Word forms | Announcement e-mail (sent), one-page requester guide [ ], Help screen |
| External contractors | Same; pre-selected as Contractor | Guide shared through the DG [ ] |
| Central Deposit team | Decisions, messages and PDF in one place | Administrator guide [ ], walkthrough session [date] |
| Management | KPIs from the dashboards | Stakeholder presentation (shared) |

Cut-off date after which e-mailed forms are no longer processed: [date].

## 22. Testing and quality

| Round | Who | Scope | Result |
|---|---|---|---|
| Round 1 (23-24 Nov 2026), on FINAL237 | Central Deposit team | 54 test cases | 46 Pass, 5 Blocked (with suggestions), 1 Not OK, 2 Not run |
| Fixes | Developer | 15 improvements from the suggestions | Delivered in FINAL238, FINAL239, FINAL240 |
| Round 2, on FINAL240 | Central Deposit team | 35 retests covering every improvement | [results] |
| DG testing, in production | DG users | Real deposits | [in progress, feedback by date] |

Acceptance for the wider rollout: no blocking defect open; every high-priority retest passed; the DG feedback reviewed with the product owner [criteria to confirm].

## 23. Release and rollout

| Phase | Content | Date |
|---|---|---|
| Build and Central Deposit test | FINAL207 to FINAL240 | Nov 2026 |
| Production, DG testing | Selected DGs [list] | Since [date] |
| Retest round 2 | 35 retests | [date] |
| DG feedback and fine-tuning | Changes from the DG phase | [date] |
| Wider rollout | All DGs; contacts' notifications decided | [date] |

Each release is a new app version (FINALnnn); earlier versions are kept for rollback.

## 24. Traceability

| Objective | Requirements | Rules | Screens | Flows | Tests |
|---|---|---|---|---|---|
| O1 one channel | REQ-01 to REQ-10 | BR-01, BR-02 | RequestManagement, RequesDetail | 1 | Test plan T1-T15 |
| O2 complete metadata | MED-01 to MED-10, LEG-01 to LEG-06 | BR-03 to BR-06, 11.2 | ChildInfo, ChildMeta, ChildLegal, ChildValid | – | T21-T36; retests R14-R31 |
| O3 faster review | REV-01 to REV-05 | BR-10 to BR-14 | RequesDetail, Review, dashboards | 1-4, 8 | T16-T17, T27; R03, R17 |
| O4 legal evidence | LEG-02 to LEG-04, LEG-07 (backlog) | 11.2 | ChildLegal, ChildValid | – | T30-T36; R18-R21 |
| O5 traceable communication | MSG-01 to MSG-04, NOT-01 to NOT-03 | BR-14 | RequesDetail, dashboards | 6, 7 | T16-T19; R07-R13 |
| O6 archived record | RPT-01 to RPT-05 | BR-01 | HomePrint, Print sheets | AVCD_SavePrintPDF | T37-T51; R22, R27 |

## 25. Open questions and decisions

| ID | Question | Owner | Status |
|---|---|---|---|
| OQ-02 | Role of a signed-in user who is not in the roles list (no access, or requester by default)? | Product owner | Open |
| OQ-04 | Can a rejected request be resubmitted? | Product owner | Open |
| OQ-06 | Documents required for cases 2 to 6 | Contract officers | **Decided:** the signed document of the case when ticked (Cases 2-5); none for Case 6 |
| OQ-07 | Retention of personal data and PDFs | Data protection officer | Open |
| OQ-09 | Migrate historical deposits, or start clean? | Product owner | Open |
| OQ-11 | Enforce podcast visual pixel sizes, or keep as guidance? | AV Library | Open (guidance today) |
| OQ-12 | Which e-mails should the Official and Contractor contacts receive after the DG phase? | Product owner | Open |
| OQ-13 | Keep the request number `YY-NNNN`, or add the date? | Product owner | Open (unchanged today) |
| OQ-14 | Which DGs test now, and when is the wider rollout? | Product owner | Open |
| OQ-15 | Priority of NR-A (form upload) and NR-B (attachment rules) | Product owner | Open |
| OQ-16 | How is Published recorded (the in-app Publish button is hidden), and is the Approved status kept? | Product owner, Central Deposit team | Open |
| OQ-17 | Contract reference number (Cases 1-3): add the column or drop the requirement? | Central Deposit team | Open |
| D-01 | Publication end date optional for all types | Central Deposit team | **Decided** (FINAL238) |
| D-02 | Producer (DG/Agency) as free text for Video and Podcast | Central Deposit team | **Decided** (FINAL239) |
| D-03 | Contacts pre-selected by account type | Central Deposit team | **Decided** (FINAL238) |

## 26. Glossary

| Term | Meaning |
|---|---|
| Central Deposit team / AV Library | The administrators who review and archive audiovisual material |
| Beluga reference | Identifier given when the material is registered in Beluga |
| Case 1 to 6 | The contract situation under which the material was produced or acquired |
| DG / Agency | The department or agency that commissions the production |
| Draft | A request not yet submitted |
| Pending ("Need info") | The administrator asked the requester for information |
| Archive only | Approved, kept in the archive, not published |
| Message Center | The notes between requester and administrators on one request |
| Thumbnail time code | Time in the video (hh:mm:ss) of the frame to use as thumbnail |
| FINALnnn | A delivered version of the app |

## 27. References

| Document | Location |
|---|---|
| Earlier business analysis (FINAL184 baseline, with NR-A / NR-B specifications) | `docs/central-deposit-business-analysis.md` |
| Flow specifications and recipients | `docs/power-automate-flows.md`, `flows/README.md` |
| Test plan (54 cases) and retest plan (35 cases) | `docs/testing/` |
| Diagrams (PNG) | `docs/ba-diagrams/` |
| App versions and build scripts | `msapp-versions/`, `tools/feedback/` |
| Stakeholder presentation | "Testing Feedback Improvements" deck |

## Appendix A. Fields per production type (FINAL240)

Y = shown, Y* = shown and required, – = not shown.

| Field | Photo / Reportage | Video | Podcast |
|---|---|---|---|
| Media file title | Y* | Y* | Y* (podcast title) |
| Description (max 500) | Y* | Y* | Y* (description of the podcast) |
| Capture / production date | Y* | Y* | Y* |
| FTP delivery path | Y* | – | – |
| Language version(s) | – | Y* | Y* |
| Type of product | – | Y* | – |
| Place | Y* | Y* | Y* |
| Production end date | – | Y* | Y* |
| Publication start date | Y (optional, Info tab) | Y* | Y* |
| Publication end date | Y (optional, Info tab) | Y (optional) | Y (optional) |
| Contracting authority / Producer (DG/Agency) | Y* | Y* (free text) | Y* (free text) |
| Contractor / agency | Y* | Y | Y |
| Photo caption (max 500) | Y* | – | – |
| Executive producer | – | Y | Y |
| Script / shotlist (max 255) | – | Y | – |
| Thumbnail (00:00:00) | – | Y (optional, hh:mm:ss) | – |
| Season and episode number | – | – | Y* |
| Title and summary of the episode (max 255) | – | – | Y* |
| Podcast visual | – | – | Y* for Season 1, Episode 1 |
| Contract case, declarations, documents | Y* | Y* | Y* |
