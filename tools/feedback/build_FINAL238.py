#!/usr/bin/env python3
"""FINAL238 on FINAL237 - Bernardo's test feedback (23-24 Nov 2026), quick fixes without SharePoint changes.
1. New request contacts by account type (T4): an external account (e-mail with ext.ec.europa.eu, or a name with "-EXT)") is
   pre-selected in Contact (Contractor); EC staff in Contact (Official DG/Agency), as before.
2. Request Management clock icon (T1): time in the current status (Draft since created, Processing since submitted, a decision
   since it was taken) instead of the days to the shooting date; amber after 7 days in Processing / Pending.
3. Legal & Docs (T34): the box under Cases 2-6 reads Signed direct contract / Signed low value contract / Signed assignment of
   rights / Signed licence agreement / Declaration that the <media> has been produced in execution of his/her duties. Ticked in
   Cases 2-5 it makes the attachment mandatory (unless FTP); in Case 6 it is the declaration itself (no attachment).
4. Publication end date optional (T53): no star, no yellow border, no "Publication end date set" validation; the end-after-start
   check stays when it is filled.
5. Podcast Season 1 / Episode 1 (T54): clearer validation text, and a hint under Season / Episode on the Metadata tab.
6. Character limits shown (T1, T54): Request description limited to 500 with a counter; every long text box says its maximum in
   its hint text.
7. Beluga reference always printed for every media file (T43), "Not provided" when empty.
8. "Request Management" button of the request page no longer cut (T1).
9. Validations: informational row "Shared via FTP: remember to include the full texts / legal documents" when the FTP option is
   ticked or a long text reached its limit (T54)."""
import datetime, json, os, re, shutil
from payaml import App, find
from hp_common import Builder
SRC, NEW = 'newV99', 'newV100'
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


RS, CV, CL, CM, RM = 'RequesDetailScreen', 'ChildValidScreen', 'ChildLegalScreen', 'ChildMetaScreen', 'RequestManagementScreen'
ME = '{DisplayName: User().FullName, Mail: User().Email, GivenName: "", Surname: "", MailNickname: ""}'

# ------------------------------------------------------------------ 1. contacts by account type
ov = app.rule(RS, None, 'OnVisible')
m = re.search(r'Set\(varMeIsExt, [^\n]*\);\n', ov); assert m, 'varMeIsExt'
ov2 = ov.replace(m.group(0),
    'Set(varMeIsExt, "ext.ec.europa.eu" in Lower(Coalesce(User().Email, "")) Or "ext.ec.europa.eu" in Lower(Coalesce(varMeContact.Mail, "")) Or "-EXT)" in Upper(Coalesce(User().FullName, "")) Or "-EXT)" in Upper(Coalesce(varMeContact.DisplayName, "")));\n')
old = 'If(Coalesce(varCurrentRequest.ID, 0) <= 0 And Not(IsBlank(User().Email)), Set(varRequestOwnerContact, User().FullName));'
assert ov2.count(old) == 1
ov2 = ov2.replace(old, 'If(Coalesce(varCurrentRequest.ID, 0) <= 0 And Not(IsBlank(User().Email)) And Not(varMeIsExt), Set(varRequestOwnerContact, User().FullName));')
old = ('    // a NEW request: the person who opens it (User()) is pre-selected in Contact (Official DG/Agency), pushed the way a manual\n'
       '    // contact is (colOwnerForce + locOwnerForce + Reset); the DG / Agency dropdown shows the DG found from the department\n'
       '    If(\n'
       '        Coalesce(varCurrentRequest.ID, 0) <= 0 And Not(IsBlank(User().Email)),\n'
       f'        ClearCollect(colOwnerForce, {ME});\n'
       '        UpdateContext({locOwnerForce: true});\n'
       '        Reset(RS_Owner);\n'
       '        Set(varRequestOwnerContact, User().FullName);\n'
       '        Reset(HomeFilterDG)\n'
       '    );\n')
assert ov2.count(old) == 1, 'reset block'
new = ('    // a NEW request: the person who opens it (User()) is pre-selected, pushed the way a manual contact is (force collection +\n'
       '    // flag + Reset): an external account (ext.ec.europa.eu e-mail or "-EXT)" name) in Contact (Contractor), EC staff in\n'
       '    // Contact (Official DG/Agency); the DG / Agency dropdown shows the DG found from the department\n'
       '    If(\n'
       '        Coalesce(varCurrentRequest.ID, 0) <= 0 And Not(IsBlank(User().Email)),\n'
       '        If(\n'
       '            varMeIsExt,\n'
       f'            ClearCollect(colContractorForce, {ME});\n'
       '            UpdateContext({locContractorForce: true});\n'
       '            Reset(RS_Contractor),\n'
       f'            ClearCollect(colOwnerForce, {ME});\n'
       '            UpdateContext({locOwnerForce: true});\n'
       '            Reset(RS_Owner);\n'
       '            Set(varRequestOwnerContact, User().FullName)\n'
       '        );\n'
       '        Reset(HomeFilterDG)\n'
       '    );\n')
ov2 = ov2.replace(old, new)
app.set(RS, None, 'OnVisible', ov2, expect=ov)
rep(RS, 'RS_Owner', 'DefaultSelectedItems',
    'Coalesce(varCurrentRequest.ID, 0) <= 0 And Not(IsBlank(Mail))',
    'Coalesce(varCurrentRequest.ID, 0) <= 0 And Not(Coalesce(varMeIsExt, false)) And Not(IsBlank(Mail))')
rep(RS, 'RS_Contractor', 'DefaultSelectedItems',
    '''                Not(IsBlank(DisplayName))
            )}
        ),
        rows''',
    f'''                Not(IsBlank(DisplayName))
            )}},
            // a NEW request opened by an external account: that person (see OnVisible)
            {{rows: Filter(
                Table({ME}),
                Coalesce(varCurrentRequest.ID, 0) <= 0 And Coalesce(varMeIsExt, false) And Not(IsBlank(Mail))
            )}}
        ),
        rows''')

# ------------------------------------------------------------------ 2. clock icon: time in the current status
SINCE = ('Switch(Coalesce(ThisItem.Status.Value, "Draft"), "Draft", ThisItem.Created, '
         '"Processing", Coalesce(ThisItem.SubmittedOn, ThisItem.StartRequestDate, ThisItem.Created), '
         'Coalesce(ThisItem.ReviewedDate, ThisItem.Modified))')
setp(RM, 'DOA_List1RowBell_1', 'Tooltip',
     '// time in the current status: Draft since it was created, Processing since it was submitted (the first submission after a\n'
     '// resubmission), a decision (Pending, Approved, Rejected) since it was taken\n'
     f'With(\n    {{st: Coalesce(ThisItem.Status.Value, "Draft"), since: {SINCE}}},\n'
     '    With(\n        {h: Max(0, DateDiff(since, Now(), TimeUnit.Hours))},\n'
     '        st & " for " & If(h < 24, Text(h) & If(h = 1, " hour", " hours"), Text(RoundDown(h / 24, 0)) & If(RoundDown(h / 24, 0) = 1, " day", " days"))\n'
     '            & If(IsBlank(since), "", " (since " & Text(since, "dd-mm-yyyy") & ")")\n    )\n)')
setp(RM, 'DOA_List1RowBell_1', 'Color',
     '// amber: 7 days or more in Processing or Pending (waiting); grey: a final decision (Approved, Rejected); navy: otherwise\n'
     f'With(\n    {{st: Coalesce(ThisItem.Status.Value, "Draft"), since: {SINCE}}},\n'
     '    If(\n        st in ["Processing", "Pending"] And DateDiff(since, Now(), TimeUnit.Days) >= 7, RGBA(214, 120, 0, 1),\n'
     '        st in ["Approved", "Rejected", "Partially approved"], RGBA(150, 155, 165, 1),\n'
     '        RGBA(0, 18, 107, 1)\n    )\n)')

# ------------------------------------------------------------------ 3. Legal & Docs case boxes
setp(CL, 'CL_ChkFramework', 'Text',
     '// the signed document of each contract case (Case 1: framework contract, mandatory)\n'
     'Switch(\n    Left(Coalesce(varChildContractCase, ""), 6),\n'
     '    "Case 1", "Signed framework contract *",\n'
     '    "Case 2", "Signed direct contract",\n'
     '    "Case 3", "Signed low value contract",\n'
     '    "Case 4", "Signed assignment of rights",\n'
     '    "Case 5", "Signed licence agreement",\n'
     '    "Case 6", "Declaration that the " & Switch(varChildMediaType, "Photo", "photo", "Podcast", "podcast", "video") & " has been produced in execution of his/her duties",\n'
     '    "Signed framework contract (optional)"\n)')
setp(CL, 'CL_ChkFramework', 'Width', '790', '560')
OLD_DOCS = '(Left(Coalesce(varChildContractCase, ""), 6) = "Case 1" Or Coalesce(varDocFramework, false))'
NEW_DOCS = '(Left(Coalesce(varChildContractCase, ""), 6) = "Case 1" Or (Coalesce(varDocFramework, false) And Left(Coalesce(varChildContractCase, ""), 6) <> "Case 6"))'
OLDN = ('Note: "Case 1, or a ticked signed framework contract, needs its documents: attach them on the Legal & Docs tab, '
        'or tick the FTP option if they travel with the media."')
NEWN = ('Note: "Case 1, or a ticked signed contract, assignment or licence (Cases 2-5), needs its documents: attach them on the '
        'Legal & Docs tab, or tick the FTP option if they travel with the media."')
for ctl, prop in ((None, 'OnVisible'), ('CV_BtnRefresh', 'OnSelect')):
    rep(CV, ctl, prop, OLD_DOCS, NEW_DOCS)
    rep(CV, ctl, prop, OLDN, NEWN)
for ctl, prop in (('CL_DCAttachKey', 'Text'), ('CL_DCAttachValue', 'BorderColor'), ('CL_DCAttachValue', 'BorderThickness')):
    rep(CL, ctl, prop, OLD_DOCS, NEW_DOCS)
rep(CL, 'CL_DCAttachKey', 'Text', '// required for Case 1, or Cases 2-6 with the signed framework contract ticked, unless the documents travel by FTP',
    '// required for Case 1, or Cases 2-5 with their signed document ticked (Case 6: the tick is the declaration), unless the documents travel by FTP')

# ------------------------------------------------------------------ 4. publication end date optional
setp(CM, 'CM_LblPubEndV', 'Text', '"Publication end date"', '"Publication end date *"')
setp(CM, 'CM_PubEndV', 'BorderColor', '// optional field: never yellow\nRGBA(0, 18, 107, 1)')
setp(CM, 'CM_PubEndV', 'BorderThickness', '2')
for ctl, prop in ((None, 'OnVisible'), ('CV_BtnRefresh', 'OnSelect')):
    t = app.rule(CV, ctl, prop)
    t2, k = re.subn(r'\{Check: "Publication end date set \(Video / Podcast\)",[^{}]*\},\s*', '', t)
    assert k == 1, (ctl, k)
    app.set(CV, ctl, prop, t2, expect=t)

# ------------------------------------------------------------------ 5. podcast Season 1 / Episode 1
OLDV = ('{Check: "Podcast visual attached (Podcast only)",', '{Check: "Podcast visual attached (Podcast only)", ')
NOTE_OLD = 'Note: "Attach the podcast visual (square JPEG/PNG) on the Info tab (📎 Podcast visual). Mandatory when Season nr. and Episode nr. are both 1, optional otherwise."'
NOTE_NEW = ('Note: "Season 1, Episode 1 is the first episode of the podcast: attach the podcast visual (square JPEG/PNG) on the Info tab '
            '(📎 Podcast visual). The other episodes do not need it."')
for ctl, prop in ((None, 'OnVisible'), ('CV_BtnRefresh', 'OnSelect')):
    t = app.rule(CV, ctl, prop)
    assert t.count('"Podcast visual attached (Podcast only)"') == 1 and t.count(NOTE_OLD) == 1, ctl
    app.set(CV, ctl, prop, t.replace('"Podcast visual attached (Podcast only)"', '"Podcast visual attached (first episode: Season 1, Episode 1)"').replace(NOTE_OLD, NOTE_NEW), expect=t)
gal_cm = parent_of(CM, 'CM_SeasonNumber')
b = Builder(app, CM)
b.clone('CM_HintFirstEpisode', CM, 'CM_LblSeasonNumber', {
    'Text': '"Season 1, Episode 1 is the first episode: the podcast visual (square JPEG/PNG) is required on the Info tab (📎 Podcast visual)."',
    'X': '56', 'Y': '236', 'Width': '1228', 'Height': '20', 'Size': '10', 'Color': 'RGBA(160, 90, 0, 1)',
    'Visible': 'varChildMediaType = "Podcast" And Coalesce(varChildSeasonNumber, 0) = 1 And Coalesce(varChildEpisodeNumber, 0) = 1'},
    parent=gal_cm)
b.save()

# ------------------------------------------------------------------ 6. character limits shown
setp(RS, 'RS_Description', 'MaxLength', '500')
setp(RS, 'RS_Description', 'HintText', '"Describe the purpose, context and scope of this request (maximum 500 characters)"')
setp(RS, 'RS_LblDescription', 'Text', '"Request description" & If(Len(RS_Description.Text) >= 400, " (" & Len(RS_Description.Text) & " / 500)", "")', '"Request description"')
setp(RS, 'RS_LblDescription', 'Color',
     'If(Len(RS_Description.Text) >= 500 And Not(varRequestorLocked), RGBA(193, 40, 40, 1), If(varRequestorLocked, RGBA(0, 0, 0, 1), RGBA(60, 66, 80, 1)))')
setp('ChildInfoScreen', 'CI_Description', 'HintText', '"Brief description of the content (maximum 500 characters)"')
setp('ChildInfoScreen', 'CI_PodcastDesc', 'HintText', '"General description of the podcast, applies to all episodes (maximum 500 characters)"')
rep(CM, 'CM_Caption', 'HintText', '(e.g.: from left to right; 2nd from left; etc.)"', '(e.g.: from left to right; 2nd from left; etc.). Maximum 500 characters."')
setp(CM, 'CM_EpisodeSummary', 'HintText', '"Brief description of this episode (maximum 255 characters)"')
setp(CM, 'CM_Script', 'HintText', '"with timing, names and functions of the personalities filmed and clear identification (maximum 255 characters)"')
t = app.rule(CM, 'CM_Credits', 'HintText')
setp(CM, 'CM_Credits', 'HintText', '(' + t.strip() + ') & " (maximum 255 characters)"')

# ------------------------------------------------------------------ 7. Beluga reference always printed
for scr, c in (('PrintPhotoDetailScreen', 'PPD_Val14'), ('PrintVideoDetailScreen', 'PVD_Val27'), ('PrintPodcastDetailScreen', 'PPoD_Val17')):
    setp(scr, c, 'Visible', 'Not(Coalesce(ThisItem.PdfBlank, false))', 'Not(Coalesce(ThisItem.PdfBlank, false)) And (Not(IsBlank(ThisItem.BelugaReference)))')

# ------------------------------------------------------------------ 8. Request Management button
setp(RS, 'RS_BtnBackToList', 'X', '24', '32')
setp(RS, 'RS_BtnBackToList', 'Width', '236', '212')
setp(RS, 'RS_BtnBackToList', 'Size', '12', '13')

# ------------------------------------------------------------------ 9. FTP reminder row in the validations
FTP_ROW = ('\n// reminder (never blocks): documents, or the full version of a text that reached its limit, travel with the media via FTP\n'
           'If(\n    Coalesce(varDocsViaFTP, false) Or Len(Coalesce(varChildDescription1, "")) >= 500 Or Len(Coalesce(varChildPhotoCaption, "")) >= 500\n'
           '        Or Len(Coalesce(varChildEpisodeSummary1, "")) >= 255 Or Len(Coalesce(varChildScript, "")) >= 255 Or Len(Coalesce(varChildCredits1, "")) >= 255,\n'
           '    Collect(colValidations, {Check: "Shared via FTP: remember to include the full texts / legal documents", Pass: true, '
           'Note: "The legal & supporting documents, and the full version of any text that reached its limit, travel with the media files via FTP."})\n);')
for ctl, prop in ((None, 'OnVisible'), ('CV_BtnRefresh', 'OnSelect')):
    rep(CV, ctl, prop, 'Note: "Set the owner on the Request screen."}\n)\n;', 'Note: "Set the owner on the Request screen."}\n)\n;' + FTP_ROW)

p_ = f'{NEW}/Properties.json'
raw = open(p_, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); t = raw.decode('utf-8-sig')
t = re.sub(r'("label"\s*:\s*)(\d+)', lambda mm: mm.group(1) + str(int(mm.group(2)) + 1), t, count=1)
open(p_, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(t)
app.save()
h = open(f'{NEW}/Header.json', encoding='utf-8').read()
open(f'{NEW}/Header.json', 'w', encoding='utf-8', newline='').write(
    re.sub(r'"LastSavedDateTimeUTC":"[^"]+"', '"LastSavedDateTimeUTC":"' + datetime.datetime.utcnow().strftime('%m/%d/%Y %H:%M:%S') + '"', h))
print('FINAL238 built')
