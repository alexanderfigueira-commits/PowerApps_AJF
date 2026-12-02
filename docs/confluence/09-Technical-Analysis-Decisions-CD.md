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

The examples below come from the app (Power Fx formulas, version FINAL240) and from the e-mail flows, shortened for reading (some variable and column names simplified). They show how each decision is applied. Lines starting with `//` are comments.

### 9.1 Unique request number (TD-07)

When a new request is saved, the app builds the number from the year and the next sequence number:

```
RequestNumber: Right(Text(Year(Today())), 2) & "-" & Text(varNextReqSeq, "0000")
// 2026, sequence 6  ->  "26-0006"
```

### 9.2 Request and archives linked by the request number (TD-06)

The archives of a request are found by a simple text filter, which SharePoint can run on the server for large lists:

```
Filter('AV-CD-Mediafiles', ParentRequest = varCurrentRequest.RequestNumber)
```

### 9.3 Edit locks by status and role (TD-04)

One variable decides whether the screens are editable. Every field uses it:

```
Set(varRequestorLocked,
    varViewOnly Or With(
        { st: Coalesce(varCurrentRequest.Status.Value, "Draft"),
          mine: Lower(varCurrentRequest.'Created By'.Email) = Lower(User().Email) },
        If(varUserRole = "ADMINISTRATOR",
            // an administrator who is not the creator only views
            Not(mine And st in ["Draft", "Processing", "Rejected"]),
            // a requester edits Draft and Pending requests only
            Not(st in ["Draft", "Pending"]))));

// on each field:
DisplayMode: If(varRequestorLocked, DisplayMode.View, DisplayMode.Edit)
```

### 9.4 DG / Agency pre-filled from the department (TD-12)

The department `COMM.A.4.007` gives `COMM`; the app picks the DG that starts with it, else the one that starts with the first 3 characters, else nothing:

```
Set(varUserDG,
    With({ dep: Trim(varUserDept), dgList: Choices('AV-CD-Requests'.DG) },
        With({ k: Left(dep, Find(".", dep & ".") - 1) },      // "COMM"
            Coalesce(
                If(Len(k) >= 2, LookUp(dgList, StartsWith(Value, k)).Value),
                If(Len(dep) >= 3, LookUp(dgList, StartsWith(Value, Left(dep, 3))).Value),
                ""))))
```

### 9.5 Contact pre-selected by account type (TD-12)

```
Set(varMeIsExt,
    "ext.ec.europa.eu" in Lower(User().Email)
    Or "-EXT)" in Upper(User().FullName));
// varMeIsExt = true  -> the user goes to Contact (Contractor)
// varMeIsExt = false -> the user goes to Contact (Official DG/Agency)
```

### 9.6 Business rules checked in the app: the Validations tab (TD-08, TD-11)

Each check is one row with a result and a note that tells the user how to fix it. *Save Media* is enabled only when every row passes:

```
{ Check: "Thumbnail time is hh:mm:ss (Video, optional)",
  Pass:  varChildMediaType <> "Video"
         Or IsBlank(Trim(varChildThumbnail))
         Or IsMatch(Trim(varChildThumbnail), "^\d{2}:[0-5]\d:[0-5]\d$"),
  Note:  "Type the thumbnail time as hh:mm:ss (e.g. 00:01:23) on the Metadata tab, or leave it empty." }

// Save Media button:
DisplayMode: If(CountRows(Filter(colValidations, Not(Pass))) = 0, DisplayMode.Edit, DisplayMode.Disabled)
```

### 9.7 Legal documents only when the case needs them (TD-16, TD-17)

```
// documents are needed for Case 1, or for Cases 2-5 when their signed document is ticked
NEEDS_DOCS =
    Left(varChildContractCase, 6) = "Case 1"
    Or (varDocFramework And Left(varChildContractCase, 6) <> "Case 6");

{ Check: "Legal annexes and supporting documents attached",
  Pass:  Not(NEEDS_DOCS) Or varDocsViaFTP Or CountRows(colLegalAttachments) > 0 }
```

### 9.8 Text limits shown and enforced (TD-09)

```
RS_Description.MaxLength: 500
RS_LblDescription.Text:   "Request description" &
                          If(Len(RS_Description.Text) >= 400, " (" & Len(RS_Description.Text) & " / 500)", "")
// at 432 characters the label reads: Request description (432 / 500)
```

### 9.9 New messages flagged (TD-22)

A request shows a red notes icon when the other side wrote messages nobody has read yet:

```
CountRows(Filter(colNotesAll,
    ParentRequest = ThisItem.RequestNumber
    And IsBlank(ReadOn)                                        // not read yet
    And Lower(AuthorEmail) <> Lower(User().Email)              // not my own message
    And AuthorRole.Value = If(varUserRole = "ADMINISTRATOR", "Requestor", "Administrator")))

// notes icon colour:
Color: If(<count above> > 0, RGBA(192, 57, 43, 1), <normal colour>)
```

### 9.10 E-mail sent once per status change (TD-23)

The flow runs on every change of a request, but sends the e-mail only when the status is new. Afterwards it writes the status into a marker column:

```
// Power Automate trigger condition (flow 1, request submitted)
@and(
    equals(triggerOutputs()?['body/Status/Value'], 'Processing'),
    not(equals(coalesce(triggerOutputs()?['body/LastNotifiedStatus'], ''), 'Processing'))
)
// after sending: LastNotifiedStatus = 'Processing'  -> a second save sends nothing
```

### 9.11 PDF file name with the request date (TD-26)

```
Text(varPrintRequest.Created, "yyyymmdd") & Mid(varPrintRequest.RequestNumber, 3) & "_" & varPrintType & ".pdf"
// request 26-0006 created on 18 Nov 2026, Photo  ->  "20261118-0006_Photo.pdf"
```

## 10. How to change a decision

1. Write the need and the reason on **03.2 Open questions and decisions log**.
2. The product owner approves or rejects it.
3. Update this page (new decision ID, old one marked "replaced"), then build, test and release a new version.
