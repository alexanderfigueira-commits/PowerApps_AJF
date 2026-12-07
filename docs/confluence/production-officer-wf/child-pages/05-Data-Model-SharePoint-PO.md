# Data Model SharePoint - PO

> The SharePoint lists and libraries behind the app. To complete once the fields (04) are agreed.

## 1. Request list: `PO-WF-Requests` [name to confirm]

| Column | Type | Notes |
|---|---|---|
| ID | Auto number | SharePoint ID |
| RequestNumber | Text | Unique number, format [YY-NNNN?] |
| Status | Choice | See 02, section 2.1 |
| Requester | Person | |
| ProductionOfficer | Person | Assigned officer |
| SubmittedOn | Date and time | |
| [ ] | [ ] | [ ] |

## 2. Supporting lists

| List | Purpose |
|---|---|
| `PO-WF-RolesPermissionsList` | Roles per user [confirm] |
| `PO-WF-Messages` | Comments per request [if needed, E2] |

## 3. Libraries

| Library | Purpose |
|---|---|
| [ ] | Attachments / exports |
