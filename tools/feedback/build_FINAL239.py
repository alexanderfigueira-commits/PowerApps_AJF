#!/usr/bin/env python3
"""FINAL239 on FINAL238 - Bernardo's test feedback, second part.
1. Dates never ambiguous (T23): the 8 date pickers of the media file (Info and Metadata tabs) show the date with the month name
   (DatePickerFormat.LongAbbreviated, e.g. "Tue, Nov 24, 2026" in English); in reading mode the picker gives way to a label
   "24 Nov 2026". The Request Management and Export filters keep the short format (they are too narrow for the long one).
2. New messages flagged (T17, T19): on both dashboards and in Request Management the notes icon turns red (bold) when the request
   has messages from the other side that nobody has read yet (the read receipts already stored on AV-CD-Notes), and its tooltip
   starts with "N new message(s)". In the Message Center the messages that were unread when it opened (or that arrive while it is
   open) carry a red NEW tag.
3. Producer (DG/Agency) for Video and Podcast is a free-text box (T53, T54), saved in the text column ContractingAuthority (the
   one the Photo producer already uses); media files saved before keep showing their producer (the old person column) until the
   text is changed. Print sheets and validations read the text."""
import datetime, json, os, re, shutil
from payaml import App
from hp_common import Builder
SRC, NEW = 'newV100', 'newV101'
if os.path.exists(NEW): shutil.rmtree(NEW)
shutil.copytree(SRC, NEW)
import hp_common; hp_common.NEW = NEW
app = App(NEW)
_rule = app.rule
app.rule = lambda *a: (lambda x: None if x is None else x.replace('\r\n', '\n'))(_rule(*a))


def setp(scr, ctl, prop, val, old=None):
    t = app.rule(scr, ctl, prop); assert t is not None, (scr, ctl, prop)
    if old is not None: assert t.strip() == old, (scr, ctl, prop, t)
    if t.strip() != val.strip(): app.set(scr, ctl, prop, val, expect=t)


def rep(scr, ctl, prop, old, new, count=1):
    t = app.rule(scr, ctl, prop); assert t is not None, (scr, ctl, prop)
    assert t.count(old) == count, (scr, ctl, prop, t.count(old), old[:90])
    app.set(scr, ctl, prop, t.replace(old, new), expect=t)


RS, CI, CM, CV, RM = 'RequesDetailScreen', 'ChildInfoScreen', 'ChildMetaScreen', 'ChildValidScreen', 'RequestManagementScreen'
DA, DR = 'Dashboard-Ope-Administrator', 'Dashboard-Ope-Requestor'

# ------------------------------------------------------------------ 1. dates with the month name
for scr, p in ((CI, 'CI_CaptureDate'), (CI, 'CI_ProductionEndDate'), (CI, 'CI_PubStartDate'), (CI, 'CI_PubEndDate'),
               (CM, 'CM_ShootDate'), (CM, 'CM_ProdEnd'), (CM, 'CM_PubStartV'), (CM, 'CM_PubEndV')):
    setp(scr, p, 'Format', 'DatePickerFormat.LongAbbreviated', 'DatePickerFormat.Short')
    vis = app.rule(scr, p, 'Visible').strip()
    setp(scr, p, 'Visible', f'// reading mode: the label {p}_Txt underneath shows the date ("24 Nov 2026")\n({vis}) And Not(varRequestorLocked)')
    setp(scr, f'{p}_Txt', 'Visible', f'// reading mode only: the date with the month name, never ambiguous\n({vis}) And varRequestorLocked')
    setp(scr, f'{p}_Txt', 'Text', f'If(IsBlank({p}.SelectedDate), "Not provided", Text({p}.SelectedDate, "dd mmm yyyy"))')
    setp(scr, f'{p}_Txt', 'Size', '13')

# ------------------------------------------------------------------ 2. new messages flagged
LOAD = ('// the notes, for the new-message flags of the rows (newest first; the flags are counted on this collection)\n'
        "ClearCollect(colNotesAll, Sort('AV-CD-Notes', ID, SortOrder.Descending));\n")
for scr in (DA, DR, RM):
    t = app.rule(scr, None, 'OnVisible')
    app.set(scr, None, 'OnVisible', LOAD + t, expect=t)
UNREAD = ('CountRows(Filter(colNotesAll, (Title = ThisItem.RequestNumber Or ParentRequest = ThisItem.RequestNumber) And IsBlank(ReadOn) '
          'And Lower(Coalesce(AuthorEmail, "")) <> Lower(User().Email) '
          'And AuthorRole.Value = If(varUserRole = "ADMINISTRATOR", "Requestor", "Administrator")))')
RED = 'RGBA(192, 57, 43, 1)'
TIP_PRE = 'With({newN: ' + UNREAD + '}, If(newN > 0, Text(newN) & If(newN = 1, " new message", " new messages") & Char(10) & Char(10), "")) & '
for scr, ctls, is_label in ((DA, ('Label1_1', 'Label1_2', 'Label1_3'), True), (DR, ('DOR_List1RowNotes', 'DOR_List2RowNotes', 'DOR_List3RowNotes'), False),
                            (RM, ('Label1',), True)):
    for c in ctls:
        col = app.rule(scr, c, 'Color').strip()
        setp(scr, c, 'Color', f'// red: messages from the other side that nobody has read yet\nIf({UNREAD} > 0, {RED},\n{col}\n)')
        tip = app.rule(scr, c, 'Tooltip').strip()
        setp(scr, c, 'Tooltip', TIP_PRE + '(' + tip + ')')
        if is_label:
            setp(scr, c, 'FontWeight', f'If({UNREAD} > 0, FontWeight.Bold, FontWeight.Normal)')
# Message Center: NEW tag on the messages that were unread when it opened, or arrive while it is open
GRAB = 'ForAll(Filter(MessageCenter.AllItems, IsBlank(ReadOn), AuthorEmail <> User().Email) As n, {ID: n.ID})'
rep(RS, 'DOA_MessageCenter', 'OnSelect', 'UpdateContext({locShowNotes: true});',
    'UpdateContext({locShowNotes: true});\n// the messages still unread now are tagged NEW while the window stays open\nClearCollect(colNewNoteIds, ' + GRAB + ');', 1)
rep(RS, 'NT_MessageTimer', 'OnTimerEnd', '// a message that arrives while the window is open is read as it appears\n',
    '// a message that arrives while the window is open is read as it appears (and tagged NEW)\n                Collect(colNewNoteIds, ' + GRAB + ');\n', 1)
b = Builder(app, RS)
b.clone('NT_NewTag', RS, 'NT_ReadReceipt', {
    'Text': '"NEW"', 'X': 'If(ThisItem.AuthorRole.Value = "Administrator", Title1.X - 58, Title1.X + Title1.Width + 6)',
    'Y': 'Title1.Y + 4', 'Width': '52', 'Height': '22', 'Size': '9', 'FontWeight': 'FontWeight.Bold', 'Align': 'Align.Center',
    'Fill': RED, 'Color': 'RGBA(255, 255, 255, 1)', 'Visible': 'ThisItem.ID in colNewNoteIds.ID', 'Tooltip': '"Unread when you opened the Message Center"'},
    parent='MessageCenter')
b.save()

# ------------------------------------------------------------------ 3. Producer (DG/Agency) free text for Video / Podcast
old = {p: app.rule(CM, 'CM_Producer', p) for p in ('X', 'Y', 'Width', 'Height', 'Visible', 'DisplayMode')}
b = Builder(app, CM)
b.swap('CM_Producer', CM, 'CM_ExecProducer', {
    'X': old['X'], 'Y': old['Y'], 'Width': old['Width'], 'Height': old['Height'], 'Visible': old['Visible'], 'DisplayMode': old['DisplayMode'],
    'Default': 'varChildProducer',
    'OnChange': '// free text (Video / Podcast), saved in the text column ContractingAuthority\nSet(varChildProducer, Self.Text);\nSet(varChildContractingAuthority, Self.Text)',
    'HintText': '"Producer (DG/Agency)"', 'MaxLength': '255',
    'BorderColor': 'If(varRequestorLocked, RGBA(0, 18, 107, 1),\n// yellow while this mandatory field is empty\nIf(CM_LblProducer.Visible And IsBlank(Trim(CM_Producer.Text)), RGBA(255, 204, 0, 1), RGBA(0, 18, 107, 1))\n)',
    'BorderThickness': 'If(varRequestorLocked, 2, If(CM_LblProducer.Visible And IsBlank(Trim(CM_Producer.Text)), 3, 2))'})
b.save()
setp(CM, 'CM_Producer', 'AccessibleLabel', 'Substitute(CM_LblProducer.Text, " *", "")')
for scr, ctl, src in ((RS, 'DOA_List1RowBadge_8', 'ThisItem'), (CI, 'CI_TplRowUse', 'varTplCandidate'), (CI, 'CI_TplConfirmOK', 'varTplCandidate')):
    rep(scr, ctl, 'OnSelect', f'Set(varChildProducer, Concat({src}.Producer, DisplayName, ", "));',
        f'// Video / Podcast: the producer is the text of ContractingAuthority (a file saved before: the names of the old person column)\n'
        f'Set(varChildProducer, Coalesce(If(varChildMediaType in ["Video", "Podcast"], {src}.ContractingAuthority), Concat({src}.Producer, DisplayName, ", ")));\n'
        f'If(varChildMediaType in ["Video", "Podcast"], Set(varChildContractingAuthority, varChildProducer));')
for ctl, prop in ((None, 'OnVisible'), ('CV_BtnRefresh', 'OnSelect')):
    rep(CV, ctl, prop, '"Producer (DG/Agency) selected (Video / Podcast)"', '"Producer (DG/Agency) provided (Video / Podcast)"')
    rep(CV, ctl, prop, 'Note: "Select the producer (DG/Agency) on the Metadata tab."', 'Note: "Type the producer (DG/Agency) on the Metadata tab."')
PV = 'Coalesce(ThisItem.ContractingAuthority, Concat(ThisItem.Producer, DisplayName, ", "))'
for scr, c in (('PrintVideoDetailScreen', 'PVD_Val9'), ('PrintPodcastDetailScreen', 'PPoD_Val8')):
    rep(scr, c, 'Text', 'If(IsEmpty(ThisItem.Producer), "Not provided", Concat(ThisItem.Producer, DisplayName, ", "))',
        f'If(IsBlank({PV}), "Not provided", {PV})')
    rep(scr, c, 'Color', 'IsEmpty(ThisItem.Producer)', f'IsBlank({PV})')

p_ = f'{NEW}/Properties.json'
raw = open(p_, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); t = raw.decode('utf-8-sig')
for key, k in (('label', 1), ('combobox', -1), ('text', 1)):
    t = re.sub(r'("%s"\s*:\s*)(\d+)' % key, lambda mm: mm.group(1) + str(int(mm.group(2)) + k), t, count=1)
open(p_, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(t)
app.save()
h = open(f'{NEW}/Header.json', encoding='utf-8').read()
open(f'{NEW}/Header.json', 'w', encoding='utf-8', newline='').write(
    re.sub(r'"LastSavedDateTimeUTC":"[^"]+"', '"LastSavedDateTimeUTC":"' + datetime.datetime.utcnow().strftime('%m/%d/%Y %H:%M:%S') + '"', h))
print('FINAL239 built')
