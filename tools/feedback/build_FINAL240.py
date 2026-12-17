#!/usr/bin/env python3
"""FINAL240 on FINAL239 - Bernardo's test feedback, third part (T53).
Video media files get an optional "Thumbnail (00:00:00)" box on the Metadata tab (the frame the requestor wants as thumbnail):
- format hh:mm:ss checked (red border and a hint while it is wrong; a Validations row fails until it is right or empty);
- saved in the new text column ThumbnailTimecode of AV-CD-Mediafiles (create it first, then refresh the data source in Studio);
- loaded with the media file, kept in the request's media list, and printed in the Video print sheet / PDF under the Beluga
  reference ("Not provided" when empty)."""
import datetime, os, re, shutil
from payaml import App
from hp_common import Builder
SRC, NEW = 'newV101', 'newV102'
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


def parent_of(scr, name):
    def w(n, p):
        if n.get('Name') == name: return p
        for c in n.get('Children', []):
            r = w(c, n['Name'])
            if r: return r
    return w(app.doc(scr)['TopParent'], None)


RS, CM, CV, PV = 'RequesDetailScreen', 'ChildMetaScreen', 'ChildValidScreen', 'PrintVideoDetailScreen'
OK = 'IsMatch(Trim(Coalesce(varChildThumbnail, "")), "^\\d{2}:[0-5]\\d:[0-5]\\d$")'
EMPTY = 'IsBlank(Trim(Coalesce(varChildThumbnail, "")))'

# ------------------------------------------------------------------ Metadata tab: label, box, format hint (Video only)
gal = parent_of(CM, 'CM_ExecProducer')
b = Builder(app, CM)
b.clone('CM_LblThumbnail', CM, 'CM_LblExecProducer', {
    'Text': '"Thumbnail (00:00:00)"', 'X': '989', 'Y': '282', 'Width': '295', 'Visible': 'varChildMediaType = "Video"'}, parent=gal)
b.clone('CM_Thumbnail', CM, 'CM_ExecProducer', {
    'X': '989', 'Y': '308', 'Width': '295', 'Visible': 'varChildMediaType = "Video"',
    'Default': 'varChildThumbnail', 'OnChange': 'Set(varChildThumbnail, Trim(Self.Text))',
    'HintText': '"hh:mm:ss, e.g. 00:01:23 (optional)"', 'MaxLength': '8',
    'BorderColor': f'// red while the time is not hh:mm:ss (optional: empty is fine)\nIf(Not(varRequestorLocked) And Not({EMPTY}) And Not({OK}), RGBA(193, 40, 40, 1), RGBA(0, 18, 107, 1))',
    'BorderThickness': f'If(Not(varRequestorLocked) And Not({EMPTY}) And Not({OK}), 3, 2)'}, parent=gal)
b.clone('CM_ThumbnailHint', CM, 'CM_LblExecProducer', {
    'Text': '"Use hh:mm:ss, e.g. 00:01:23"', 'X': '989', 'Y': '350', 'Width': '295', 'Height': '18', 'Size': '10',
    'Color': 'RGBA(193, 40, 40, 1)', 'Visible': f'varChildMediaType = "Video" And Not({EMPTY}) And Not({OK})'}, parent=gal)
b.save()
setp(CM, 'CM_Thumbnail', 'AccessibleLabel', '"Thumbnail time code (hh:mm:ss)"')

# ------------------------------------------------------------------ validation row (both lists)
ROW = (' {Check: "Thumbnail time is hh:mm:ss (Video, optional)", Pass: varChildMediaType <> "Video" Or ' + EMPTY + ' Or ' + OK +
       ', Note: "Type the thumbnail time as hh:mm:ss (e.g. 00:01:23) on the Metadata tab, or leave it empty."},')
for ctl, prop in ((None, 'OnVisible'), ('CV_BtnRefresh', 'OnSelect')):
    rep(CV, ctl, prop, 'Note: "Type the producer (DG/Agency) on the Metadata tab."},',
        'Note: "Type the producer (DG/Agency) on the Metadata tab."},' + ROW)

# ------------------------------------------------------------------ variable: reset, load, media list, save
rep(RS, 'addMediaItem', 'OnSelect', 'Set(varChildFTPPath1, "");', 'Set(varChildFTPPath1, ""); Set(varChildThumbnail, "");')
rep(RS, 'DOA_List1RowBadge_8', 'OnSelect', 'Set(varChildFTPPath1, Coalesce(ThisItem.FTPPath, ""));',
    'Set(varChildFTPPath1, Coalesce(ThisItem.FTPPath, "")); Set(varChildThumbnail, Coalesce(ThisItem.ThumbnailTimecode, ""));')
ov = app.rule(RS, None, 'OnVisible')
m = re.search(r'\n(\s*)FTPPath: Coalesce\(', ov); assert m and ov.count('FTPPath: Coalesce(') == 1
ov2 = ov[:m.start()] + f'\n{m.group(1)}ThumbnailTimecode: Coalesce(ThumbnailTimecode, ""),\n' + ov[m.start():]
app.set(RS, None, 'OnVisible', ov2, expect=ov)
rep(CV, 'CV_BtnSaveArchive', 'OnSelect', 'FTPPath: varChildFTPPath1,', 'FTPPath: varChildFTPPath1, ThumbnailTimecode: Trim(Coalesce(varChildThumbnail, "")),', 2)

# ------------------------------------------------------------------ Video print sheet / PDF: row under the Beluga reference
b = Builder(app, PV)
gal_pv = parent_of(PV, 'PVD_Val27')
val27 = {p: app.rule(PV, 'PVD_Val27', p) for p in ('Text',)}
b.clone('PVD_Val31', PV, 'PVD_Val27', {
    'Y': 'PVD_Val27.Y + If(PVD_Val27.Visible, PVD_Val27.Height, 0)',
    'Text': val27['Text'].replace('ThisItem.BelugaReference', 'ThisItem.ThumbnailTimecode'),
    'Color': 'If(IsBlank(ThisItem.ThumbnailTimecode), RGBA(110, 116, 128, 1), RGBA(30, 34, 44, 1))',
    'Visible': 'Not(Coalesce(ThisItem.PdfBlank, false))'}, parent=gal_pv)
b.clone('PVD_Lbl31', PV, 'PVD_Lbl27', {
    'Y': 'PVD_Val31.Y', 'Height': 'PVD_Val31.Height', 'Text': '"Thumbnail"',
    'Visible': 'Not(Coalesce(ThisItem.PdfBlank, false)) And (PVD_Val31.Visible)'}, parent=gal_pv)
b.save()
setp(PV, 'PVD_Sec6', 'Y', 'PVD_Val31.Y + If(PVD_Val31.Visible, PVD_Val31.Height, 0)', 'PVD_Val27.Y + If(PVD_Val27.Visible, PVD_Val27.Height, 0)')

p_ = f'{NEW}/Properties.json'
raw = open(p_, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); t = raw.decode('utf-8-sig')
for key, k in (('label', 4), ('text', 1)):
    t = re.sub(r'("%s"\s*:\s*)(\d+)' % key, lambda mm: mm.group(1) + str(int(mm.group(2)) + k), t, count=1)
open(p_, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(t)
app.save()
h = open(f'{NEW}/Header.json', encoding='utf-8').read()
open(f'{NEW}/Header.json', 'w', encoding='utf-8', newline='').write(
    re.sub(r'"LastSavedDateTimeUTC":"[^"]+"', '"LastSavedDateTimeUTC":"' + datetime.datetime.utcnow().strftime('%m/%d/%Y %H:%M:%S') + '"', h))
print('FINAL240 built')
