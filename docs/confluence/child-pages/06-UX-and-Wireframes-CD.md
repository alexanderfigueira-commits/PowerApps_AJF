# UX and Wireframes - CD

**Changes** (status in app version FINAL240, December 2026):

- **Status chips.** Planned: All, Draft, Processing, Pending, Published, Rejected, with Approved removed. **As built:** All Status, Draft, Processing, Pending, **Approved**, Rejected. The app keeps the Approved decision (and Partially approved) because the per-archive approval and the e-mails use it; the Publish button is hidden. Whether to drop Approved in favour of Published is open on 03.2.
- **Requestor dashboard** leads with Pending, because that is the only list where the DG has something to do. Processing comes next as reassurance that Central Deposit has the documents, and Recent activity closes the screen with the last changes on the user's own requests. **As built**, plus a red notes icon on each row with unread messages.
- **Administrator dashboard** leads with everything in Processing, sorted by waiting time so the oldest surfaces first, followed by the last decisions taken. **As built**, plus the red notes icon.
- **Rejected card stays.** From the Requestor and Admin row. Transparency for both sides.
- **Success rate card stays**, comparing Published against Processing. [confirm the current card: the KPI dashboard shows Approved and Published requests and Requests to validate]
- **Average time to publish** stays on the Administrator side only, with a monthly trend.

## 1. Screen inventory

Each screen, what it does, and the workflow step it belongs to on **02 Process and Workflow**.

*(Replace the screenshots below with current ones from FINAL240. The old wireframes show the first design: "My requests", "Submitted", "Save request", "Add archive".)*

| Screen | In the app today |
|---|---|
| Home, My requests | **Request Management**: production-type chips, status chips with counts, filters (title, ID, requestor, assignee, date range), columns ID, title, DG, media items, status, assignee, creator, creation date; clock icon (time in status) and notes icon (new messages) per row |
| New request | **Request details**: title, DG / Agency (pre-filled), Contact (Official DG/Agency) and Contact (Contractor) with "+" for people outside the directory, description with counter, production type (locked once an archive exists), Save draft, "Draft saved" pop-up with Add media file, media table with APPROVED column, Message Center, decision bar for administrators |
| Review queue | Review screen: submitted requests on the left, review and decision on the right (administrators only) |
| Archive wizard, Tab 1 Info | Title, description, dates (modern pickers, "Select a date" when empty), place, links; "Copy from previous media item"; Beluga reference (administrators) |
| Archive wizard, Tab 2 Metadata | Language versions, Producer (DG/Agency) free text, credits, script, dates, season / episode, Thumbnail (00:00:00) for video |
| Archive wizard, Tab 3 Legal and Docs | Contract case, the box of the case, rights declarations, attachments or FTP option |
| Archive wizard, Tab 4 Validations | Checklist with Pass / Fail per row and a Fix button that opens the right tab; *Save Media* when all pass |
| Export / Print | Choose a request, preview the PDF (2 per page or 1 per page with full texts), print: saved in SharePoint with a download link |

## 2. Users WF: Requestor vs Administrator

Requestor WF: Central Deposit App - Requestor Workflow – FigJam

Administrator WF: Central Deposit App - Administrator Workflow – FigJam

## 3. Central Deposit App - Screen Access & Permissions Matrix

| Screen | Requestor Access | Administrator Access | Details |
|---|---|---|---|
| DashboardScreen (KPI) | View Only | View | Requestor sees counts; average time and trend are for administrators only. |
| Dashboard-Ope-Requestor / Dashboard-Ope-Administrator | View own | View all | Operational lists with new-message flags. |
| ReviewScreen | No Access | View & Edit | Administrator only: review queue and decision. |
| RequestManagementScreen (My Requests) | View & Edit Owns | View & Edit All | Both roles create requests. Requestor sees only their own requests. Administrator sees all requests except other people's drafts. |
| RequesDetailScreen (Request) | View & Edit Owns | View All, Edit Own | Requestor edits in Draft and Pending only. An administrator who is not the creator only views; the decision bar is for administrators in Processing. |
| HomePrintScreen (Export) | View & Print Owns | View & Print All | PDF preview, print and download. |
| ChildInfoScreen / ChildMetaScreen / ChildLegalScreen / ChildValidScreen | View & Edit Owns | View All, Edit Own | Same lock as the request; Beluga reference editable by administrators. |

### 3.1. MyRequestScreen (Request Management)

**Purpose:** the "My Requests" list: status filter chips, a searchable/filterable table gallery of requests, and the entry point for a new request.

#### 3.1.1. Feature-by-role table

| Area | Control(s) | REQUESTOR | ADMINISTRATOR | BA Comment | Status (FINAL240) |
|---|---|---|---|---|---|
| Row visibility | HomeGallery.Items filter | Own requests only | All requests (no other people's drafts) | OK. Role security nice. | OK |
| Review nav button | NavBtnReview_* | Hidden | Visible | OK. | OK |
| Requestor filter | cmbFilterRequestor | Visible but disabled | Editable | NOK: hide it for requestors. | **Open**: still visible and disabled |
| Assignee filter | cmbFilterAssignee_1 | Visible | Editable | OK. Helps the requestor know who is doing the follow-up. | OK |
| Status chips | HomeChip* | Counts scoped to own requests | Counts scoped to all requests | OK | OK; chips: All Status, Draft, Processing, Pending, Approved, Rejected |
| ID / Title search | HomeFilterRequestID, HomeFilterRequestName | Both visible | Both visible | Bug: both wrote to the same variable. | **Fixed**: each box filters on its own text |
| Date range filter | HomeFilterStart / HomeFilterEnd | Visible | Visible | Validate end date not before start date. | **Fixed**: red border when From is after To; modern pickers |
| DG filter | (no visible control) | — | — | NOK: dead filter logic. Ask Bernardo. | **Open**: still no control on this screen |
| Production-type chips | HomeType* | Visible | Visible | OK. | OK |
| "New request" | HomeBtnNew | Creates own draft | Creates own draft | OK. | OK |
| Row counter / health strip | HomeCounterBar | Scoped to own rows | Scoped to visible rows | OK | OK |
| "More filters" toggle | HomeBtnMoreFilters | Same panel | Same panel | OK. | OK |
| Time in status | Clock icon per row | Visible | Visible | New | Added: "Processing for N days", amber after 7 days |
| New messages | Notes icon per row | Visible | Visible | New | Added: red when the other side wrote unread messages |

### 3.2. DashboardScreen

**Purpose:** KPI landing page: metric cards plus a publish-time trend chart.

#### 3.2.1. Feature-by-role table

| Card / control | REQUESTOR | ADMINISTRATOR | BA Comment | Status (FINAL240) |
|---|---|---|---|---|
| Card 1 - "REJECTED REQUESTS" | Visible, org-wide count (all + this month) | Same numbers | NOK: a requestor sees the whole organisation's rejected count. | **Open**: labels still "All Rejected Requests" |
| Card 2 - "SUCCESS RATE" | Visible, "my" and "all" | Same | NOK: the "my" figure is meaningless. | [confirm]: the dashboard now shows Approved / Published requests |
| Card 3 - "AVG TIME TO PUBLISHED MEDIA" | Hidden | Visible | OK. | OK |
| Requests to validate (Pending card) | Visible | Visible | Requestor: own; Admin: all. Double-check. | [confirm] |
| Validate button | Hidden | Visible | OK. Approval is an admin action. | OK |
| Trend button + panel | Hidden | Visible, 12-month chart | OK | OK |
| Review nav button | Hidden | Visible | OK | OK |

### 3.3. RequestScreen (Request details)

**Purpose:** create/edit a single request: details card, media items table, decision and lifecycle.

#### 3.3.1. Feature-by-role table

| Area | REQUESTOR | ADMINISTRATOR | Verdict | Status (FINAL240) |
|---|---|---|---|---|
| Nav bar inside gallery (Review) | Identical | Identical | NOK: no role differentiation. Double-check. | [confirm] |
| Save draft | Enabled only while Status is Draft | Same | OK. | OK |
| Submit request | Visible when the request exists and is Draft; enabled when every archive is complete | Same | OK. | OK |
| Publish | Was visible to the requestor when Approved | Visible | NOK: Publish not restricted to administrators. | **Fixed**: the Publish button is hidden; publication handling open on 03.2 |
| Decision bar (Approved / Pending / Rejected) | Hidden | Visible in Processing | New | Added; message required for Pending / Rejected |
| Resubmit for review | Visible when Pending, gated on media completeness | Same | OK | OK |
| Rejection / Pending message | In the Message Center | Same | OK | OK; e-mail too |
| Production type picker | Locked once media exists | Same | OK. | OK |
| Request fields (title, description, contacts, DG, AI checkbox) | Were always editable | Same | NOK: fields stay editable after submission. | **Fixed**: read-only outside Draft / Pending (and for administrators who are not the creator) |

## 4. UX findings

### 4.1. The screens are clean and the four tab wizard is a strong pattern. The gaps line up with the three pain points.

| Finding | Status (FINAL240) |
|---|---|
| **Status timeline for the requester.** A small timeline on each request answers "where is my request?". | **Done**: status steps on the request page; time in status in the list; e-mails at each step |
| **Field level rejection.** Bernardo asked for the specific field to be flagged on a rejection. | **Partly**: Pending / Rejected need a message; the Validations tab flags fields before submission. Field flags on a decision: open |
| **Review queue dashboard.** Needs aging, turnaround, breakdown by DG and media type. | **Partly**: time in status (amber after 7 days), average time to publication; breakdown by DG: Phase 3 |
| **Date placeholder.** Dates defaulted to 12/31/2001. | **Done**: empty dates show "Select a date"; dates with the month name |
| **Save then add archive.** The two-step save creates friction. | **Done**: "Draft saved" pop-up with "Add media file" |
| **Contact email pattern.** Checkbox revealing an e-mail field. | **Done**: contacts are people from the directory, or typed with "+" |
| **Media type rule.** Each archive could pick its own media type. | **Done**: one production type per request, locked once an archive exists (decision D-1) |

### 4.2. Findings from the Central Deposit test round (November 2026), all addressed

- Character limits shown before they are reached (counters and maximums in the hints).
- New messages flagged on the dashboards, in Request Management and in the Message Center (NEW tag).
- Clock icon shows the time in the current status instead of the shooting date.
- Correct texts for the contract case boxes.
- External staff pre-selected as Contractor contact.
- Beluga reference and thumbnail time printed in the PDF.
