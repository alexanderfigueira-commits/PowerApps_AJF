# SuspensionDates – one list for both request forms

The SharePoint list `SuspensionDates` holds the closure periods of the two request forms:

- **Coverage Request** – coverage in Belgium (app version CR-03)
- **Mission Request** – missions outside Belgium (app version MR-08)

Each row applies to **one form**, chosen in the column `FormName`. Each app reads only its own rows. To close or reopen a form, edit the list; the apps do not change.

## 1. Columns

| Column | Type | Required | Meaning |
|---|---|---|---|
| Title | Single line of text | Yes | Name of the break, shown in the messages (e.g. "end of the year break 2026") |
| Active | Yes/No | Yes | Only rows set to Yes are applied |
| **FormName** (new) | **Choice**: `Coverage Request`, `Mission Request` | Yes | The form the row applies to. Type the values exactly as shown |
| **FormClosesAt** (new) | **Date and time, with time** | No | Moment from which no request can be submitted. Empty = 00:00 on StartBlockedDate |
| StartBlockedDate | Date only | Yes | First day of the break |
| EndBlockedDate | Date only | Yes | Last day of the break (included). The form accepts requests again the next day |
| **Message** (new) | Multiple lines of text (plain text) | No | Text shown to users when the form is closed (and as an announcement for the Belgium form). Empty = "Requests are closed for the {Title}. The form opens again on {date}." |

Make sure StartBlockedDate and EndBlockedDate are **Date only**, so that a date is never shown as the day before in another time zone.

## 2. Rows for the end-of-year break 2026

| Field | Coverage Request (Belgium) | Mission Request (outside Belgium) |
|---|---|---|
| Title | end of the year break 2026 | end of the year break 2026 |
| Active | Yes | Yes |
| FormName | Coverage Request | Mission Request |
| FormClosesAt | **22/12/2026 00:00** | **17/12/2026 00:00** (or empty: 00:00 on StartBlockedDate) |
| StartBlockedDate | 24/12/2026 | 17/12/2026 |
| EndBlockedDate | 03/01/2027 | 03/01/2027 |
| Message | The Commission will be closed for the end of the year break from 24/12/2026 until 03/01/2027 included. As a result, we will not be able to process any Audiovisual requests for coverage submitted during this period. The last day to submit is by Monday 21 December 2026 | (empty, or your own text) |

The existing row (17/12/2026 – 03/01/2027) can become the Mission Request row: set FormName (and FormClosesAt if you want a time other than 00:00).

## 3. Behaviour in both apps

- **Form closed** while `FormClosesAt ≤ now` and `today ≤ EndBlockedDate`. When dates are picked, the Message is shown and **Submit is disabled**.
- **Dates during the break** (fixed in each app):
  - **Coverage Request (Belgium):** a coverage start date, end date or period touching StartBlockedDate–EndBlockedDate shows a warning and disables Submit.
  - **Mission Request (outside Belgium):** the same: a mission start date, end date or period touching StartBlockedDate–EndBlockedDate shows a warning and disables Submit. The 5 working days rule also applies.
- **Notice rules** are unchanged: Belgium 2 days (Friday after 5 pm and weekends → Tuesday); outside Belgium 5 working days.
- **On Submit**, the app reads the list again from SharePoint and checks everything again. A period added or changed after the form was opened, or a closing time passed while the app was open, is applied.
- **Belgium form only:** the Message is also shown when the form opens, from 30 days before FormClosesAt until the end of the break.

## 4. Steps to put it in place

1. Add the three new columns to `SuspensionDates` (section 1).
2. Create or update the two rows (section 2).
3. In Power Apps Studio, open each app and run **Data → SuspensionDates → Refresh**. Until then, Studio shows errors on the new columns.
4. Check the App Checker: no formula errors. Publish both apps.
5. Permissions: the Central Deposit team edits the list; requesters only need Read access.

## 5. Quick tests (play each app from the start)

| # | Set the row to | Expected |
|---|---|---|
| 1 | Normal rows (section 2), today 14/12/2026 | Both forms open. Belgium: coverage on 28/12 refused, on 04/01 accepted. Outside Belgium: mission on 28/12 refused (break 17/12 – 03/01), on 04/01 accepted |
| 2 | FormClosesAt = today at a time already passed | That form is closed: Message shown when dates are picked, Submit disabled. **The other form is not affected** |
| 3 | FormName = the other form | The row no longer affects this form |
| 4 | Active = No | No closure |
| 5 | Open the app, then set FormClosesAt to a time already passed, then press Submit | Submit refused with the Message (list read again on Submit) |
