# Technical Analysis Decisions - CD

> This page records **how** each requirement is built and **why**. These decisions are final for the current version (FINAL240). Any change goes through the product owner and is recorded here first.
>
> Each decision says what we do, why we do it, and what we deliberately do not do.

## 1. Guiding principles

1. **Use what the Commission already has.** Microsoft 365 only: Power Apps, SharePoint, Power Automate. No extra servers, licences or tools.
2. **The app enforces the rules.** SharePoint stores the data; the app decides what is valid.
3. **Simple before clever.** One way to do each thing, easy to support by the Central Deposit team.
4. **Nothing is lost.** Every request, decision and message is stored with who and when.
5. **Every release can be rolled back.** Each version is kept.

## 2. Platform and access

| ID | Requirement | Decision | Why | We do not |
|---|---|---|---|---|
| TD-01 | TR-1 Tech stack | **Power Apps canvas app + SharePoint lists + Power Automate.** | Included in Microsoft 365, no extra cost, the data stays on the Central Deposit SharePoint site. | Use Dataverse, a model-driven app or a custom web application. |
| TD-02 | TR-2 Authentication | **Microsoft 365 sign-in (EU Login) for everyone.** | One identity for staff and external users with an EC account. | Create separate accounts or passwords. |
| TD-03 | Roles | **Two roles (ADMINISTRATOR, REQUESTOR) stored in the SharePoint list `AV-CD-RolesPermissionsList`.** | The Central Deposit team manages access itself, without IT tickets. | Use Active Directory groups or per-screen permissions. |
| TD-04 | Who can edit | **Edit locks by status:** the requester edits in Draft and Pending only; an administrator who did not create the request only views; decisions are for administrators. | Data cannot change after submission; responsibilities are clear. | Let anyone edit at any status. |

## 3. Data

| ID | Requirement | Decision | Why | We do not |
|---|---|---|---|---|
| TD-05 | BR-1 Track every submission | **Four SharePoint lists and one library:** Requests, Mediafiles (archives), Notes (messages), Roles, and the `AV-CD-Exports` library for PDFs. | Each kind of data has its own place; easy to read and report. | Keep everything in one list, or in Excel files. |
| TD-06 | Link request and archives | **Linked by the request number (text), not by a lookup column.** | Fast, reliable filters in Power Apps on large lists; the number is readable by people. | Use SharePoint lookup columns. |
| TD-07 | FR-2 Unique ID | **Request number `YY-NNNN` created by the app when the request is saved; archive number `<request>-NN`.** | Short, readable, unique per year. | Change the format (only the PDF file name carries the date). |
| TD-08 | FR-1 Mandatory fields | **All business rules are checked in the app** (Validations tab), not in SharePoint. SharePoint only requires the title. | Rules differ by media type and case; the app can explain each failure and offer a Fix button. | Make SharePoint columns mandatory. |
| TD-09 | Text limits | **500 characters** for descriptions and captions, **255** for the other texts, enforced and shown in the app. | Matches SharePoint and the AV Portal; longer texts go as attachment or via FTP. | Accept unlimited text. |

## 4. Request and archive form

| ID | Requirement | Decision | Why | We do not |
|---|---|---|---|---|
| TD-10 | Media type rule | **One media type per request, locked once the first archive exists.** | Each request follows one set of fields and checks. | Mix photo, video and podcast in one request. |
| TD-11 | FR-1 Dynamic form | **A four-tab wizard per archive: Info, Metadata, Legal & Docs, Validations.** *Save Media* and Submit stay blocked until all checks pass. | The requester cannot send an incomplete file. | Allow submission with missing data. |
| TD-12 | Pre-filling | **DG / Agency from the user's Microsoft 365 department; contact pre-selected by account type** (EC staff as Official contact, `ext.ec.europa.eu` accounts as Contractor). Always editable. | Less typing, fewer errors. | Force the pre-filled values. |
| TD-13 | Dates | **Modern date pickers; media dates shown with the month name** (24 Nov 2026). | One click, no day/month confusion. | Use free-text dates or numeric-only formats on media files. |
| TD-14 | Producer (DG/Agency) | **Free text** for video and podcast, stored in the existing column `ContractingAuthority`. Files saved before keep their old producer. | The producer is often not a person in the directory. | Pick the producer from a contact list. |
| TD-15 | Thumbnail | **Optional text field `ThumbnailTimecode`, format `hh:mm:ss` checked as typed** (video only). | The frame is identified by its time in the video. | Upload or check a thumbnail image. |

## 5. Legal documents and files

| ID | Requirement | Decision | Why | We do not |
|---|---|---|---|---|
| TD-16 | FR-4 Rights and legal documents | **Documents are attachments on the archive.** Required for Case 1; for Cases 2-5 when their signed document is ticked; Case 6 is a declaration. | One place per archive; the rule matches each contract case. | Store legal documents in a separate library or by e-mail. |
| TD-17 | Documents via FTP | **"Shared via FTP" option replaces the attachment;** the Validations tab reminds what to include. | Large or numerous files can travel with the media. | Block the request when documents travel by FTP. |
| TD-18 | Document content | **The app checks that the expected documents are attached or announced, not what is inside them** (decision OQ-9). | Content checks need human review. | Read or validate document content automatically. |
| TD-19 | Media files | **Master video, audio and photo files go by FTP; the app records the path.** | SharePoint is not built for large media files. | Upload media files into the app. |

## 6. Review, communication and notifications

| ID | Requirement | Decision | Why | We do not |
|---|---|---|---|---|
| TD-20 | Decision | **Administrators decide inside the request details** (Approved, Pending, Rejected); the Review queue stays available. A message is mandatory for Pending and Rejected. | Decide where you review, with a written reason. | Decide by e-mail or without a reason. |
| TD-21 | Per-archive approval | **Each archive is ticked separately; only complete archives can be ticked;** some ticked = Partially approved. | Accept what is ready without waiting for the rest. | Approve a request with incomplete archives. |
| TD-22 | BR-2 Fewer e-mails | **One Message Center per request** (list `AV-CD-Notes`) with read receipts; new messages flagged in red; automatic refresh every 15 seconds. | The full conversation stays with the request. | Use e-mail threads for questions and answers. |
| TD-23 | Notifications | **Power Automate flows triggered by changes in SharePoint**, sent from the shared mailbox, with marker columns so an e-mail is sent once. | Reliable, no action needed from users, no duplicates. | Send e-mails from the app or by hand. |
| TD-24 | Who is notified | **During the DG test phase: the requester, the assigned administrators and the support mailbox only.** | Controlled rollout. | Notify the Official and Contractor contacts (to decide after the DG phase). |
| TD-25 | Publication | **The app records the decision (Approved) and the Beluga reference; publication happens in Beluga / AV Portal.** The in-app Publish button is hidden. | Publication is done outside the app. | Integrate with Beluga or the AV Portal. |

## 7. Reporting

| ID | Requirement | Decision | Why | We do not |
|---|---|---|---|---|
| TD-26 | Report per request | **PDF built in Power Apps, saved by the flow `AVCD_SavePrintPDF` in the `AV-CD-Exports` library,** named `<request date yyyymmdd>-<number>_<Type>.pdf`; a new export replaces the old one (version history kept). | One archived record per request, findable by date. | Print screen by screen, or keep PDFs on personal drives. |
| TD-27 | FR-5 Dashboards | **Dashboards inside the app** (operational and KPI); time in status on every request. Missing statistics are added in Phase 3 in the app. | Same tool, same permissions, no extra licence. | Build a separate Power BI report in this phase. |

## 8. Delivery and support

| ID | Requirement | Decision | Why | We do not |
|---|---|---|---|---|
| TD-28 | Releases | **Each change is a new app version (`FINALnnn`), built by a script and kept in the repository.** | Every change is traceable and can be rolled back. | Edit the production app without a saved version. |
| TD-29 | Testing | **Every release is tested against a written test plan;** every fix gets a retest case. | Nothing is left unchecked. | Release untested changes. |
| TD-30 | Performance | **Delegable filters, data loaded per screen, indexed SharePoint columns** (Status, RequestNumber, ParentRequest, ReadOn). | The app stays fast as the lists grow. | Load whole lists without filters. |

## 9. Examples in code

One example for every decision, in the same order as the tables above. The examples come from the app (Power Fx formulas, version FINAL240), the e-mail flows and the delivery scripts, shortened for reading (some names simplified). Lines starting with `//` or `#` are comments.

### 9.1 Platform and access

**TD-01 Power Apps + SharePoint + Power Automate.** The app writes straight into a SharePoint list; no other database:

```
Patch('AV-CD-Requests', Defaults('AV-CD-Requests'),
    { RequestTitle: RS_Title.Text, Description: RS_Description.Text, Status: {Value: "Draft"} })
```

**TD-02 Microsoft 365 sign-in.** The app never asks for a password; it reads who is signed in:

```
User().Email                              // e.g. firstname.lastname@ec.europa.eu
Office365Users.MyProfile().Department     // e.g. COMM.A.4.007
```

**TD-03 Roles in a SharePoint list.** Anyone not in the list is a requester:

```
Set(varUserRole,
    Coalesce(LookUp('AV-CD-RolesPermissionsList', UserEmail.Email = User().Email, Role.Value), "REQUESTOR"));

// the Review button is shown to administrators only
NavBtnReview.Visible: varUserRole = "ADMINISTRATOR"
```

**TD-04 Edit locks by status and role.** One variable decides whether the screens are editable; every field uses it:

```
Set(varRequestorLocked,
    varViewOnly Or With(
        { st: Coalesce(varCurrentRequest.Status.Value, "Draft"),
          mine: Lower(varCurrentRequest.'Created By'.Email) = Lower(User().Email) },
        If(varUserRole = "ADMINISTRATOR",
            Not(mine And st in ["Draft", "Processing", "Rejected"]),   // other administrators only view
            Not(st in ["Draft", "Pending"]))));                         // requesters edit Draft and Pending only

// on each field:
DisplayMode: If(varRequestorLocked, DisplayMode.View, DisplayMode.Edit)
```

### 9.2 Data

**TD-05 Four lists and one library.** Each screen loads only the list it needs:

```
ClearCollect(colNotesAll, Sort('AV-CD-Notes', ID, SortOrder.Descending));   // messages
ClearCollect(colPrintExports, Sort('AV-CD-Exports', Modified, SortOrder.Descending));   // PDF library
```

**TD-06 Linked by the request number.** A simple text filter, which SharePoint runs on the server:

```
Filter('AV-CD-Mediafiles', ParentRequest = varCurrentRequest.RequestNumber)
```

**TD-07 Request number `YY-NNNN`.**

```
RequestNumber: Right(Text(Year(Today())), 2) & "-" & Text(varNextReqSeq, "0000")
// 2026, sequence 6  ->  "26-0006";  its archives: "26-0006-01", "26-0006-02"
```

**TD-08 Rules checked in the app.** Each check is one row of the Validations tab, with the fix in plain words:

```
{ Check: "FTP delivery path provided",
  Pass:  IsMatch(Trim(varChildFTPPath1), "^(ftp|ftps|sftp|https?)://\S+$", MatchOptions.IgnoreCase),
  Note:  "Paste a valid link in the FTP delivery path on the Info tab." }
```

**TD-09 Text limits 500 / 255.**

```
RS_Description.MaxLength: 500
RS_LblDescription.Text: "Request description" &
    If(Len(RS_Description.Text) >= 400, " (" & Len(RS_Description.Text) & " / 500)", "")
// at 432 characters: "Request description (432 / 500)"
```

### 9.3 Request and archive form

**TD-10 One media type per request.** The type picker locks as soon as the first archive exists:

```
DisplayMode: If(CountRows(colArchives) > 0 Or varRequestorLocked, DisplayMode.View, DisplayMode.Edit)
```

**TD-11 Four-tab wizard, blocked until valid.** *Save Media* works only when every validation row passes:

```
CV_BtnSaveArchive.DisplayMode:
    If(CountRows(Filter(colValidations, Not(Pass))) = 0, DisplayMode.Edit, DisplayMode.Disabled)
```

**TD-12 Pre-filling.** DG from the department, contact by account type:

```
// "COMM.A.4.007" -> "COMM" -> the DG that starts with COMM
Set(varUserDG, With({ k: Left(varUserDept, Find(".", varUserDept & ".") - 1) },
    Coalesce(LookUp(Choices('AV-CD-Requests'.DG), StartsWith(Value, k)).Value, "")));

// external account -> Contact (Contractor); EC staff -> Contact (Official DG/Agency)
Set(varMeIsExt, "ext.ec.europa.eu" in Lower(User().Email) Or "-EXT)" in Upper(User().FullName));
```

**TD-13 Dates with the month name.**

```
CM_ShootDate.Format: DatePickerFormat.LongAbbreviated        // "Tue, Nov 24, 2026" while editing
CM_ShootDate_Txt.Text: If(IsBlank(CM_ShootDate.SelectedDate), "Not provided",
                          Text(CM_ShootDate.SelectedDate, "dd mmm yyyy"))   // "24 Nov 2026" in reading mode
```

**TD-14 Producer as free text.** Typed text is saved in `ContractingAuthority`; older files fall back to the person column:

```
CM_Producer.OnChange: Set(varChildProducer, Self.Text); Set(varChildContractingAuthority, Self.Text)

// when an archive is opened:
Set(varChildProducer, Coalesce(ThisItem.ContractingAuthority, Concat(ThisItem.Producer, DisplayName, ", ")))
```

**TD-15 Thumbnail time code `hh:mm:ss`.**

```
CM_Thumbnail.BorderColor: If(Not(IsBlank(varChildThumbnail))
    And Not(IsMatch(varChildThumbnail, "^\d{2}:[0-5]\d:[0-5]\d$")), Red, Navy)   // "1:23" red, "00:01:23" fine

// saved with the archive:
Patch('AV-CD-Mediafiles', ..., { ThumbnailTimecode: Trim(varChildThumbnail) })
```

### 9.4 Legal documents and files

**TD-16 Documents only when the case needs them.**

```
NEEDS_DOCS = Left(varChildContractCase, 6) = "Case 1"
             Or (varDocFramework And Left(varChildContractCase, 6) <> "Case 6");
// Case 1: always;  Cases 2-5: when "Signed ... contract / assignment / licence" is ticked;  Case 6: never
```

**TD-17 FTP instead of attachments.**

```
{ Check: "Legal annexes and supporting documents attached",
  Pass:  Not(NEEDS_DOCS) Or varDocsViaFTP Or CountRows(colLegalAttachments) > 0 }

// reminder row, never blocks:
If(varDocsViaFTP, Collect(colValidations,
    { Check: "Shared via FTP: remember to include the full texts / legal documents", Pass: true }))
```

**TD-18 Presence, not content.** The app counts and types the files; it never opens them:

```
{ Check: "No SRT files attached (Video - VTT only)",
  Pass:  CountRows(Filter(colAttachments, EndsWith(Lower(Name), ".srt"))) = 0 }
```

**TD-19 Media files by FTP.** The app stores the link only (see TD-08); the file itself never passes through the app:

```
Patch('AV-CD-Mediafiles', ..., { FTPPath: Trim(varChildFTPPath1) })
```

### 9.5 Review, communication and notifications

**TD-20 Decision inside the request, message mandatory.** Pending and Rejected stay disabled until a message is typed; the message is saved as a note:

```
BtnPending.DisplayMode:
    If(varUserRole = "ADMINISTRATOR" And varCurrentRequest.Status.Value = "Processing"
       And Not(IsBlank(Trim(RS_DecComment.Text))), DisplayMode.Edit, DisplayMode.Disabled)

BtnPending.OnSelect:
    Patch('AV-CD-Requests', varCurrentRequest, { Status: {Value: "Pending"}, ReviewedDate: Now() });
    Patch('AV-CD-Notes', Defaults('AV-CD-Notes'),
        { Title: varCurrentRequest.RequestNumber, NoteText: RS_DecComment.Text, AuthorRole: {Value: "Administrator"} })
```

**TD-21 Per-archive approval.** Only a complete archive can be ticked:

```
ChkApproved.DisplayMode: If(ThisItem.Validation = "Ready", DisplayMode.Edit, DisplayMode.Disabled)
ChkApproved.OnCheck:     Patch('AV-CD-Mediafiles', LookUp('AV-CD-Mediafiles', ID = ThisItem.SPId), { MediaApproved: true })
// some archives ticked -> request "Partially approved"
```

**TD-22 Message Center with read receipts and red flags.**

```
// unread messages from the other side
CountRows(Filter(colNotesAll, ParentRequest = ThisItem.RequestNumber And IsBlank(ReadOn)
    And Lower(AuthorEmail) <> Lower(User().Email)
    And AuthorRole.Value = If(varUserRole = "ADMINISTRATOR", "Requestor", "Administrator")))

NT_MessageTimer.Duration: 15000      // refresh every 15 seconds
```

**TD-23 E-mail sent once per change.** Power Automate trigger condition:

```
@and(
    equals(triggerOutputs()?['body/Status/Value'], 'Processing'),
    not(equals(coalesce(triggerOutputs()?['body/LastNotifiedStatus'], ''), 'Processing'))
)
# after sending: LastNotifiedStatus = 'Processing'  -> saving again sends nothing
```

**TD-24 Who is notified.** Flow 2 builds its recipients from the request; the Official and Contractor contacts are not in the list:

```
@union(createArray(Author/Email), createArray(Assignee/Email),
       createArray(CoAssignee/Email), createArray(variables('SupportMailbox')))
# never DG_Agency_Contact or Contractor_Contact
```

**TD-25 Publication outside the app.** The app records the Beluga reference; the Publish button is hidden:

```
RS_BtnPublish.Visible: false
CI_BtnBelugaSave.OnSelect: Patch('AV-CD-Mediafiles', LookUp('AV-CD-Mediafiles', ID = id), { BelugaReference: ref })
```

### 9.6 Reporting

**TD-26 PDF saved in SharePoint with the request date in the name.**

```
Text(varPrintRequest.Created, "yyyymmdd") & Mid(varPrintRequest.RequestNumber, 3) & "_" & varPrintType & ".pdf"
// 26-0006 created on 18 Nov 2026, Photo  ->  "20261118-0006_Photo.pdf"
AVCD_SavePrintPDF.Run(fileName, PDF(PrintGallery))      // the flow stores it in /AVCDExports and returns the link
```

**TD-27 Dashboards inside the app.** Average time from creation to decision, in days:

```
Round(Average(curSet, DateDiff(Created, ReviewedDate, TimeUnit.Hours)) / 24, 1)
// card visible to administrators only:
Visible: varUserRole = "ADMINISTRATOR"
```

### 9.7 Delivery and support

**TD-28 Every change is a new saved version.**

```
# build the new version from the previous one, then pack and keep it
python3 tools/feedback/build_FINAL240.py
python3 tools/pack_final.py msapp-versions/AV-CD-FINAL240-video-thumbnail-timecode.msapp newV102
git commit -m "FINAL240: optional Thumbnail (00:00:00) time code for Video media files"
```

**TD-29 Every release tested; every fix retested.** One retest case, as written in the retest plan:

```
R27 | Video - Thumbnail saved and printed
  Steps:    Save Media; reopen the media file; Preview Print in both modes
  Expected: value kept; the PDF shows "Thumbnail 00:01:23"; a video without it shows "Not provided"
  Result:   Pass / Not OK / Blocked / Not run
```

**TD-30 Performance.** Filters that SharePoint can run on the server (delegable), on indexed columns:

```
// good: delegable, runs on the server
Filter('AV-CD-Requests', Status.Value = "Processing")
// avoided on large lists: functions SharePoint cannot run, which only see the first rows
Filter('AV-CD-Requests', "COMM" in Lower(Description))
```

## 10. How to change a decision

1. Write the need and the reason on **03.2 Open questions and decisions log**.
2. The product owner approves or rejects it.
3. Update this page (new decision ID, old one marked "replaced"), then build, test and release a new version.
