#!/usr/bin/env python3
"""AV Service Mission Request: closure period by SUBMISSION date (Closure-Period-Requirements v2).
- The form closes at FormClosesAt (date and time; fallback: the start of StartBlockedDate) and reopens the day after
  EndBlockedDate, from the active rows of SuspensionDates. No date is written in the app.
- The mission dates are no longer compared with the suspension dates (BR6).
- The 5 working days notice is counted on Monday-Friday (today not counted, the start date counted).
- Every rule is checked again on Submit (BR8)."""
import os, re, shutil, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from payaml import App, _block
from jio import jwrite
SRC, NEW = os.path.join(HERE, 'src'), os.path.join(HERE, 'new')
if os.path.exists(NEW): shutil.rmtree(NEW)
shutil.copytree(SRC, NEW)
app = App(NEW)
_r = app.rule
app.rule = lambda *a: (lambda x: None if x is None else x.replace('\r\n', '\n'))(_r(*a))
FS, SS = 'FormScreen', 'SuspensionScreen'
DATE = '"[$-en-GB]dd/mm/yyyy"'
DAYDATE = '"[$-en-GB]dddd dd/mm/yyyy"'

LOAD = f'''// ---- Closure period (list SuspensionDates): the form is closed by SUBMISSION date, never by mission date ----
// ClosesAt = FormClosesAt (date AND time, e.g. 17/12/2026 08:00), or the start of StartBlockedDate when it is empty; reopens the day after EndBlockedDate
Set(varMinWorkingDays, 5);
ClearCollect(
    colSuspensions,
    AddColumns(
        Filter(SuspensionDates, Active),
        ClosesAt, Coalesce(FormClosesAt, StartBlockedDate),
        ReopenDate, DateAdd(EndBlockedDate, 1, TimeUnit.Days)
    )
);
Set(varClosure, LookUp(colSuspensions, Now() >= ClosesAt && Today() <= EndBlockedDate));
Set(varIsClosed, !IsBlank(varClosure));
// earliest mission start date: the 5th working day after today (Monday to Friday; today not counted)
Set(
    varEarliestStart,
    Last(
        FirstN(
            Filter(ForAll(Sequence(21), DateAdd(Today(), Value, TimeUnit.Days)), Weekday(Value, StartOfWeek.Monday) <= 5),
            varMinWorkingDays
        )
    ).Value
);'''

# ------------------------------------------------------------------ FormScreen.OnVisible
ov = app.rule(FS, None, 'OnVisible')
i = ov.index('        With(\n            {\n                suspension:') if '        With(\n            {\n                suspension:' in ov else ov.index('With(\n    {\n        suspension:')
j = ov.index(');', ov.index('8000', i)) + 2
old_block = ov[i:j]
assert 'suspension.StartBlockedDate' in old_block and ov[j:].strip() == '', (ov[j:][:200])
REMIND = ''   # no reminder: the deadline communicated to the Cabinets (15/12) differs from the technical closing time
app.set(FS, None, 'OnVisible', ov[:i] + LOAD + REMIND + '\n', expect=_r(FS, None, 'OnVisible'))

# ------------------------------------------------------------------ mission date pickers: no suspension check on the mission dates (BR6)
CLOSED_NOTE = (f'Notify(\n        "Requests are closed for the " & varClosure.Title & ". The form opens again on " & Text(varClosure.ReopenDate, {DAYDATE}) & ".",\n'
               '        NotificationType.Warning,\n        10000\n    )')
ON_CHANGE = {
    'StartDatePicker': ('// the closure depends on the submission date (today), never on the mission dates; the notice is 5 working days\nIf(\n'
                        '    varIsClosed,\n    ' + CLOSED_NOTE + ',\n'
                        '    !IsBlank(Self.SelectedDate) && Self.SelectedDate < varEarliestStart,\n'
                        '    Notify(\n        "This date is too soon. Missions need at least " & varMinWorkingDays & " working days notice. The earliest date you can choose today is " &\n'
                        f'        Text(varEarliestStart, {DATE}) & ".",\n        NotificationType.Warning,\n        8000\n    )\n)'),
    'EndDatePicker': '// the closure depends on the submission date (today), never on the mission dates\nIf(\n    varIsClosed,\n    ' + CLOSED_NOTE + '\n)'}
for p in ('StartDatePicker', 'EndDatePicker'):
    t = app.rule(FS, p, 'OnChange')
    assert 'Block the suspension window' in t, p
    app.set(FS, p, 'OnChange', ON_CHANGE[p], expect=_r(FS, p, 'OnChange'))

# ------------------------------------------------------------------ notice message under the start date (BR5, BR9)
t = app.rule(FS, 'ErrorMessage20', 'Text')
assert 'Today()+7' in t
app.set(FS, 'ErrorMessage20', 'Text', f'''Coalesce(
    Parent.Error,
    If(
        !IsBlank(StartDatePicker.SelectedDate) && StartDatePicker.SelectedDate < varEarliestStart,
        "This date is too soon. Missions need at least " & varMinWorkingDays & " working days notice. The earliest date you can choose today is " &
        Text(varEarliestStart, {DATE}) & ". As this is a late request, please send an e-mail to COMM PRODUCTION."
    )
)''', expect=_r(FS, 'ErrorMessage20', 'Text'))

# ------------------------------------------------------------------ Submit button
dm = app.rule(FS, 'Button3', 'DisplayMode')
assert 'SuspensionDates' in dm
app.set(FS, 'Button3', 'DisplayMode', '''// disabled while the form is closed (submission date) or the start date gives less than 5 working days notice
If(
    varIsClosed ||
    IsBlank(StartDatePicker.SelectedDate) ||
    IsBlank(EndDatePicker.SelectedDate) ||
    StartDatePicker.SelectedDate < varEarliestStart ||
    EndDatePicker.SelectedDate < StartDatePicker.SelectedDate,
    DisplayMode.Disabled,
    DisplayMode.Edit
)''', expect=_r(FS, 'Button3', 'DisplayMode'))

os_ = app.rule(FS, 'Button3', 'OnSelect')
assert os_.count('Today()+7') == 5, os_.count('Today()+7')
body = os_.replace('Today()+7', 'varEarliestStart').strip()
RECHECK = f'''// recheck at the moment of submission (BR8): the app may have stayed open past the deadline or past midnight
Set(varClosure, LookUp(colSuspensions, Now() >= ClosesAt && Today() <= EndBlockedDate));
Set(varIsClosed, !IsBlank(varClosure));
Set(
    varEarliestStart,
    Last(
        FirstN(
            Filter(ForAll(Sequence(21), DateAdd(Today(), Value, TimeUnit.Days)), Weekday(Value, StartOfWeek.Monday) <= 5),
            varMinWorkingDays
        )
    ).Value
);
If(
    varIsClosed,
    Notify("Requests are closed until " & Text(varClosure.ReopenDate, {DATE}) & ".", NotificationType.Error),
    {body}
)'''
app.set(FS, 'Button3', 'OnSelect', RECHECK, expect=_r(FS, 'Button3', 'OnSelect'))

# ------------------------------------------------------------------ SuspensionScreen: message from the list, no dates in the app
lbl = [c for c in ('Label4_1', 'Label4') if 'Ascension' in (app.rule(SS, c, 'Text') or '')]
assert len(lbl) == 1, lbl
app.set(SS, lbl[0], 'Text', f'''If(
    IsBlank(varClosure),
    "The online booking form for Mission Coverage Requests is temporarily closed.",
    "Due to the " & varClosure.Title & ", the online booking form for Mission Coverage Requests is closed. " &
    Char(10) & Char(10) &
    "The form opens again on " & Text(varClosure.ReopenDate, {DAYDATE}) & "."
)''', expect=_r(SS, lbl[0], 'Text'))
app.save()

# SuspensionScreen.OnVisible: empty rule in the JSON, absent from the YAML -> write both by hand
SS_OV = LOAD + '\n'
p = app.map[SS]; d = json.load(open(p, encoding='utf-8-sig'))
r = [x for x in d['TopParent']['Rules'] if x['Property'] == 'OnVisible'][0]
assert r['InvariantScript'] == ''
r['InvariantScript'] = SS_OV.replace('\n', '\r\n'); jwrite(d, p)
yf = os.path.join(NEW, 'Src', f'{SS}.pa.yaml')
y = open(yf, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in y else '\n'
anchor = '      LoadingSpinnerColor: =RGBA(56, 96, 178, 1)'
assert y.count(anchor) == 1
block = '      OnVisible: |-' + nl + nl.join('        ' + ('=' if k == 0 else '') + ln if ln else '' for k, ln in enumerate(SS_OV.rstrip('\n').split('\n')))
y = y.replace(anchor, anchor + nl + block)
open(yf, 'w', encoding='utf-8', newline='').write(y)

# App.StartScreen: from the list, no hard-coded dates
SSCR = '''// always the form: the closure is shown by notifications and the disabled Submit button (no dates in the app)
FormScreen'''
p = app.map['App']; d = json.load(open(p, encoding='utf-8-sig'))
r = [x for x in d['TopParent']['Rules'] if x['Property'] == 'StartScreen'][0]
assert 'Date(2026, 5, 07)' in r['InvariantScript']
r['InvariantScript'] = SSCR.replace('\n', '\r\n'); jwrite(d, p)
yf = os.path.join(NEW, 'Src', 'App.pa.yaml')
y = open(yf, encoding='utf-8', newline='').read()
m = re.search(r'    StartScreen: "[^\n]*\n', y); assert m
nl = '\r\n' if '\r\n' in y else '\n'
y = y.replace(m.group(0), '    StartScreen: |-' + nl + nl.join('      ' + ('=' if k == 0 else '') + ln for k, ln in enumerate(SSCR.split('\n'))) + nl)
open(yf, 'w', encoding='utf-8', newline='').write(y)
print('closure build done')

# ------------------------------------------------------------------ MR-05: the 5 working days rule does not depend on OnVisible
# (Studio Play on the screen, or an OnVisible in error because a list column is missing, left varEarliestStart blank)
app2 = App(NEW)
EARLIEST = ('Coalesce(varEarliestStart, Last(FirstN(Filter(ForAll(Sequence(21), DateAdd(Today(), Value, TimeUnit.Days)), '
            'Weekday(Value, StartOfWeek.Monday) <= 5), 5)).Value)')
for ctl, prop in (('StartDatePicker', 'OnChange'), ('ErrorMessage20', 'Text'), ('Button3', 'DisplayMode')):
    old = app2.rule(FS, ctl, prop)
    assert 'varEarliestStart' in old, (ctl, prop)
    new = old.replace('varEarliestStart', EARLIEST).replace('" & varMinWorkingDays & "', '" & Coalesce(varMinWorkingDays, 5) & "')
    new = new.replace('varIsClosed ||', 'Coalesce(varIsClosed, false) ||')
    app2.set(FS, ctl, prop, new, expect=old)
app2.save()
print('MR-05 robust earliest date done')
