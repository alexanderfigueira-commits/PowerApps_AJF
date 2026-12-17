# Data Model SharePoint - CD

> The data sits in two linked SharePoint lists: one for the request, one for the archives inside it. One request has many archives. Two more lists (messages, roles) and one library (PDF reports) support them.
>
> As built in app version FINAL240 (December 2026). Column names below are the SharePoint internal names.

*(Keep the attached matrix: AV_Central_De...Matrix_F.xlsx.)*

## 1. Request list (parent): `AV-CD-Requests`

Holds the request header and the workflow status.

| Column | Type | Notes |
|---|---|---|
| ID | Auto number | SharePoint ID |
| RequestNumber | Text | Unique request number `YY-NNNN`, e.g. 26-0006 (RequestSeq holds the sequence) |
| RequestTitle | Text | Request title |
| Description | Note | Purpose and scope (max 500 characters in the app) |
| DG | Choice | The requesting DG; pre-filled from the user's department |
| DG_Agency_Contact | Person | Official contact in the DG (mandatory) |
| Contractor_Contact | Person | Contractor contact (optional) |
| Manual_DG_Agency_Contact, Manual_Contractor_Contact | Text | Contacts typed by hand when the person is not in the directory |
| MediaType_Request | Choice | Photo, Video or Podcast (one media type per request) |
| Status | Choice | Draft, Processing, Pending, Approved, Partially approved, Rejected, Published |
| Assignee, CoAssignee | Person | Central Deposit administrators in charge |
| SubmittedOn | Date and time | First submission |
| ReviewedDate, ReviewedByContact | Date, Person | Last decision and who took it |
| ArchivedOnly | Boolean | Approved for the archive only, not published |
| PublishedDate | Date | Publication date |
| RequestorNotesUpdatedOn, AdminNotesUpdatedOn | Date and time | Last message from each side |
| LastNotifiedStatus, LastNotifiedAssignee, LastNotifiedCoAssignee, SubmissionNotifiedOn | Text / Date | Markers used by the e-mail flows |
| StartRequestDate, EndRequestDate | Date | Request period |

The reviewer comment of the old design (ReviewerComments) is replaced by messages in `AV-CD-Notes`.

## 2. Archive list (child): `AV-CD-Mediafiles`

One row per media item. Linked to the request through **ParentRequest = RequestNumber** (a text key, not a lookup column).

| Column | Type | Notes |
|---|---|---|
| CD_MediaNumber | Text | Archive number `<request>-NN` |
| ParentRequest | Text | The request number |
| ProductionTitle | Text | Archive title |
| MediaType | Choice | Photo, Video, Podcast |
| Description | Note | Content description (max 500 in the app) |
| CaptureDate | Date | Filming, shooting or recording date |
| ProductionPlace | Text | City and country |
| ProductType | Choice | Video only |
| SeriesTitle, EpisodeTitle, EpisodeSummary, SeasonNumber, EpisodeNumber | Text and number | Podcast only (episode summary max 255) |
| PublicationStartDate, PublicationEndDate, ProductionEndDate | Date | Publication end date is optional |
| ReferenceLinks | Note | URLs |
| Tags | Note | Keywords |
| FTPPath | Text | FTP location |
| LanguageVersions | Choice (multi) | Language versions |
| ContractingAuthority | Text | Photo: contracting authority. Video / Podcast: the Producer (DG/Agency), typed as free text |
| Producer | Person | Producer picked from the directory (archives saved before the free-text change) |
| ExecProducerName, Director, PhotographerName, Photographer, CreditContact | Text / Person | Credits, used per media type |
| PhotoCaption, NumberOfPhotos | Note, Number | Photo only (caption max 500) |
| ScriptShotlist | Note | Video (max 255) |
| ThumbnailTimecode | Text | Video only, optional, `hh:mm:ss` (new in FINAL240) |
| PodcastVisual | Image / file | Podcast visual (required for Season 1, Episode 1) |
| AIVoiceover | Boolean | If true, the item fails validation |
| ContractCase | Choice | One of the six cases |
| ContractCase1Sub, FrameworkContractSigned, SpecificContractSigned, OfferProvided | Choice / Boolean | Case 1 details; the signed-document tick of Cases 2-6 |
| NoThirdPartyRights, ModelRelease, ModelReleaseProvided | Boolean | Rights declarations |
| MusicUsed, MusicLicenseProvided | Boolean | Music flag, Annex 7 provided |
| PreexistingRights, PreexistingRightsProvided | Boolean | Annex 6 |
| SubtitlesProvided | Boolean | VTT subtitles provided (SRT not accepted) |
| DocsSharedViaFTP | Boolean | Legal documents travel with the media via FTP |
| MediaApproved | Boolean | Ticked by the administrator (per-archive approval) |
| BelugaReference | Text | Entered by administrators |
| DepositStatus | Choice | For example Pending Approval |
| Notes | Note | Notes on the archive |
| Attachments | Attachments | Legal documents and other files |

Not in the list today: **ContractReference** (contract reference number). Add it if the reference number stays a requirement (see 03.2).

## 3. Supporting lists and library

| List / library | Holds | Key columns |
|---|---|---|
| `AV-CD-Notes` | Message Center | Title / ParentRequest (request number), NoteText, AuthorRole (Administrator / Requestor), AuthorName, AuthorEmail, ReadBy, ReadOn |
| `AV-CD-RolesPermissionsList` | Roles | User, Role (ADMINISTRATOR / REQUESTOR), Colour |
| `AV-CD-Exports` (library `/AVCDExports`) | PDF reports | One file per request, `<request date yyyymmdd>-<number>_<Type>.pdf`, version history |

## 4. How it links back

- Each column traces back to a requirement on **03.1 Must have requirements** and a field on the relevant page under **04 Form and Field Specifications**.
- The status columns drive the lifecycle on **02 Process and Workflow**.
- `LastNotified*` and the notes columns drive the e-mail flows; `ReadOn` drives the new-message flags.
- Lists must stay delegable: index `Status`, `RequestNumber`, `ParentRequest`, `ReadOn` [confirm done].
