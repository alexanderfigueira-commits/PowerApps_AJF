#!/usr/bin/env python3
"""Mission Request (outside Belgium) MR-08 (MR-06 without the BlockServiceDates column: mission dates inside
StartBlockedDate..EndBlockedDate are always refused, like the Belgium form), on MR-05: the same SuspensionDates list is shared with the Coverage Request
(Belgium) form, one row per form.
- Reads only the rows with FormName = "Mission Request".
- The message shown is the Message column (default text when empty).
- BlockServiceDates = Yes also refuses mission dates inside StartBlockedDate..EndBlockedDate (No for this form today:
  missions can be on any date).
- On Submit the list is read again from SharePoint before the checks."""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from payaml import App
SRC, NEW = os.path.join(HERE, 'new'), os.path.join(HERE, 'new8')     # 'new' = MR-05 tree (build_MR-05_closure.py)
if os.path.exists(NEW): shutil.rmtree(NEW)
shutil.copytree(SRC, NEW)
app = App(NEW)
_r = app.rule
R = lambda *a: (lambda x: None if x is None else x.replace('\r\n', '\n'))(_r(*a))
FS, SS = 'FormScreen', 'SuspensionScreen'
FORM = '"Mission Request"'
D, DD = '"[$-en-GB]dd/mm/yyyy"', '"[$-en-GB]dddd dd/mm/yyyy"'


def rep(scr, ctl, prop, pairs):
    t = R(scr, ctl, prop); n = t
    for a, b in pairs:
        assert n.count(a) >= 1, (scr, ctl, prop, a[:70]); n = n.replace(a, b)
    app.set(scr, ctl, prop, n, expect=_r(scr, ctl, prop))


FILTER_OLD = 'Filter(SuspensionDates, Active),'
FILTER_NEW = f'Filter(SuspensionDates, Active && FormName.Value = {FORM}),'
REOPEN_OLD = '        ReopenDate, DateAdd(EndBlockedDate, 1, TimeUnit.Days)\n'
REOPEN_NEW = ('        ReopenDate, DateAdd(EndBlockedDate, 1, TimeUnit.Days),\n'
              f'        Msg, Coalesce(Message, "Requests are closed for the " & Title & ". The form opens again on " & '
              f'Text(DateAdd(EndBlockedDate, 1, TimeUnit.Days), {DD}) & ".")\n')
HEAD_OLD = '// ---- Closure period (list SuspensionDates)'
HEAD_NEW = f'// ---- Closure periods (list SuspensionDates, shared with the Belgium form: rows of this form only, FormName = {FORM})'
for scr in (FS, SS):
    rep(scr, None, 'OnVisible', [(FILTER_OLD, FILTER_NEW), (REOPEN_OLD, REOPEN_NEW), (HEAD_OLD, HEAD_NEW)])

CLOSED_OLD = ('"Requests are closed for the " & varClosure.Title & ". The form opens again on " & '
              f'Text(varClosure.ReopenDate, {DD}) & "."')
DATE_ROW = lambda d: f'LookUp(colSuspensions, {d} >= StartBlockedDate && {d} <= EndBlockedDate)'
OVERLAP = ('LookUp(colSuspensions, StartDatePicker.SelectedDate <= EndBlockedDate && '
           'EndDatePicker.SelectedDate >= StartBlockedDate)')
BREAK_NOTE = lambda b: (f'"⚠ No mission can take place during the " & {b}.Title & " (" & Text({b}.StartBlockedDate, {D}) & " to " & '
                        f'Text({b}.EndBlockedDate, {D}) & " included). Please pick another date."')

# start date: closure message from the list; optional block of the mission dates
st = R(FS, 'StartDatePicker', 'OnChange')
i = st.index('    !IsBlank(Self.SelectedDate) && Self.SelectedDate < ')
rep(FS, 'StartDatePicker', 'OnChange', [(CLOSED_OLD, 'varClosure.Msg'),
    (st[i:i + len('    !IsBlank(Self.SelectedDate)')],
     f'    !IsBlank(Self.SelectedDate) && !IsBlank({DATE_ROW("Self.SelectedDate")}),\n'
     f'    Notify({BREAK_NOTE(DATE_ROW("Self.SelectedDate"))}, NotificationType.Warning, 8000),\n    !IsBlank(Self.SelectedDate)')])
rep(FS, 'EndDatePicker', 'OnChange', [(CLOSED_OLD, 'varClosure.Msg'),
    ('        10000\n    )\n)', f'        10000\n    ),\n    !IsBlank(Self.SelectedDate) && !IsBlank({OVERLAP}),\n'
                               f'    Notify({BREAK_NOTE(OVERLAP)}, NotificationType.Warning, 8000)\n)')])

rep(FS, 'Button3', 'DisplayMode', [('    EndDatePicker.SelectedDate < StartDatePicker.SelectedDate,\n',
                                    f'    EndDatePicker.SelectedDate < StartDatePicker.SelectedDate ||\n    !IsBlank({OVERLAP}),\n')])

# submit: read the list again from SharePoint, then the checks
ov = R(FS, None, 'OnVisible')
a = ov.index('ClearCollect(\n    colSuspensions'); b = ov.index(');', ov.index('Msg, Coalesce', a)) + 2
RELOAD = 'Refresh(SuspensionDates);\n' + ov[a:b] + '\n'
rep(FS, 'Button3', 'OnSelect', [
    ('Set(varClosure, LookUp(colSuspensions, Now() >= ClosesAt', RELOAD + 'Set(varClosure, LookUp(colSuspensions, Now() >= ClosesAt'),
    (f'Notify("Requests are closed until " & Text(varClosure.ReopenDate, {D}) & ".", NotificationType.Error),',
     f'Notify(varClosure.Msg, NotificationType.Error, 10000),\n    !IsBlank({OVERLAP}),\n    Notify({BREAK_NOTE(OVERLAP)}, NotificationType.Error, 10000),'),
    ('            varMinWorkingDays\n', '            Coalesce(varMinWorkingDays, 5)\n')])
rep(SS, 'Label4_1', 'Text', [('IsBlank(varClosure),', 'IsBlank(varClosure),')])   # unchanged: screen not used since MR-03
app.save()
print('MR-08 built')
