#!/usr/bin/env python3
"""Coverage Request (Belgium) CR-01: end-of-year break 2026 with a FIXED rule (the SuspensionDates list is no longer used).
- Last day to submit: Monday 21/12/2026 (included). No request can be submitted from 22/12/2026 until 03/01/2027 included;
  the form accepts requests again on Monday 04/01/2027.
- The Commission is closed from 24/12/2026 until 03/01/2027 included: no coverage date (start, end or range) in that period.
- The existing notice rule (MinStartDate: 2 days, Friday after 17:00 -> Tuesday) is kept and now also disables Submit.
- Message text given by the business, shown when the form opens (December 2026 to 03/01/2027), when dates are picked
  while the form is closed, and on Submit."""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from payaml import App
SRC, NEW = os.path.join(HERE, 'src'), os.path.join(HERE, 'new')
if os.path.exists(NEW): shutil.rmtree(NEW)
shutil.copytree(SRC, NEW)
app = App(NEW)
_r = app.rule
R = lambda *a: (lambda x: None if x is None else x.replace('\r\n', '\n'))(_r(*a))
FS = 'FormScreen'

LAST, BSTART, BEND, SHOWFROM = 'Date(2026, 12, 21)', 'Date(2026, 12, 24)', 'Date(2027, 1, 3)', 'Date(2026, 12, 1)'
CLOSED = f'(Today() > {LAST} && Today() <= {BEND})'
MSG = ('"The Commission will be closed for the end of the year break from 24/12/2026 until 03/01/2027 included. '
       'As a result, we will not be able to process any Audiovisual requests for coverage submitted during this period. '
       'The last day to submit is by Monday 21 December 2026"')
IN_BREAK = lambda d: f'(!IsBlank({d}) && {d} >= {BSTART} && {d} <= {BEND})'
OVERLAP = f'(!IsBlank(StartDatePicker.SelectedDate) && !IsBlank(EndDatePicker.SelectedDate) && StartDatePicker.SelectedDate <= {BEND} && EndDatePicker.SelectedDate >= {BSTART})'
BREAK_DATE_MSG = '"⚠ The Commission is closed from 24/12/2026 until 03/01/2027 included: no coverage can take place during this period. Please pick a date before 24/12/2026 or from Monday 04/01/2027 onwards."'


def setp(scr, ctl, prop, new, must_contain):
    old = R(scr, ctl, prop)
    assert old is not None and must_contain in old, (scr, ctl, prop, must_contain)
    app.set(scr, ctl, prop, new, expect=_r(scr, ctl, prop))
    return old


# ------------------------------------------------------------------ FormScreen.OnVisible: fixed announcement instead of the list
ov = R(FS, None, 'OnVisible')
i = ov.index('With(\n    {\n        suspension:')
assert ov[i:].rstrip().endswith(');') and 'SuspensionDates' in ov[i:]
app.set(FS, None, 'OnVisible', ov[:i] + f'''// end-of-year break 2026 (fixed rule, the SuspensionDates list is no longer used): last day to submit Monday 21/12/2026
If(
    Today() >= {SHOWFROM} && Today() <= {BEND},
    Notify({MSG}, NotificationType.Warning, 10000)
);
''', expect=_r(FS, None, 'OnVisible'))

# ------------------------------------------------------------------ Start date: notice rule kept, list removed, break checks
st = R(FS, 'StartDatePicker', 'OnChange')
a = st.index('// Force fresh fetch'); b = st.index('// Get current date')
c = st.index('// Block the suspension window')
setp(FS, 'StartDatePicker', 'OnChange', st[:a] + st[b:c] + f'''// end-of-year break 2026 (fixed rule)
If(
    {CLOSED},
    Notify({MSG}, NotificationType.Warning, 10000),
    {IN_BREAK('Self.SelectedDate')},
    Notify({BREAK_DATE_MSG}, NotificationType.Warning, 8000)
)''', 'SuspensionDates')

setp(FS, 'EndDatePicker', 'OnChange', f'''// end-of-year break 2026 (fixed rule, the SuspensionDates list is no longer used)
If(
    // Case 1: end before start
    !IsBlank(StartDatePicker.SelectedDate) && !IsBlank(Self.SelectedDate) && Self.SelectedDate < StartDatePicker.SelectedDate,
    Notify("⚠ The end date cannot be before the start date. Please adjust.", NotificationType.Error, 5000),
    // Case 2: submissions are closed (22/12/2026 to 03/01/2027)
    {CLOSED},
    Notify({MSG}, NotificationType.Warning, 10000),
    // Case 3: the end date, or the whole range, falls in the break (24/12/2026 to 03/01/2027)
    {IN_BREAK('Self.SelectedDate')} || {OVERLAP},
    Notify({BREAK_DATE_MSG}, NotificationType.Warning, 8000)
)''', 'SuspensionDates')

# ------------------------------------------------------------------ CC contacts: no list refresh any more
cc = R(FS, 'CarbonCopyContactComboBox', 'OnChange')
setp(FS, 'CarbonCopyContactComboBox', 'OnChange',
     cc.replace('\n\n// Force fresh fetch from SharePoint, no cached version\nRefresh(SuspensionDates);', '').rstrip(), 'Refresh(SuspensionDates)')

# ------------------------------------------------------------------ tooltips: rules that match the code, fixed break text
TIP_RULES = ('"• Earliest coverage day when the request is submitted on:\n\n'
             'Monday, Tuesday, Wednesday, Thursday -> 2 days after\nFriday before 5 pm -> Sunday\nFriday after 5 pm -> Tuesday (next week)\n'
             'Saturday -> Tuesday (next week)\nSunday -> Tuesday (next week)')
TIP_BREAK = ('\n\n• End-of-year break: the last day to submit is Monday 21/12/2026. No request can be submitted from 22/12/2026 until 03/01/2027, '
             'and no coverage can take place from 24/12/2026 until 03/01/2027 included."')
setp(FS, 'Icon1', 'Tooltip', TIP_RULES + TIP_BREAK, 'SuspensionDates')
setp(FS, 'ErrorMessage20', 'Tooltip', TIP_RULES + '"', 'Thursday -> Monday')

# ------------------------------------------------------------------ Submit button
setp(FS, 'Button3', 'DisplayMode', f'''// disabled: submissions closed (22/12/2026 to 03/01/2027), missing or inverted dates, start date too soon,
// or coverage dates in the end-of-year break (24/12/2026 to 03/01/2027)
If(
    {CLOSED} ||
    IsBlank(StartDatePicker.SelectedDate) ||
    IsBlank(EndDatePicker.SelectedDate) ||
    EndDatePicker.SelectedDate < StartDatePicker.SelectedDate ||
    (!IsBlank(MinStartDate) && StartDatePicker.SelectedDate < MinStartDate) ||
    {OVERLAP},
    DisplayMode.Disabled,
    DisplayMode.Edit
)''', 'SuspensionDates')

os_ = R(FS, 'Button3', 'OnSelect')
head = '// Step 1: Refresh the suspension data from SharePoint\nRefresh(SuspensionDates);\n'
assert os_.startswith(head), os_[:120]
body = os_[len(head):].strip()
assert body.endswith(';')
body = body[:-1].rstrip()   # no trailing ';' before the closing parenthesis of the new If
old_msg = ('"Your request cannot be submitted. The selected dates are no longer valid, possibly due to a recently added suspension period. '
           'Please refresh the app and try again."')
assert body.count(old_msg) == 1
body = body.replace(old_msg, '"Your request cannot be submitted. Please check the dates."')
a = "StartDatePicker.SelectedDate < MinStartDate \n    || 'Start Date Data Card'.Update >= 'End Date Data Card'.Update,"
assert body.count(a) == 1, 'validation line'
body = body.replace(a, "StartDatePicker.SelectedDate < MinStartDate \n    || 'Start Date Data Card'.Update >= 'End Date Data Card'.Update\n    || " + OVERLAP + ',')
app.set(FS, 'Button3', 'OnSelect', f'''// end-of-year break 2026: checked again at the moment of submission (the app may have stayed open past 21/12/2026)
If(
    {CLOSED},
    Notify({MSG}, NotificationType.Error, 10000),
{body}
)''', expect=_r(FS, 'Button3', 'OnSelect'))

# ------------------------------------------------------------------ old popup text (shown only with varShowPopup)
setp(FS, 'Label11', 'Text', MSG, 'Christmas break')
app.save()
print('CR-01 built')
