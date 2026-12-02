# Form/Field Specifications - CD

> A note on the media type rule: one media type per request. **As built:** the production type is chosen on the request and locked once the first archive exists.
>
> If a project/request covers more than one media type in different contexts, the DG opens a separate request for each.
>
> Within each project/request, multiple entries/archives of the same media type are allowed in one request, for example several photos in one reportage.
>
> The column **In app (FINAL240)** says how each field works in the application today. Differences from the original specification are marked **Δ**.

Navigation guide:

1. Request Header (shared)
2. Video Archive Fields
3. Photo Archive Fields
4. Podcast Archive Fields
5. Contract Cases and Rights Matrix (shared)

---

## 1. Request header (shared)

- These fields belong to the request as a whole and are the same for every media type.
- They map to the New request screen.
- See **06 UX and Wireframes**.

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| DG requesting | Dropdown | Yes | Predefined list of EC services and DGs | Pre-filled from the user's Microsoft 365 department; can be changed |
| Request title / project name | Text | Yes | The name of the request | As specified |
| Official in DG | Person (directory) | Yes | Primary contact in the requesting DG | Contact (Official DG/Agency); the user is pre-selected if EC staff; a person not in the directory can be typed with "+" |
| Other contact | Person or text | No | Secondary contact | **Δ** Contact (Contractor), optional; the user is pre-selected if external staff |
| Contact email | Text | No | Email for the point of contact | **Δ** No separate field: the e-mail comes from the selected person, or is typed with "+" |
| Description | Note | No | Purpose, context and scope of the request | Max 500 characters, counter from 400 |
| Production type | Choice | Yes | Photo, Video or Podcast | Locked once the first archive exists |
| Status | Choice | Set by system | See **02 Process and Workflow** | Draft, Processing, Pending, Approved, Partially approved, Rejected, Published |

ℹ️ Each request holds one or more archives. The archive fields live on the media pages: **04.2 Video**, **04.3 Photo**, **04.4 Podcast**.

## 2. Video archive fields

- Fields for a video archive.
- The contract cases and the rights declarations are shared across all media types and are described on **04.5 Contract cases and rights matrix**.

### 2.1. Identification

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Type of product | Choice | Yes | For example clip, social media clip, animation, teaser | As specified |
| Title | Text (255) | Yes | The video title as it appears on the AV Portal | As specified |
| Description or summary | Note | Yes | Free text describing the video | Max 500 characters |

### 2.2. Dates

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Filming date | Date | Yes | When the video was shot | Modern date picker, month name shown |
| Production end date | Date | No | When post production finished | Not earlier than the filming date |
| Publication start date | Date | Yes | Go live date on the AV Portal | As specified |
| Publication end date | Date | No | If applicable | Optional; not earlier than the start date |

### 2.3. Place and references

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Production place | Text (255) | Yes | City and country where shot | As specified |
| Links | Note | No | More info, event, press conference, debate. One URL per line | As specified |
| Pertinent tags | Note | No | Comma separated keywords | As specified |

### 2.4. Language

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Language version(s) | MultiChoice | Yes | Languages of the voice-over. AI generated voice-over is not accepted | As specified |
| AI voice-over confirmation | Boolean | Yes | Submitter confirms no AI voice-over was used | Ticking "AI-generated voice-over" blocks the archive |

### 2.5. Subtitles

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Subtitles provided | Choice (Yes/No) | Yes | If Yes, subtitle files are expected on the attachments | **Δ** VTT files only; SRT files are refused by the validation |
| Subtitle languages | MultiChoice | Conditional | Required when subtitles provided is Yes | [not a separate field in the app] |

### 2.6. Production credits

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Producer (contracting authority) | Text (255) | Yes | The EC service that commissioned the production | Producer (DG/Agency), free text, yellow border when empty |
| Executive producer (contractor or agency) | Text (255) | Yes | External agency or contractor | **Δ** Optional in the app |
| Director | Text (255) | No | Name and function | [confirm label in the app] |
| Motion designer | Text (255) | No | Animation or motion graphics | [confirm] |
| Photographer | Text (255) | No | Name and function | [confirm] |
| Other credits | Note | No | Format: name then function, one per line | Credits, max 255 characters |

### 2.7. Editorial

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Script or shotlist | Note | No | With timing, names and functions of personalities filmed. If long, upload as attachment | Max 255 characters; longer texts as attachment or via FTP |
| Thumbnail timecode | Text | No | Format HH:MM:SS. The frame to use as the video thumbnail | "Thumbnail (00:00:00)", checked as typed, printed in the PDF |

### 2.8. Contract and rights

The contract case, Case 1 sub type and the rights declarations (recognisable persons, music, pre-existing rights) are shared. See **04.5 Contract cases and rights matrix**.

### 2.9. Files and attachments

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Master video file | Library | Yes | Format and codec per AV Library guidelines | Sent via FTP; not a field in the app |
| Thumbnail visual (horizontal) | Library | Yes | 1280x720 pixels, JPEG or PNG, should match the declared timecode | **Δ** Not checked by the app |
| VTT subtitle file(s) | Attachment | Conditional | One per language. Naming VTT_<lang>.vtt | Attachments; file type checked, naming not checked |
| Script or shotlist file | Attachment | No | PDF or DOCX, only if the script field is too long | As specified |
| Other documents | Attachment | No | Anything else relevant | As specified |

ℹ️ Legal scans (contract, assignment of rights, licence, in house declaration, model releases, music annex, pre-existing rights annex) follow the matrix on **04.5 - Contract cases and rights matrix.**

## 3. Photo archive fields

Fields for a photo reportage. The contract cases and rights declarations are shared and described on **04.5 Contract cases and rights matrix**.

### 3.1. Reportage identification

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Title of reportage | Text (255) | Yes | The reportage title as it appears on the AV Portal | As specified |
| Description of the reportage | Note | Yes | Free text describing the reportage as a whole | Max 500 characters |

### 3.2. Dates

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Shooting date | Date | Yes | When the photos were taken. If a multi day reportage, the first day | As specified |
| Date of publication online | Date | Yes | When the reportage goes live on the AV Portal | **Δ** Optional (publication start and end dates on the Info tab) |

### 3.3. Place and references

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Place where the photos were taken | Text (255) | Yes | City and country | As specified |
| Links | Note | No | One URL per line | As specified |
| Pertinent tags | Note | No | Comma separated keywords | As specified |

### 3.4. Per photo metadata

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Caption (names and positions) | Note | Yes | Names and functions of personalities photographed, clearly identified | Photo caption / Short description, max 500 characters, **per reportage** |

Note: whether this level of detail is needed for every individual photo, or only per reportage, is decision D-2 on **03.2 Open questions and decisions log**. The app implements it per reportage.

### 3.5. Production credits

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Contracting authority | Text (255) | Yes | The EC service that commissioned the reportage | As specified (Producer (DG/Agency) validation row) |
| Contractor or agency | Text (255) | Yes | External agency or contractor | As specified |
| Name of the photographer | Text (255) | Yes | Full name of the person who took the photos | As specified |
| Other credits | Note | No | Name then function, one per line | As specified |

### 3.6. Contract and rights

The contract case, Case 1 sub type and the recognisable persons and model release declarations are shared. See **04.5 Contract cases and rights matrix**. Photo has no music or pre-existing rights section.

### 3.7. Files and attachments

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| AV content FTP link | Text | Yes | The files stored in the FTP library | FTP delivery path, required |
| Other documents | Attachment | No | Anything else relevant | As specified |

ℹ️ Legal scans follow the matrix on **04.5**.

## 4. Podcast archive fields

- Fields for a podcast.
- Series level and episode level fields are separated.
- The contract cases and rights declarations are shared and described on **04.5 Contract cases and rights matrix**.

### 4.1. Series identification

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Title of the podcast | Text (255) | Yes | Series level title, shown on the AV Portal as the series name | As specified |
| Description of the podcast | Note | Yes | Applies to all episodes | **Δ** Maximum 500 characters (specification: 300) |

### 4.2. Episode identification

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Season number | Number | No | Integer | **Δ** Required by the validation ("Season and episode number set") |
| Episode number | Number | No | Integer | **Δ** Required by the validation |
| Title of the episode | Text (255) | Yes | The episode specific title | As specified |
| Summary of the episode | Note | Yes | Free text describing the episode contents | Max 255 characters |

### 4.3. Dates

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Recording date | Date | Yes | When the audio was recorded | As specified |
| Production end date | Date | No | When post production finished | As specified |
| Publication start date | Date | Yes | Go live date on the AV Portal | As specified |
| Publication end date | Date | No | If applicable | Optional; not earlier than the start date |

### 4.4. Place and references

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Production place | Text (255) | Yes | City and country where recorded | As specified |
| Links | Note | No | One URL per line | As specified |
| Pertinent tags | Note | No | Comma separated keywords for AV Portal indexing | As specified |

### 4.5. Language

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Language version(s) | MultiChoice | Yes | Languages of the spoken audio | As specified |
| AI voice-over confirmation | Boolean | Yes | If ticked, block submission | As specified |

### 4.6. Production credits

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Producer (contracting authority) | Text (255) | Yes | The EC service that commissioned the production | Producer (DG/Agency), free text |
| Executive producer (contractor or agency) | Text (255) | Yes | External agency or contractor | **Δ** Optional in the app |
| Director | Text (255) | No | Name and function | [confirm] |
| Photographer | Text (255) | No | If still photography was used for the episode visual | [confirm] |
| Other credits | Note | No | Name then function, one per line | Credits, max 255 characters |

### 4.7. Editorial

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Script or shotlist | Note | No | If long, upload as attachment | [confirm whether shown for podcast] |

### 4.8. Contract and rights

The contract case, Case 1 sub type and the rights declarations (recognisable persons, music, pre-existing rights) are shared. See **04.5 Contract cases and rights matrix**.

### 4.9. Files and attachments

| Field | Type | Required | Notes | In app (FINAL240) |
|---|---|---|---|---|
| Master audio file | Library | Yes | Format per AV Library guidelines | Sent via FTP; not a field in the app |
| Series visual (square) | Attachment | Yes | 1400x1400 to 3000x3000 pixels, JPEG or PNG, RGB | **Δ** Required for Season 1, Episode 1 only; JPEG / PNG checked; pixel size is guidance |
| Episode visual (horizontal) | Attachment | Yes | 1280x720 pixels, JPEG or PNG | **Δ** JPEG / PNG checked; size is guidance |
| Script or shotlist file | Attachment | No | PDF or DOCX | As specified |
| Other documents | Attachment | No | Anything else relevant | As specified |

ℹ️ Legal scans follow the matrix on **04.5**. Contract scan naming CONTRACT_<ref>.pdf: not checked by the app (attachment validation by file name is in the backlog).

## 5. Contract cases and rights matrix (shared)

- The contract cases and the rights declarations are the same for video, photo and podcast, so they live here once.
- The three media pages link to this page.

### 5.1. The six contract cases

| Case | Meaning (label in the app) |
|---|---|
| Case 1 | Media produced via a direct or framework service contract |
| Case 2 | Media produced via a direct service contract |
| Case 3 | Media produced within a low value contract |
| Case 4 | Media from a third party with exclusive rights |
| Case 5 | Media from a third party with non-exclusive rights |
| Case 6 | Produced in-house by an official or contractual agent |

The contract case is a required choice on every archive. The cases are mutually exclusive.

### 5.2. Case 1 sub type

Visible only when Case 1 is chosen: **Signed framework contract \*** and **Signed specific contract \*** (both must be confirmed) and **Offer (optional)**.

### 5.3. Contract reference number

Specified as required for Cases 1, 2 and 3. **Δ Not in the app today** (no column). To decide on 03.2: add it, or drop the requirement.

### 5.4. Which document each case needs

**As built:** a document is required when the case needs one, unless the documents travel with the media via FTP ("Documents shared via FTP" option; the Validations tab then shows a reminder).

| Case | Box to tick in the app | Required document | Attachment required in the app |
|---|---|---|---|
| Case 1 | Signed framework contract * | Contract scan(s) | Always (unless FTP) |
| Case 2 | Signed direct contract | Contract scan(s) | When ticked (unless FTP) |
| Case 3 | Signed low value contract | Contract scan(s) | When ticked (unless FTP) |
| Case 4 | Signed assignment of rights | Assignment of rights scan | When ticked (unless FTP) |
| Case 5 | Signed licence agreement | Licence agreement scan | When ticked (unless FTP) |
| Case 6 | Declaration that the photo / video / podcast has been produced in execution of his/her duties | In house production declaration | No: the tick is the declaration |

### 5.5. Rights declarations and the documents they trigger

Each declaration is a Yes or No flag.

| Declaration | Applies to | If Yes | In app (FINAL240) |
|---|---|---|---|
| No third-party rights | Video, photo, podcast | – | Option in Rights & Declarations |
| Recognisable private persons present | Video, photo, podcast | Model release form scans, one per person | "Model releases provided" tick appears; optional row in Validations |
| Music used | Video, podcast | Music licence documents (Annex 7) | "Music licence provided" tick required when music is used |
| Other pre-existing rights | Video, podcast | Pre-existing rights documents (Annex 6) | "Provided" tick appears; optional row in Validations |

### 5.6. Phase one approach to legal documents

- For the first phase the legal documents are an attachments field. The requester is responsible for including everything.
- The system does not validate the content or if they are empty, but it does flag and remind the requester what is expected for the case and flags they selected. **As built:** confirmed; the FTP option is the alternative to attaching.

ℹ️ This is decision OQ-9 on **03.2 Open questions and decisions log**.
