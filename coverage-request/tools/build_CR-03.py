#!/usr/bin/env python3
"""Coverage Request (Belgium) CR-03 (CR-02 without the BlockServiceDates column; the Belgium form always refuses coverage
dates inside StartBlockedDate..EndBlockedDate): closure periods from the SharePoint list SuspensionDates, one row per form.
List columns used (new ones marked *):
  Active (Yes/No), Title (name of the break), *FormName (Choice: "Coverage Request" / "Mission Request"),
  *FormClosesAt (Date and time: submissions refused from this moment; empty = 00:00 on StartBlockedDate),
  StartBlockedDate / EndBlockedDate (Date only: the break; the form opens again the day after EndBlockedDate),
  *BlockServiceDates (Yes/No: coverage dates inside the break are refused), *Message (multiple lines: text shown to users).
This app reads only the rows with FormName = "Coverage Request". Built on the original app (not on CR-01)."""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from payaml import App
SRC, NEW = os.path.join(HERE, 'src'), os.path.join(HERE, 'new3')
if os.path.exists(NEW): shutil.rmtree(NEW)
shutil.copytree(SRC, NEW)
app = App(NEW)
_r = app.rule
R = lambda *a: (lambda x: None if x is None else x.replace('\r\n', '\n'))(_r(*a))
FS = 'FormScreen'
FORM = '"Coverage Request"'
D, DD, DT = '"[$-en-GB]dd/mm/yyyy"', '"[$-en-GB]dddd dd/mm/yyyy"', '"[$-en-GB]dd/mm/yyyy hh:mm"'

LOAD = f'''// ---- Closure periods: list SuspensionDates, rows of this form only (FormName = {FORM}) ----
ClearCollect(
    colBreaks,
    AddColumns(
        Filter(SuspensionDates, Active && FormName.Value = {FORM}),
        ClosesAt, Coalesce(FormClosesAt, StartBlockedDate),
        ReopenDate, DateAdd(EndBlockedDate, 1, TimeUnit.Days),
        Msg, Coalesce(Message, "Requests are closed for the " & Title & ". The form opens again on " & Text(DateAdd(EndBlockedDate, 1, TimeUnit.Days), {DD}) & ".")
    )
);
// closed now: from FormClosesAt until EndBlockedDate included
Set(varClosure, LookUp(colBreaks, Now() >= ClosesAt && Today() <= EndBlockedDate));
Set(varIsClosed, !IsBlank(varClosure));'''
OVERLAP_ROW = ('LookUp(colBreaks, StartDatePicker.SelectedDate <= EndBlockedDate && '
               'EndDatePicker.SelectedDate >= StartBlockedDate)')
DATE_ROW = lambda d: f'LookUp(colBreaks, {d} >= StartBlockedDate && {d} <= EndBlockedDate)'
BREAK_NOTE = lambda b: (f'"⚠ No coverage can take place during the " & {b}.Title & " (" & Text({b}.StartBlockedDate, {D}) & " to " & '
                        f'Text({b}.EndBlockedDate, {D}) & " included). Please pick a date before " & Text({b}.StartBlockedDate, {D}) & '
                        f'" or from " & Text({b}.ReopenDate, {DD}) & " onwards."')


def setp(scr, ctl, prop, new, must):
    old = R(scr, ctl, prop)
    assert old is not None and must in old, (scr, ctl, prop, must)
    app.set(scr, ctl, prop, new, expect=_r(scr, ctl, prop))


# ------------------------------------------------------------------ OnVisible: load this form's rows; announce the next break
ov = R(FS, None, 'OnVisible')
i = ov.index('With(\n    {\n        suspension:')
app.set(FS, None, 'OnVisible', ov[:i] + LOAD + f'''
// announcement: the message of a break that closes within 30 days, or of the break in progress
Set(varNextBreak, First(Sort(Filter(colBreaks, EndBlockedDate >= Today() && DateAdd(ClosesAt, -30, TimeUnit.Days) <= Now()), ClosesAt)));
If(!IsBlank(varNextBreak), Notify(varNextBreak.Msg, NotificationType.Warning, 10000));
''', expect=_r(FS, None, 'OnVisible'))

# ------------------------------------------------------------------ start date
st = R(FS, 'StartDatePicker', 'OnChange')
a, b, c = st.index('// Force fresh fetch'), st.index('// Get current date'), st.index('// Block the suspension window')
setp(FS, 'StartDatePicker', 'OnChange', st[:a] + st[b:c] + f'''// closure periods (list SuspensionDates, this form's rows)
With(
    {{brk: {DATE_ROW('Self.SelectedDate')}}},
    If(
        Coalesce(varIsClosed, false),
        Notify(varClosure.Msg, NotificationType.Warning, 10000),
        !IsBlank(Self.SelectedDate) && !IsBlank(brk),
        Notify({BREAK_NOTE('brk')}, NotificationType.Warning, 8000)
    )
)''', 'SuspensionDates')

# ------------------------------------------------------------------ end date
setp(FS, 'EndDatePicker', 'OnChange', f'''// closure periods (list SuspensionDates, this form's rows)
With(
    {{brk: Coalesce({DATE_ROW('Self.SelectedDate')}, {OVERLAP_ROW})}},
    If(
        !IsBlank(StartDatePicker.SelectedDate) && !IsBlank(Self.SelectedDate) && Self.SelectedDate < StartDatePicker.SelectedDate,
        Notify("⚠ The end date cannot be before the start date. Please adjust.", NotificationType.Error, 5000),
        Coalesce(varIsClosed, false),
        Notify(varClosure.Msg, NotificationType.Warning, 10000),
        !IsBlank(Self.SelectedDate) && !IsBlank(brk),
        Notify({BREAK_NOTE('brk')}, NotificationType.Warning, 8000)
    )
)''', 'SuspensionDates')

cc = R(FS, 'CarbonCopyContactComboBox', 'OnChange')
setp(FS, 'CarbonCopyContactComboBox', 'OnChange',
     cc.replace('\n\n// Force fresh fetch from SharePoint, no cached version\nRefresh(SuspensionDates);', '').rstrip(), 'Refresh(SuspensionDates)')

# ------------------------------------------------------------------ tooltips
TIP_RULES = ('"• Earliest coverage day when the request is submitted on:\n\n'
             'Monday, Tuesday, Wednesday, Thursday -> 2 days after\nFriday before 5 pm -> Sunday\nFriday after 5 pm -> Tuesday (next week)\n'
             'Saturday -> Tuesday (next week)\nSunday -> Tuesday (next week)"')
setp(FS, 'Icon1', 'Tooltip', TIP_RULES + f''' &
If(
    CountRows(Filter(colBreaks, EndBlockedDate >= Today())) = 0,
    "",
    Char(10) & Char(10) & Concat(
        Sort(Filter(colBreaks, EndBlockedDate >= Today()), ClosesAt),
        "• " & Title & ": no request can be submitted from " & Text(ClosesAt, {DT}) & " until " & Text(EndBlockedDate, {D}) &
        "; no coverage from " & Text(StartBlockedDate, {D}) & " to " & Text(EndBlockedDate, {D}) & ".",
        Char(10)
    )
)''', 'SuspensionDates')
setp(FS, 'ErrorMessage20', 'Tooltip', TIP_RULES, 'Thursday -> Monday')

# ------------------------------------------------------------------ Submit button
setp(FS, 'Button3', 'DisplayMode', f'''// disabled: form closed, missing or inverted dates, start date too soon, coverage dates in a blocked break
If(
    Coalesce(varIsClosed, false) ||
    IsBlank(StartDatePicker.SelectedDate) ||
    IsBlank(EndDatePicker.SelectedDate) ||
    EndDatePicker.SelectedDate < StartDatePicker.SelectedDate ||
    (!IsBlank(MinStartDate) && StartDatePicker.SelectedDate < MinStartDate) ||
    !IsBlank({OVERLAP_ROW}),
    DisplayMode.Disabled,
    DisplayMode.Edit
)''', 'SuspensionDates')

os_ = R(FS, 'Button3', 'OnSelect')
head = '// Step 1: Refresh the suspension data from SharePoint\nRefresh(SuspensionDates);\n'
assert os_.startswith(head)
body = os_[len(head):].strip()
assert body.endswith(';')
body = body[:-1].rstrip()
old_msg = ('"Your request cannot be submitted. The selected dates are no longer valid, possibly due to a recently added suspension period. '
           'Please refresh the app and try again."')
assert body.count(old_msg) == 1
body = body.replace(old_msg, '"Your request cannot be submitted. Please check the dates."')
app.set(FS, 'Button3', 'OnSelect', f'''// read the list again at the moment of submission: a period added or changed meanwhile, or the app left open past the closing time
Refresh(SuspensionDates);
{LOAD}
With(
    {{brk: {OVERLAP_ROW}}},
    If(
        varIsClosed,
        Notify(varClosure.Msg, NotificationType.Error, 10000),
        !IsBlank(brk),
        Notify({BREAK_NOTE('brk')}, NotificationType.Error, 10000),
{body}
    )
)''', expect=_r(FS, 'Button3', 'OnSelect'))

setp(FS, 'Label11', 'Text', 'Coalesce(varClosure.Msg, varNextBreak.Msg, "")', 'Christmas break')
app.save()
print('CR-03 built')
