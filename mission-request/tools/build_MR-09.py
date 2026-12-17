#!/usr/bin/env python3
"""Mission Request (outside Belgium) MR-09, on MR-07: the closure message is visible without changing a date.
- When the form opens while it is closed, the message (Message column, or the default text) is shown as a notification.
- While closed, the same message stays under the start date (where the notice message is shown), so the disabled Submit
  button is always explained."""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from payaml import App
SRC, NEW = os.path.join(HERE, 'new7'), os.path.join(HERE, 'new9')
if os.path.exists(NEW): shutil.rmtree(NEW)
shutil.copytree(SRC, NEW)
app = App(NEW)
_r = app.rule
R = lambda *a: (lambda x: None if x is None else x.replace('\r\n', '\n'))(_r(*a))
FS = 'FormScreen'
ov = R(FS, None, 'OnVisible')
app.set(FS, None, 'OnVisible', ov.rstrip() + '''
// closed now: explain it as soon as the form opens (the dates are pre-filled, so no date change may follow)
If(varIsClosed, Notify(varClosure.Msg, NotificationType.Warning, 15000));
''', expect=_r(FS, None, 'OnVisible'))
t = R(FS, 'ErrorMessage20', 'Text')
assert t.startswith('Coalesce(\n    Parent.Error,')
app.set(FS, 'ErrorMessage20', 'Text', '// while the form is closed, the closure message stays visible here\nIf(\n    Coalesce(varIsClosed, false),\n    varClosure.Msg,\n' +
        '\n'.join('    ' + l for l in t.split('\n')) + '\n)', expect=_r(FS, 'ErrorMessage20', 'Text'))
app.save()
print('MR-09 built')
