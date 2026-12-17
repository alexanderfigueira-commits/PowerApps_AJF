# Process and Workflow - CD

| Earlier UI notes | Status |
|---|---|
| Save button in place of Submit, visible but disabled until applicable | Done |
| Style the Add Media button to match Submit | Done |

> Process and Workflows describes what is Legacy and what is New (as built, app version FINAL240, December 2026).

## 1. Legacy/Current Workflows

*(Keep the legacy diagram: Requestor and Administrator view.)*

### 1.1. The requester

DGs and agencies that send audiovisual productions to the Central Deposit.

1. Open the app (Request Management) and start a new request.
2. Fill the request header (title, description up to 500 characters, DG / Agency, contacts) and save it. Saving creates the request with the status **Draft**. The DG / Agency is pre-filled from the user's Microsoft 365 department; the user is pre-selected as Official contact (EC staff) or as Contractor (external staff).
3. Add one or more archives. An archive is a single media item: a photo reportage, a video, or a podcast episode. All archives of a request have the same media type.
4. For each archive, complete the four tab wizard:
   1. Tab 1 Info: title, description, dates, place (and, for photos, caption and FTP path).
   2. Tab 2 Metadata: language versions, producer and credits, dates, season / episode (podcast), thumbnail time (video).
   3. Tab 3 Legal and Docs: contract case, rights declarations, document uploads or FTP option.
   4. Tab 4 Validations: the readiness gate. Each failing row has a **Fix** button that opens the right tab.
5. If the readiness check fails, go back and fix the item. If it passes, save the archive and either add another or submit the whole request. Submitting moves it to **Processing**.
6. Media files are sent through the FTP transfer channel.
7. Follow progress from Request Management and the Requestor dashboard: status badge, time in the current status, and a red notes icon when the Central Deposit team has written a message.

### 1.2. The Administrator (The Central Deposit team)

1. Every submitted request lands in one place with the status **Processing** (Review queue, Request Management, Administrator dashboard).
2. The Administrator runs the validation: technical, copyright and legal.
3. If documentation or information is missing, the request goes to **Pending**. The Administrator writes a message (mandatory) that reaches the Requestor in the Message Center and by e-mail. Once the Requestor corrects and resubmits, the request goes back to Processing.
4. If the request can't be accepted, it is set to **Rejected** with a message (mandatory).
5. The Administrator ticks each ready archive (APPROVED column; only complete archives can be ticked) and sets **Approved**; with only some archives ticked the request shows **Partially approved**. All decisions are taken inside the request details (decision bar) or from the Review queue.
6. The Administrator records the Beluga reference and takes care of preservation and publication (see 1.3).
7. The dashboards give the Administrator a view of all requests: totals by status, requests to validate, average time to publication, and requests waiting 7 days or more (amber clock).

### 1.3. Downstream consumers and external stakeholders

These are the groups the Administrator serves once a request is validated.

1. The files are uploaded into Beluga, which is the management layer.
2. The master copy is kept in the storage system, not in Beluga. The IT, storage and preservation team receives the preservation requests.
3. Publication to the AV Portal is conditional. If the technical and legal requirements are met, the media is published, and EU citizens can then access it through the portal. If not, it stays archived (Archive only) and is not public.
4. Editorial teams get access to validated assets for internal reuse.
5. Legal teams receive the rights data they need for rights compliance.
6. Rights holders are contacted when rights need clarifying during validation.

Note: They do not interact directly with the Application. Each request can be exported as a PDF report (saved in the `AV-CD-Exports` library) to share with them.

## 2. New Workflow

### 2.1. Statuses

#### 2.1.1. Status Sequence

*(Keep the status lifecycle diagram; add Approved / Partially approved between Processing and Published, see the note under the table.)*

| Status | Set/Triggered by | What the requester sees |
|---|---|---|
| **Draft** | Requester | Still editing, not yet sent |
| **Processing** | Requester (Submit / Resubmit) | Waiting in the review queue for Administrator action |
| **Pending** | Central Deposit | Waiting for Requestor action; the message says what is missing |
| **Rejected** | Central Deposit | Closed with a message |
| **Approved** / **Partially approved** | Central Deposit | Accepted (all archives / some archives) |
| **Published** | Central Deposit | Accepted, moved to Beluga / AV Portal publication |

> **As built:** the app keeps the **Approved** decision (and Partially approved). The in-app Publish button is hidden in FINAL240, so Approved is the last status the app sets today. How and when **Published** is recorded is open (OQ on 03.2).

#### 2.1.2. Status Display Order

*(Keep the "Request Management Screen: default view by role" diagram.)*

- Requestor focus: Pending, then Draft, then Processing, then all others.
- Administrator focus: Processing, then Pending, then all others. Drafts are never visible to the Administrator.
- Status chips in the app today: All Status, Draft, Processing, Pending, Approved, Rejected, with counts scoped to the user's role.
- Opening the list on the first status that has requests, and the 20-item maximum: [confirm in the app].

#### 2.1.3. Status General Flow

*(Keep the "Central Deposit - Request Flow" diagram.)*

E-mails sent at each step (Power Automate):

| # | When | Who receives it |
|---|---|---|
| 1 | Request submitted | Central Deposit (assignee / co-assignee, or all administrators), support mailbox; confirmation to the requester |
| 2 | Approved, Rejected or Pending | Requester, assignee, co-assignee, support mailbox |
| 3 | Resubmitted | Assignee (administrators if none), requester |
| 4 | Assignee changed | New and previous (co-)assignee, requester |
| 6 | New message | The other party |
| 7 | Message unread for 24 h | The other party (weekdays 09:00) |
| 8 | Processing or Pending for 7+ days | Reminder, at most one every 3 days (weekdays 08:30) |

During the DG test phase the Official DG/Agency and Contractor contacts receive no e-mail.

### 2.2. Dashboards

#### 2.2.1. Updates (Latest and Oldest)

Display specific lists based on:

- role
- user ID
- status

| Requestor View (filter by user ID + all statuses) | Administrator View (from all users + all statuses except Draft) |
|---|---|
| **Requires User Attention (TODO): (oldest first)** Oldest updates Pending requests (Asc date order) joined with latest updates Draft requests (Asc date order) | **Requires Administrator Attention (TODO): (oldest first)** Oldest updates Pending requests (Asc date order) joined with latest updates Processing requests (Asc date order) |
| **Latest User Updates: (newer first)** Latest user updates on Draft and Pending requests (Desc date order) | **Latest Administrators In Progress Updates: (newer first)** Latest administrator updates on Pending and Processing requests (Desc date order) |
| **Final Validations: (newer first)** List of the latest updates Published/Approved and Reject requests (mixed) (Desc date order) | **Final Validations: (newer first)** Latest administrator updates on Published/Approved and Reject requests (Desc date order) |

*Notes:* 'joined with' means there are 2 lists concatenated. 'and' means that the 2 lists have only one order (all together).

**As built:** both operational dashboards show these three lists, and each row has a red notes icon when the other side wrote a message nobody has read yet (tooltip "N new message(s)").

#### 2.2.2. Statistics (only for Administrator)

Filter based on Start and End Dates.

| Statistic | In the app (FINAL240) |
|---|---|
| Rejected (total + percentage) | Partly: total (all and this month); percentage [to add] |
| Published (total + percentage) | Partly: Approved and Published totals |
| Average time to approve | Yes: average time from request creation to publication, with a monthly trend (administrators only) |
| Longest time to approve | [to add] |
| Shortest time to approve | [to add] |
| Total unique users | [to add] |
| Top 3 users with more requests | [to add] |
| Top 3 DG with more requests | [to add] |
| Total requests per DG | [to add] |
| Requests to validate (all / this month) | Yes (added) |
| Time in the current status per request | Yes, in Request Management (amber after 7 days) |

## 3. Pending Tasks by PowerApps Page

### 3.1. 1st Phase

30 Sep 2026

**Request Management**

| Task | Status | |
|---|---|---|
| **Status**: Add a "Processing" status (keep "Pending") filtering properly. | Finalized | 21 Sep 2026 |
| **Requestor filter**: lock to the current user for Requestors, show all with "All" as default for Admins | Finalized | 21 Sep 2026 |
| **Assignee filter**: Fix the Assignee field after approval and show the assignment in the requests gallery | Finalized | 21 Sep 2026 |
| Add a **Beluga Reference(s)** field on *Approved* status, visible and searchable by admins only | Finalized | 21 Sep 2026 |

**New Request**

| Task | Status | |
|---|---|---|
| **Save button**: in place of Submit, visible but disabled until applicable | Finalized | 21 Sep 2026 |
| **Media button**: Style to match Submit button | Finalized | 21 Sep 2026 |

**Request Info**

| Task | Status | |
|---|---|---|
| **View mode for Processing**: Make the request only in view-mode for the requestor while status is Processing except the notes field | Finalized | 22 Sep 2026 |
| **Required fields**: Message showing which required fields or attachments are missing | Finalized | 22 Sep 2026 |

**Request Legal and Docs**

| Task | Status | |
|---|---|---|
| Add a **"No third-party rights" option** as a radio button in Rights & Declarations | Finalized | 22 Sep 2026 |
| **Update** the **label** of the Contract Case 2 to "Direct Service Contract" | Finalized | 22 Sep 2026 |
| **View mode for Processing**: Make the request only in view-mode for the requestor while status is Processing except the notes field | Finalized | 22 Sep 2026 |
| **Required fields**: Message showing which required fields or attachments are missing | Finalized | 22 Sep 2026 |

**Export**

| Task | Status | |
|---|---|---|
| Power Apps PDF Print Reporting Screen | Finalized | Nov 2026 |

**General**

| Task | Status | |
|---|---|---|
| Notify the requestor and Central Deposit FMB on every new request | Finalized | [date] |
| Notify the requestor on every status change | Finalized | [date] |

**Review**

| Task | Status | |
|---|---|---|
| Add an editable requestor notes field with a tooltip, and notify the admin when a new comment is added | Finalized (Message Center, flow 6) | [date] |
| Support assignee handoff between admins and notify the new assignee | Finalized (flow 4) | [date] |
| Add a button Symbol > to better navigation on left Galley of the screen | Finalized | 22 Sep 2026 |
| Add a Notes field that both Requestor and Admin can fill in after submission | Finalized | 22 Sep 2026 |
| Fix the Assignee field after approval and show the assignment in the requests gallery | Finalized | [date] |

**Dashboard**

| Task | Status | |
|---|---|---|
| Create an operational dashboard with separate views for Requestor and Administrator | Finalized | [date] |

### 3.2. 2nd Phase

31 Oct 2026, completed with the Central Deposit test round (November 2026)

| Page | Task | Status | |
|---|---|---|---|
| Export | PDF preview, two layouts (2 per page / 1 per page with full texts), branded header, saved in SharePoint with a download link | Finalized | Nov 2026 |
| Request details | Approval on demand: Approved / Pending / Rejected inside the request, message required for Pending / Rejected | Finalized | Nov 2026 |
| All date fields | Modern date pickers; media dates with the month name | Finalized | Nov 2026 |
| New Request | DG pre-filled from the department; contact pre-selected by account type | Finalized | Nov 2026 |
| Request Management, dashboards | New messages flagged in red; time in status (clock icon) | Finalized | Nov 2026 |
| Message Center | NEW tag on unread messages | Finalized | Nov 2026 |
| Legal and Docs | Case texts per case; documents required only when the case needs them; FTP option and reminder | Finalized | Nov 2026 |
| Metadata | Publication end date optional; Producer (DG/Agency) free text; Thumbnail (00:00:00) for video | Finalized | Nov 2026 |

### 3.3. 3rd Phase

January 2027

| Page | Task | Status |
|---|---|---|
| KPI dashboard | Statistics still missing in 2.2.2 (percentages, longest / shortest time, users, top DGs, requests per DG) | To do |
| Request details | Decide how Published is recorded (OQ) | To decide |
| All | Changes from the DG test feedback | To do |
