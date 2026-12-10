# Central Deposit coverage request form: closure period by submission date

**What this file is for.** This is a self contained change request for the Power Apps canvas app that Cabinets use to submit coverage (mission) requests. Give it to Copilot, the Canvas Authoring session or any AI conversion tool along with the app. It explains what is wrong today, the new business rules, how to adapt the existing SharePoint list, the exact formula for each control, the messages users see and the tests that prove it works.

**Status:** Ready to build. A few business questions are still open (section 9), but each has a default already built into the design, so the build does not need to wait.

**Date written:** 10/12/2026 (version 2: reuses the existing `SuspensionDates` list)

---

## 1. Context

The app has a temporary closure mechanism (suspension period) that stops Cabinets from creating coverage requests around holidays. It reads the SharePoint list `SuspensionDates`, which today has one row:

| Active | StartBlockedDate | EndBlockedDate | Reason |
|---|---|---|---|
| Yes | 17/12/2026 | 03/01/2027 | 2026 - End-of-year break |

The app currently refuses any request whose **mission date** falls between StartBlockedDate and EndBlockedDate.

A Cabinet reported that they could not submit a request on 10/12/2026 for a mission on 17/12/2026. The client confirmed that this request is valid and must go through:

> Actually if they introduce now a request for 17/12, we can still organise it. The Cabinets can introduce the requests until 15/12 included according to the 5 working days rule, after this date we can no longer accept requests because of the Christmas break. We gave this deadline in order to be able to organise, before the break, coverage for the missions starting on the week of 04/01.

**Root cause.** The rule is about the **submission date**, not the mission date. Cabinets can keep submitting until the last submission date (15/12/2026 included), as long as they give the normal 5 working days notice. From the next day the form closes for everyone until it reopens after the break.

**Extra requirement.** No dates may be hard coded in the app. Everything comes from the `SuspensionDates` list, so next year someone adds a row and nobody touches the app.

---

## 2. Scope

**In scope**

- Add one column to the existing `SuspensionDates` list.
- Replace the current mission date check with a submission date check.
- Keep (and make robust) the 5 working days notice rule on the mission start date.
- Show clear messages explaining why the form is closed or why a date is not allowed.
- Recheck all rules at the moment of submission.

**Out of scope**

- Changing the request fields, approval flow or notifications.
- Public holidays in the working days count (an optional extension is ready in section 6.6, pending question Q3).

---

## 3. How the list is reinterpreted

The list stays. It gets one new column and the existing columns get a clearer meaning.

| Column | Today's meaning | New meaning |
|---|---|---|
| Active | Row is used | Same. Only rows with Active = Yes count. |
| **LastSubmissionDate** (new) | n/a | Last day Cabinets can submit a request (included). From the next day the form is closed. |
| StartBlockedDate | First mission date refused | First day of the break. Used for information, and as a fallback deadline if LastSubmissionDate is empty (the day before StartBlockedDate). **It no longer blocks mission dates.** |
| EndBlockedDate | Last mission date refused | Last day of the break. The form stays closed up to and including this day and **reopens the day after**. |
| Reason | Label | Same. Shown to users in the closure message. |

With the current row this gives:

- Form open until **Tue 15/12/2026** included.
- Form closed from **Wed 16/12/2026** to **Sun 03/01/2027**.
- Form reopens **Mon 04/01/2027**, which matches the client's "missions starting on the week of 04/01".

---

## 4. Business rules

| ID | Rule |
|----|------|
| BR1 | The form is **closed** when today is after the last submission date and on or before EndBlockedDate, for any active row. |
| BR2 | The last submission date is LastSubmissionDate. If it is empty, it is the day before StartBlockedDate. |
| BR3 | The form reopens on the day after EndBlockedDate. |
| BR4 | While the form is closed, nobody can submit a request, whatever the mission date. |
| BR5 | While the form is open, a request is accepted only if the mission start date is at least **5 working days** after today. Working days are Monday to Friday. Today does not count; the mission start date does count. |
| BR6 | The closure check depends only on the submission date (today). The mission date is never compared with the suspension dates (see Q2). |
| BR7 | If no active row covers today, the form behaves normally. |
| BR8 | All rules are checked again when the user presses Submit, so a user who opened the app before the deadline cannot submit after it. |
| BR9 | If the mission start date is empty or in the past, the form must not error; it just cannot be submitted. |

### Worked examples

| Submitted on | Mission start | Working days counted | Result | Why |
|---|---|---|---|---|
| Thu 10/12/2026 | Thu 17/12/2026 | 11, 14, 15, 16, 17 = 5 | **Allowed** | Before the deadline and 5 working days met. This is the case the client reported. |
| Thu 10/12/2026 | Wed 16/12/2026 | 11, 14, 15, 16 = 4 | Blocked | Less than 5 working days. |
| Fri 11/12/2026 | Fri 18/12/2026 | 14, 15, 16, 17, 18 = 5 | **Allowed** | Weekend days are skipped. |
| Tue 15/12/2026 | Tue 22/12/2026 | 16, 17, 18, 21, 22 = 5 | **Allowed** | The last submission day is still open, and the mission falls in the break, which is fine (Q2). |
| Wed 16/12/2026 | Any date | n/a | Blocked | Form closed. |
| Sun 03/01/2027 | Any date | n/a | Blocked | Last day of the break, still closed. |
| Mon 04/01/2027 | Mon 11/01/2027 | 5, 6, 7, 8, 11 = 5 | **Allowed** | Form open again, normal rule applies. |

---

## 5. Changes to make

### 5.1 SharePoint list `SuspensionDates`

1. Add a column **LastSubmissionDate**, type **Date and time**, format **Date only**, not required (the app falls back to the day before StartBlockedDate if empty).
2. Check that StartBlockedDate and EndBlockedDate are also **Date only**. If they are Date and Time, a date saved as midnight can show up as the day before for some users.
3. Update the existing row:

| Active | StartBlockedDate | EndBlockedDate | LastSubmissionDate | Reason |
|---|---|---|---|---|
| Yes | 17/12/2026 (keep) | 03/01/2027 (keep) | **15/12/2026** | 2026 - End-of-year break |

4. Refresh the `SuspensionDates` data source in the app so the new column appears.

**Ownership.** The Central Deposit business team maintains the list (to confirm, Q4). Only they need edit rights. Cabinets only need read access.

### 5.2 What to remove from the app

Find and remove the current logic that compares the **mission date** with StartBlockedDate and EndBlockedDate. It may be in the Submit button's `DisplayMode` or `OnSelect`, the mission date picker's properties (`IsValid`, `BorderColor`, `DateTimeZone`), a validation label, `App.OnStart`, a screen's `OnVisible` or a variable or collection. Remove any hard coded closure dates too. Keep the existing 5 working days logic only if it matches section 6.3; otherwise replace it.

---

## 6. Implementation

Control names are placeholders. Map them to the real names in the app:

| Placeholder | Meaning |
|---|---|
| `scrRequest` | Screen with the coverage request form |
| `frmRequest` | The edit form |
| `dpMissionStart` | Date picker for the mission start date |
| `btnSubmit` | Submit button |
| `lblClosureMessage` | New label at the top of the form for the closure banner |
| `lblDateMessage` | New label under the mission start date for the notice message |
| `lblWorkingDays` | New hidden label holding the working days count |
| `lblEarliestDate` | New hidden label holding the earliest allowed mission date |

### 6.1 App.Formulas (named formulas)

```powerfx
// Minimum notice in working days. Change here only.
nfMinWorkingDays = 5;
```

If the app does not use named formulas, put `Set(varMinWorkingDays, 5)` in `App.OnStart` and use `varMinWorkingDays` instead of `nfMinWorkingDays` below.

### 6.2 Load the closure state: `scrRequest.OnVisible`

Use the screen's `OnVisible` (not only `App.OnStart`) so it refreshes each time the user opens the form.

```powerfx
// Active suspension rows, with the deadline and reopen date worked out
ClearCollect(
    colSuspensions,
    AddColumns(
        Filter(SuspensionDates, Active = true),
        Deadline, Coalesce(LastSubmissionDate, DateAdd(StartBlockedDate, -1, TimeUnit.Days)),
        ReopenDate, DateAdd(EndBlockedDate, 1, TimeUnit.Days)
    )
);
// The row that closes the form today, if any
Set(
    varClosure,
    LookUp(colSuspensions, Today() > Deadline && Today() <= EndBlockedDate)
);
Set(varIsClosed, !IsBlank(varClosure))
```

Notes:

- Working on a local collection avoids delegation warnings. The list will only ever hold a few rows.
- `Today() > Deadline` keeps the deadline day open. `Today() <= EndBlockedDate` keeps the last day of the break closed, so the form opens on the day after.
- In older Power Fx versions, new column names in `AddColumns` need quotes: `"Deadline"`, `"ReopenDate"`.

### 6.3 Working days count: `lblWorkingDays.Text` (hidden label)

```powerfx
With(
    { start: dpMissionStart.SelectedDate },
    If(
        IsBlank(start) || start <= Today(),
        0,
        CountIf(
            Sequence(DateDiff(Today(), start, TimeUnit.Days)),
            Weekday(DateAdd(Today(), Value, TimeUnit.Days), StartOfWeek.Monday) <= 5
        )
    )
)
```

Why it is written this way:

- `Sequence` errors on a blank, zero or negative count. The `If` returns 0 first, so `Sequence` always gets 1 or more (BR9).
- `Sequence(n)` gives 1, 2 ... n, so today is excluded and the mission start date is included. That matches the client's count (10/12 to 17/12 = 5).
- `StartOfWeek.Monday` gives Monday = 1 to Sunday = 7, so `<= 5` keeps Monday to Friday.

### 6.4 Earliest allowed mission date: `lblEarliestDate.Text` (hidden label)

```powerfx
Text(
    Last(
        FirstN(
            Filter(
                AddColumns(Sequence(21), MissionDay, DateAdd(Today(), Value, TimeUnit.Days)),
                Weekday(MissionDay, StartOfWeek.Monday) <= 5
            ),
            nfMinWorkingDays
        )
    ).MissionDay,
    "dd/mm/yyyy"
)
```

On 10/12/2026 this returns 17/12/2026.

### 6.5 Controls

**`btnSubmit.DisplayMode`**

```powerfx
If(
    varIsClosed || Value(lblWorkingDays.Text) < nfMinWorkingDays,
    DisplayMode.Disabled,
    DisplayMode.Edit
)
```

**`btnSubmit.OnSelect`** (recheck at submit time, BR8)

```powerfx
Set(
    varClosure,
    LookUp(colSuspensions, Today() > Deadline && Today() <= EndBlockedDate)
);
Set(varIsClosed, !IsBlank(varClosure));
If(
    varIsClosed,
    Notify(
        "Requests are closed until " & Text(varClosure.ReopenDate, "dd/mm/yyyy") & ".",
        NotificationType.Error
    ),
    Value(lblWorkingDays.Text) < nfMinWorkingDays,
    Notify(
        "Missions must be requested at least " & nfMinWorkingDays &
        " working days in advance. The earliest date you can choose today is " &
        lblEarliestDate.Text & ".",
        NotificationType.Error
    ),
    SubmitForm(frmRequest)
)
```

If the current `OnSelect` does more than `SubmitForm` (for example `Patch` or a flow call), keep that logic and put it in place of `SubmitForm(frmRequest)` in the last branch.

**`lblClosureMessage`**

- `Visible`: `varIsClosed`
- `Text`:

```powerfx
"Requests are closed for the " & varClosure.Reason &
". The last day to submit was " & Text(varClosure.Deadline, "dd/mm/yyyy") &
". The form opens again on " & Text(varClosure.ReopenDate, "dd/mm/yyyy") & "."
```

- Style it as a warning banner (light red fill, dark red text) above the form.

**`lblDateMessage`**

- `Visible`: `!varIsClosed && !IsBlank(dpMissionStart.SelectedDate) && Value(lblWorkingDays.Text) < nfMinWorkingDays`
- `Text`:

```powerfx
"This date is too soon. Missions need at least " & nfMinWorkingDays &
" working days notice. The earliest date you can choose today is " & lblEarliestDate.Text & "."
```

**Recommended: upcoming deadline reminder.** Add to `scrRequest.OnVisible`:

```powerfx
Set(
    varNextClosure,
    LookUp(colSuspensions, Deadline >= Today() && Deadline <= DateAdd(Today(), 14, TimeUnit.Days))
)
```

New label, `Visible`: `!IsBlank(varNextClosure)`, `Text`:

```powerfx
"Reminder: the last day to submit requests before the " & varNextClosure.Reason &
" is " & Text(varNextClosure.Deadline, "dd/mm/yyyy") & "."
```

### 6.6 Optional extension: skip public holidays (only if Q3 = yes)

Create a list `PublicHolidays` with a Date only column `HolidayDate`, add it as a data source, then in `scrRequest.OnVisible`:

```powerfx
ClearCollect(colHolidays, ShowColumns(PublicHolidays, HolidayDate))
```

Replace the formula in 6.3 with:

```powerfx
With(
    { start: dpMissionStart.SelectedDate },
    If(
        IsBlank(start) || start <= Today(),
        0,
        CountIf(
            AddColumns(
                Sequence(DateDiff(Today(), start, TimeUnit.Days)),
                MissionDay, DateAdd(Today(), Value, TimeUnit.Days)
            ),
            Weekday(MissionDay, StartOfWeek.Monday) <= 5 &&
            !(MissionDay in colHolidays.HolidayDate)
        )
    )
)
```

Add the same holiday filter in 6.4.

---

## 7. User messages

| Situation | Where | Text |
|---|---|---|
| Form closed | Banner at top | Requests are closed for the {Reason}. The last day to submit was {Deadline}. The form opens again on {ReopenDate}. |
| Date too soon | Under mission date | This date is too soon. Missions need at least 5 working days notice. The earliest date you can choose today is {date}. |
| Closed at submit time | Error notification | Requests are closed until {ReopenDate}. |
| Too soon at submit time | Error notification | Missions must be requested at least 5 working days in advance. The earliest date you can choose today is {date}. |
| Deadline coming | Info label | Reminder: the last day to submit requests before the {Reason} is {Deadline}. |

With the current row the banner reads: *Requests are closed for the 2026 - End-of-year break. The last day to submit was 15/12/2026. The form opens again on 04/01/2027.*

---

## 8. Acceptance tests

To test on other dates, temporarily replace `Today()` with `Coalesce(varTestToday, Today())` and set `varTestToday` from a hidden test control, or change the dates in a test row of `SuspensionDates`. Remove any test hook before publishing.

| # | Setup | Action | Expected |
|---|---|---|---|
| T1 | Today 10/12/2026, current row with LastSubmissionDate 15/12/2026 | Choose mission start 17/12/2026 | No message, Submit enabled, request saved |
| T2 | Today 10/12/2026 | Choose 16/12/2026 | Date message shows earliest date 17/12/2026, Submit disabled |
| T3 | Today 11/12/2026 | Choose 18/12/2026 | Submit enabled (weekend skipped) |
| T4 | Today 15/12/2026 | Choose 22/12/2026 | Submit enabled (deadline day open, mission in break allowed) |
| T5 | Today 16/12/2026 | Open form | Banner shows, Submit disabled for any date |
| T6 | Today 03/01/2027 | Open form | Banner still shows |
| T7 | Today 04/01/2027 | Choose 11/01/2027 | No banner, Submit enabled |
| T8 | Clear LastSubmissionDate on the row, today 16/12/2026 | Open form | Form open (fallback deadline is 16/12). Closed from 17/12. |
| T9 | Set Active = No, today 16/12/2026 | Open form | No banner, normal 5 working days rule |
| T10 | Any day | Leave mission date empty, or pick a past date or today | Submit disabled, no error icons or formula errors |
| T11 | Open the app on 15/12, leave it open past midnight | Press Submit on 16/12 | Error notification, nothing saved |
| T12 | Add a row for Easter 2027 with future dates | Open form today | No effect today; works on its own dates without any app change |

---

## 9. Open questions for the client

| ID | Question | Why it matters | Default if no answer |
|---|---|---|---|
| Q1 | Is 04/01/2027 the right reopen date (the day after EndBlockedDate)? | Decides when the form opens again. | Yes, it matches "missions starting on the week of 04/01". If they want it earlier, change EndBlockedDate. |
| Q2 | Before 15/12, can Cabinets request missions that fall **during** the break (17/12 to 03/01)? | The old app refused these. The client's email suggests they are fine ("we can still organise it"). | Allowed. If the answer is no, add a Yes/No column `BlockMissionDates` to the list and, when it is Yes, also refuse mission start dates between StartBlockedDate and EndBlockedDate. |
| Q3 | Should public holidays count as non working days in the 5 day rule? | Changes which dates are allowed near holidays. | No, Monday to Friday only. Extension ready in 6.6. |
| Q4 | Who maintains the `SuspensionDates` list? | Ownership and permissions. | The Central Deposit business team. |
| Q5 | Does the closure also block editing or cancelling existing requests? | Current scope covers new submissions only. | Only new submissions are blocked. |

---

## 10. Notes and risks

- **Today() uses the user's device date and time zone.** A device with a wrong clock or a different time zone can open or close the form a few hours off. If that matters, add the same check server side (in the Power Automate flow, if there is one).
- **The button is a front end control.** Anyone who submits through another channel (for example directly in the SharePoint list) bypasses it. Restrict list permissions accordingly.
- **Timing.** The new column and the updated row must be in place before the published app is used, otherwise the fallback closes the form on 17/12 instead of 16/12. Ideally publish before 15/12.
- **Communication.** Tell Cabinets about the 15/12 deadline now. The reminder label in 6.5 helps with that.
