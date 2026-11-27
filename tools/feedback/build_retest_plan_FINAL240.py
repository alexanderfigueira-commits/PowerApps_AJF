#!/usr/bin/env python3
"""Retest plan, round 2 (tested on FINAL240): every change of the last three app versions (FINAL238, FINAL239, FINAL240),
which answer Bernardo's feedback of 23-24 Nov 2026 on the FINAL237 test plan. Same columns as the file he filled, plus the
version, the round-1 test and the feedback it answers. The Changes sheet lists every change of the three versions with the
retests that cover it (the script stops if a change has none)."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter
OUT = '/home/user/PowerApps_AJF/docs/testing/AV-CD-Retest-Plan-FINAL240.xlsx'
NAVY = '00126B'; HEAD = PatternFill('solid', fgColor=NAVY); WHITE = Font(bold=True, color='FFFFFF', name='Arial', size=10)
BASE = Font(name='Arial', size=10); BOLD = Font(name='Arial', size=10, bold=True); GREY = Font(name='Arial', size=9, color='5A6070')
INPUT = PatternFill('solid', fgColor='FFF8DC'); SUB = PatternFill('solid', fgColor='E8ECF5')
thin = Side(style='thin', color='C8CDD7'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical='top')
R, A, B = 'REQUESTOR', 'ADMINISTRATOR', 'REQUESTOR / ADMINISTRATOR'
RESULTS = ['Pass', 'Not OK', 'Blocked', 'Not run']

# ---------------------------------------------------------------- the changes of the last three versions
CHG = {
    '238.1': ('FINAL238', 'New request: the user is pre-selected by account type: external (ext.ec.europa.eu e-mail or "-EXT)" name) in Contact (Contractor), EC staff in Contact (Official DG/Agency).'),
    '238.2': ('FINAL238', 'Request Management clock icon: time in the current status (Draft since created, Processing since submitted, a decision since taken); amber after 7 days in Processing / Pending.'),
    '238.3': ('FINAL238', 'Legal & Docs: the box under the cases reads the signed document of each case (Cases 2-5) or the declaration (Case 6); ticked in Cases 2-5 it makes the documents mandatory (unless FTP), in Case 6 not.'),
    '238.4': ('FINAL238', 'Publication end date optional (Video / Podcast): no star, no yellow border, no "set" validation; the end-after-start check stays.'),
    '238.5': ('FINAL238', 'Podcast Season 1 / Episode 1: clearer validation text ("first episode") and an amber hint under Season / Episode.'),
    '238.6': ('FINAL238', 'Character limits shown: Request description limited to 500 with a counter; every long text box states its maximum in its hint text.'),
    '238.7': ('FINAL238', 'PDF: Beluga reference printed for every media file, "Not provided" when empty.'),
    '238.8': ('FINAL238', '"Request Management" button of the request page no longer cut.'),
    '238.9': ('FINAL238', 'Validations: reminder row "Shared via FTP: remember to include the full texts / legal documents" when FTP is ticked or a long text reached its limit.'),
    '239.1': ('FINAL239', 'Media file dates (8 date fields of the Info and Metadata tabs) with the month name; in reading mode a label "24 Nov 2026" / "Not provided". Filters keep the short format.'),
    '239.2': ('FINAL239', 'New messages flagged: notes icon red (bold) with "N new message(s)" in the tooltip, on both dashboards and in Request Management; the notes load when these screens open.'),
    '239.3': ('FINAL239', 'Message Center: messages unread when it opens (or arriving while open) carry a red NEW tag.'),
    '239.4': ('FINAL239', 'Producer (DG/Agency) free text for Video / Podcast: validation "provided", saved and reloaded, copied by "Use previous media file as template", read by the PDF; files saved before keep their old producer.'),
    '240.1': ('FINAL240', 'Video: optional "Thumbnail (00:00:00)" box on Metadata, hh:mm:ss checked (red border, hint, validation row).'),
    '240.2': ('FINAL240', 'Thumbnail saved in the new column ThumbnailTimecode, reloaded with the media file, empty for a new media file, printed on the Video PDF.'),
}
# round-1 feedback (Bernardo's file, column "Notes / evidence"), shortened
FB = {
    'T1': 'Show the character limit of Request description (e.g. 500); "Request Management" button a bit cut; clock icon should show the time in the current status, not the shooting date.',
    'T4': 'As an external, my name appears in Contact (Official); it should be in Contact (Contractor). Identify contractors by ext.ec.europa.eu in the e-mail.',
    'T17': 'Flag when there is a new message.',
    'T19': 'Message icon should change colour when there is a new message, on the dashboard and in Request Management.',
    'T23': 'Dates shown Month/Day/Year; should be Day/Month/Year, maybe with the month name.',
    'T27': 'Not run.',
    'T34': 'Texts of the boxes under Cases 2-6 are wrong (direct contract, low value contract, assignment of rights, licence agreement, declaration).',
    'T43': 'Add the Beluga reference of each media file to the report.',
    'T52': 'Passed in round 1; re-run because shared parts changed.',
    'T53': 'Video: Publication end date should not be mandatory; Producer (DG/Agency) should be open text, not a contact list; add an open text field "Thumbnail (00:00:00)".',
    'T54': 'Podcast: show the maximum characters in the description; FTP case in the checklist; Producer open text; Season 1 / Episode 1 refused by the validation until erased.',
    'New': 'Question raised after round 1: are the contacts (Official / Contractor) notified?',
}
T = []  # (from, version, change keys, area, role, pre, steps, expected, priority)
def t(*a): T.append(a)

# ---------------------------------------------------------------- request page and list
t('T1', 'FINAL238', '238.6', 'New Request - description', R, 'Request Management > New request',
  'Look at the empty Request description; then type (or paste) a long text until it stops.',
  'Hint text ends with "(maximum 500 characters)"; from 400 characters the label reads "Request description (n / 500)"; typing stops at 500 and the label turns red.', 'High')
t('T1', 'FINAL238', '238.8', 'New Request - layout', R, 'Any request page', 'Look at the "Request Management" button at the top left.',
  'Text complete, not cut.', 'Low')
t('T1', 'FINAL238', '238.2', 'Request Management - clock icon', B, 'Requests in Draft, Processing, Pending and Approved',
  'Hover the clock icon of each row.',
  'Tooltip "<status> for N days (since dd-mm-yyyy)" (hours when under one day): Draft since created, Processing since submitted, Pending / Approved / Rejected since the decision. Icon amber after 7 days or more in Processing or Pending, grey when Approved or Rejected, blue otherwise.', 'Medium')

# ---------------------------------------------------------------- contacts
t('T4', 'FINAL238', '238.1', 'New Request - contacts', R, 'External account (e-mail with ext.ec.europa.eu, or name ending "-EXT)")',
  'Request Management > New request; look at both contacts.',
  'Your name is selected in Contact (Contractor); Contact (Official DG/Agency) is empty and must be picked before submitting.', 'High')
t('T4', 'FINAL238', '238.1', 'New Request - contacts', B, 'EC staff account (not external)', 'Request Management > New request.',
  'Your name is selected in Contact (Official DG/Agency); Contact (Contractor) is empty (optional).', 'High')
t('T4', 'FINAL238', '238.1', 'New Request - contacts', R, 'External account, new request', 'Pick the official, Save draft, go back and reopen the request.',
  'Both contacts saved as shown on screen (official = the person picked, contractor = you); nothing added back. An existing request keeps its saved contacts.', 'High')

# ---------------------------------------------------------------- new messages
t('T19', 'FINAL239', '239.2', 'Dashboard - new messages', A, 'As REQUESTOR, send a message in the Message Center of a submitted request',
  'As ADMINISTRATOR open the Administrator dashboard; find the request; hover its notes icon.',
  'The dashboard opens normally; icon red and bold; tooltip starts with "1 new message", then the last message.', 'High')
t('T19', 'FINAL239', '239.2', 'Dashboard - new messages', R, 'As ADMINISTRATOR, send a message in the Message Center of the request',
  'As REQUESTOR open the Requestor dashboard; hover the notes icon of the request.',
  'Icon red; tooltip starts with "1 new message".', 'High')
t('T19', 'FINAL239', '239.2', 'Request Management - new messages', B, 'Requests with and without unread messages from the other side',
  'Open Request Management; look at and hover the notes icon of each row.',
  'Red and bold only where the other side wrote messages nobody has read yet; tooltip starts with "N new message(s)"; other rows unchanged.', 'High')
t('T17', 'FINAL239', '239.3', 'Message Center - NEW tag', B, 'Request with unread messages from the other side', 'Open the request > Message Center.',
  'The unread messages carry a red "NEW" tag; your own messages never do.', 'High')
t('T17', 'FINAL239', '239.2, 239.3', 'New messages - read', B, 'After the previous test', 'Close the Message Center; go back to the dashboard and to Request Management.',
  'The notes icon of that request is no longer red (the messages are now read).', 'High')
t('T19', 'FINAL239', '239.2', 'New messages - own messages', B, 'Request where only you wrote messages', 'Look at its notes icon on the dashboard and in Request Management.',
  'Not red: your own messages never count as new.', 'Medium')
t('T17', 'FINAL239', '239.3', 'Message Center - live', B, 'Two users, Message Center open on the same request', 'The other user sends a message.',
  'It appears after the automatic refresh, with the NEW tag.', 'Low')

# ---------------------------------------------------------------- dates
t('T23', 'FINAL239', '239.1', 'Date pickers - format', R, 'Media file of each type (Info and Metadata tabs)', 'Pick a date in each date field; leave a mandatory one empty.',
  'Date shown with the month name (e.g. Tue, Nov 24, 2026; the order follows the browser language), never ambiguous; text size 13. An empty mandatory date still shows the yellow border.', 'High')
t('T23', 'FINAL239', '239.1', 'Date pickers - reading mode', B, 'Media file opened in reading mode (submitted request, or administrator view)', 'Look at the date fields.',
  'Dates shown as "24 Nov 2026"; an empty date shows "Not provided".', 'High')
t('T23', 'FINAL239', '239.1', 'Date filters', B, 'Request Management and Export', 'Look at and use the From / To date filters.',
  'Known, by design: the filters keep the short format (too narrow for the month name); filtering works as before.', 'Low')

# ---------------------------------------------------------------- media list (round-1 test not run)
t('T27', 'FINAL218', '', 'Media list', A, 'Request with one Ready and one incomplete media file', 'Look at the APPROVED column; hover the incomplete one.',
  'Ready: box can be ticked. Incomplete: box empty, disabled, tooltip explains why.', 'High')

# ---------------------------------------------------------------- legal & docs
t('T34', 'FINAL238', '238.3', 'Legal & Docs - case texts', R, 'Media file > Legal & Docs (try a Photo, a Video and a Podcast)', 'Pick Case 1 to Case 6 one by one; read the box under the cases.',
  'Case 1 "Signed framework contract *"; Case 2 "Signed direct contract"; Case 3 "Signed low value contract"; Case 4 "Signed assignment of rights"; Case 5 "Signed licence agreement"; Case 6 "Declaration that the photo / video / podcast has been produced in execution of his/her duties" (type of the file). Text not cut.', 'High')
t('T34', 'FINAL238', '238.3', 'Legal & Docs - attachments', R, 'Case 2, 3, 4 or 5 with its box ticked, no file, FTP option not ticked', 'Look at Attachments; go to Validations; then tick the FTP option.',
  'Attachments "*" with yellow border; "Legal annexes and supporting documents attached" fails ("Case 1, or a ticked signed contract, assignment or licence (Cases 2-5), needs its documents..."); with FTP ticked it passes.', 'High')
t('T34', 'FINAL238', '238.3', 'Legal & Docs - Case 6', R, 'Case 6 with the declaration ticked, no file', 'Look at Attachments; go to Validations.',
  'Attachments optional; the row passes (the tick is the declaration itself, no document needed).', 'High')
t('T34', 'FINAL238', '238.3', 'Legal & Docs - other boxes', R, 'Case 2-6, box under the case not ticked', 'Tick music + music licence provided, model release provided, pre-existing provided, subtitles.',
  'None of them makes the attachment mandatory (the music rule "if music used -> documentation provided" still applies).', 'Medium')

# ---------------------------------------------------------------- print
t('T43', 'FINAL238', '238.7', 'Print - Beluga reference', B, 'Request with Photo, Video and Podcast media files; one with a Beluga reference, one without', 'Preview Print (2 per page, then "Print full descriptions").',
  '"Beluga reference" row on every media file; "Not provided" (grey) when empty; nothing over the footer.', 'Medium')

# ---------------------------------------------------------------- video and podcast metadata
t('T53', 'FINAL238', '238.4', 'Video - publication end date', R, 'Video media file > Metadata', 'Leave Publication end date empty; go to Validations. Then set it earlier than the start date.',
  'Empty: no "*", no yellow border, no failed row. Earlier than start: "Publication end date not earlier than start date" fails. Same on a Podcast; Photo publication dates (Info tab) stay optional.', 'High')
t('T53, T54', 'FINAL239', '239.4', 'Producer (DG/Agency) - free text', R, 'Video and Podcast media files > Metadata', 'Leave Producer (DG/Agency) empty, go to Validations; type e.g. "DG COMM", Save Media, reopen the media file.',
  'Free text box (no contact list). Empty: yellow border and "Producer (DG/Agency) provided (Video / Podcast)" fails. Typed: row passes; the text is kept after reopening and printed in the PDF.', 'High')
t('T53', 'FINAL239', '239.4', 'Producer - files saved before', B, 'Video or Podcast media file saved before this update with a producer picked from the list', 'Open it; Preview Print.',
  'The producer picked before shows in the box and in the PDF.', 'Medium')
t('T53', 'FINAL239', '239.4, 240.2', 'Producer - copy from template', R, 'A saved Video with producer "DG COMM" and a Thumbnail; new Video media file', 'Info tab > "Copy from previous media item" > Use ➤ on that Video (Overwrite and pre-fill if asked); open Metadata.',
  'Producer (DG/Agency) is copied ("DG COMM"); the Thumbnail is not copied (each video has its own) and stays empty.', 'Medium')
t('T53', 'FINAL240', '240.1', 'Video - Thumbnail (00:00:00)', R, 'Video media file > Metadata', 'Type 1:23 in "Thumbnail (00:00:00)"; go to Validations; then type 00:01:23; then empty it.',
  '"1:23": red border, hint "Use hh:mm:ss, e.g. 00:01:23" and "Thumbnail time is hh:mm:ss (Video, optional)" fails. "00:01:23": normal border, row passes. Empty: passes (optional). The box does not exist for Photo or Podcast.', 'High')
t('T53', 'FINAL240', '240.2', 'Video - Thumbnail saved and printed', B, 'Video media file with Thumbnail 00:01:23', 'Save Media; reopen the media file; Preview Print in both modes; then add a new Video media file to the request.',
  'Value kept after reopening; the PDF shows "Thumbnail  00:01:23" under the Beluga reference (a Video without it shows "Not provided"); the new media file starts with the Thumbnail empty.', 'High')
t('T1, T54', 'FINAL238', '238.6', 'Long texts - limits shown', R, 'One Photo, one Video, one Podcast media file', 'Look at the empty long text boxes: Description, Photo caption, Description of the podcast, Summary of the episode, Script, Credits.',
  'Each hint text states its maximum: 500 for Description, Photo caption, Description of the podcast; 255 for Summary of the episode, Script, Credits. The limits and the red line at the limit work as before.', 'Medium')
t('T54', 'FINAL238', '238.9', 'Validations - FTP reminder', R, 'Media file with the FTP option ticked (Legal & Docs), or a long text at its limit', 'Go to Validations; then untick FTP and shorten the text.',
  'Row "Shared via FTP: remember to include the full texts / legal documents" shown as passed (a reminder, never blocks); it disappears without FTP and long texts.', 'Medium')
t('T54', 'FINAL238', '238.5', 'Podcast - Season 1 / Episode 1', R, 'Podcast media file, Season 1, Episode 1, no podcast visual', 'Look under Season / Episode on Metadata; go to Validations; attach the podcast visual on the Info tab; Validations again. Try Season 1, Episode 2.',
  'Amber hint under Season / Episode: the first episode needs the podcast visual. Row "Podcast visual attached (first episode: Season 1, Episode 1)" fails until the visual is attached, then passes. Episode 2: no visual needed.', 'High')

# ---------------------------------------------------------------- notifications (question, no change)
t('New', 'No change', '', 'Notifications', B, 'Request whose Contact (Official DG/Agency) and Contact (Contractor) are other people (not you)', 'Submit it; as administrator set Pending, then Approved.',
  'The requester and the Central Deposit mailbox get the e-mails; the two contacts get none (nothing changed in the flows).', 'Medium')

# ---------------------------------------------------------------- regression of the three versions together
t('T53', 'FINAL238-240', '238.1, 238.4, 239.1, 239.4, 240.1, 240.2', 'Regression', B, 'Video request', 'Create the request, add a media file, fill all tabs (producer text, thumbnail, dates), validate, Save Media, submit; as administrator approve with the Message Center open; preview and print the PDF.',
  'Whole flow works end to end; producer, thumbnail, Beluga reference and dates correct in the PDF.', 'High')
t('T54', 'FINAL238-240', '238.5, 238.9, 239.1, 239.4', 'Regression', B, 'Podcast request (Season 1, Episode 1)', 'Same flow as above, with the podcast visual attached.',
  'Whole flow works end to end; producer text and Beluga reference correct in the PDF.', 'High')
t('T52', 'FINAL238-240', '238.1, 238.3, 238.7, 239.1', 'Regression', B, 'Photo request created with an external account', 'Same flow as above.',
  'Whole flow works end to end; contacts by account type; Photo producer (DG/Agency) and photographer unchanged; case texts and PDF correct.', 'Medium')

N = len(T); last = N + 1
ID = {i: f'R{i:02d}' for i in range(1, N + 1)}
def ids_for(pred): return ', '.join(ID[i] for i, row in enumerate(T, 1) if pred(row))
def keys(row): return [k.strip() for k in row[2].split(',') if k.strip()]
missing = [k for k in CHG if not ids_for(lambda row, k=k: k in keys(row))]
assert not missing, f'changes without a retest: {missing}'
assert all(k in CHG for row in T for k in keys(row)), 'unknown change key'

wb = Workbook()
# ---------------------------------------------------------------- Summary
s = wb.active; s.title = 'Summary'
s['A1'] = 'AV Central Deposit - Retest plan, round 2'; s['A1'].font = Font(name='Arial', size=14, bold=True, color=NAVY)
s['A2'] = 'Covers every change of the last three app versions (FINAL238, FINAL239, FINAL240), made from the feedback of 23-24 Nov 2026. App to test: FINAL240.'; s['A2'].font = BASE
s['A3'] = 'Column "From test" = the ID in the round-1 file (T1 = test 1). The Changes sheet lists each change with the retests that cover it.'; s['A3'].font = GREY
for i, h in enumerate(['Result', 'Count', '% of retests'], 1):
    c = s.cell(row=5, column=i, value=h); c.fill = HEAD; c.font = WHITE; c.border = BOX
for r, res in enumerate(RESULTS, 6):
    s.cell(row=r, column=1, value=res)
    if res == 'Not run':
        s.cell(row=r, column=2, value=f'=COUNTA(Retests!A2:A{last})-SUM(B6:B8)')
    else:
        s.cell(row=r, column=2, value=f'=COUNTIF(Retests!L2:L{last},"{res}")')
    s.cell(row=r, column=3, value=f'=IF(COUNTA(Retests!A2:A{last})=0,0,B{r}/COUNTA(Retests!A2:A{last}))').number_format = '0%'
    for col in (1, 2, 3): s.cell(row=r, column=col).border = BOX; s.cell(row=r, column=col).font = BASE
s.cell(row=10, column=1, value='Total').font = BOLD; s.cell(row=10, column=2, value=f'=COUNTA(Retests!A2:A{last})').font = BOLD
s.cell(row=11, column=1, value='High priority not passed').font = BOLD
s.cell(row=11, column=2, value=f'=COUNTIFS(Retests!K2:K{last},"High",Retests!L2:L{last},"<>Pass")').font = BOLD
# results per version
for i, h in enumerate(['Version', 'Retests', 'Passed'], 1):
    c = s.cell(row=13, column=i, value=h); c.fill = HEAD; c.font = WHITE; c.border = BOX
for r, ver in enumerate(['FINAL238', 'FINAL239', 'FINAL240', 'FINAL238-240'], 14):
    s.cell(row=r, column=1, value=ver + (' (regression)' if ver == 'FINAL238-240' else ''))
    s.cell(row=r, column=2, value=f'=COUNTIF(Retests!C2:C{last},"{ver}")')
    s.cell(row=r, column=3, value=f'=COUNTIFS(Retests!C2:C{last},"{ver}",Retests!L2:L{last},"Pass")')
    for col in (1, 2, 3): s.cell(row=r, column=col).border = BOX; s.cell(row=r, column=col).font = BASE
lines = [('How to fill in', BOLD),
         ('In the Retests sheet fill only the light-yellow columns: Result (list: Pass, Not OK, Blocked, Not run), Date and Notes / evidence.', BASE),
         ('Example: Result = Not OK · Date = 28-11-2026 · Notes = "Clock tooltip says 3 days, the request is in Processing since 21-11".', BASE),
         ('This summary updates by itself.', BASE),
         ('', BASE),
         ('Known, by design', BOLD),
         ('- Date filters of Request Management and Export keep the short date format (too narrow for the month name).', BASE),
         ('- The request number format does not change (26-0006); only the PDF file name starts with the request date.', BASE),
         ('- The Thumbnail is not copied by "Copy from previous media item" (each video has its own).', BASE),
         ('- Notifications: no flow was changed; the contacts were not notified before either (' + ids_for(lambda row: row[3] == 'Notifications') + ' confirms it).', BASE)]
for i, (line, f) in enumerate(lines, 19):
    s.cell(row=i, column=1, value=line).font = f
s.column_dimensions['A'].width = 30; s.column_dimensions['B'].width = 12; s.column_dimensions['C'].width = 14

# ---------------------------------------------------------------- Retests
w = wb.create_sheet('Retests')
cols = ['ID', 'From test', 'Version', 'Area', 'Role', 'Preconditions', 'Steps', 'Expected result', 'Feedback received (round 1)', 'Tester', 'Priority', 'Result', 'Date', 'Notes / evidence']
widths = [7, 10, 13, 22, 16, 32, 42, 58, 40, 11, 9, 11, 12, 36]
for i, (h, wd) in enumerate(zip(cols, widths), 1):
    c = w.cell(row=1, column=i, value=h); c.fill = HEAD; c.font = WHITE; c.alignment = Alignment(wrap_text=True, vertical='center'); c.border = BOX
    w.column_dimensions[get_column_letter(i)].width = wd
for r, (frm, ver, ck, area, role, pre, steps, exp, pri) in enumerate(T, 2):
    fb = ' / '.join(FB[k.strip()] for k in frm.split(','))
    vals = [ID[r - 1], frm, ver, area, role, pre, steps, exp, fb, 'Bernardo', pri, 'Not run', None, '']
    for i, v in enumerate(vals, 1):
        c = w.cell(row=r, column=i, value=v); c.alignment = WRAP; c.border = BOX
        c.font = GREY if i == 9 else BASE
        if i in (12, 13, 14): c.fill = INPUT
    w.cell(row=r, column=13).number_format = 'dd-mm-yyyy'
dv = DataValidation(type='list', formula1='"' + ','.join(RESULTS) + '"', allow_blank=True); w.add_data_validation(dv); dv.add(f'L2:L{last}')
dv2 = DataValidation(type='list', formula1='"High,Medium,Low"', allow_blank=True); w.add_data_validation(dv2); dv2.add(f'K2:K{last}')
for val, color in (('Pass', 'D9F2E3'), ('Not OK', 'FBD9D9'), ('Blocked', 'FFE8B3')):
    w.conditional_formatting.add(f'L2:L{last}', CellIsRule(operator='equal', formula=[f'"{val}"'], fill=PatternFill('solid', fgColor=color)))
w.freeze_panes = 'E2'; w.auto_filter.ref = f'A1:N{last}'

# ---------------------------------------------------------------- Changes (coverage of the three versions)
c_ = wb.create_sheet('Changes')
hdr = ['Version', 'Change', 'Retest IDs', 'Round-1 feedback answered']
for i, (h, wd) in enumerate(zip(hdr, [12, 90, 26, 22]), 1):
    c = c_.cell(row=1, column=i, value=h); c.fill = HEAD; c.font = WHITE; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical='center')
    c_.column_dimensions[get_column_letter(i)].width = wd
r = 2; prev = None
for k, (ver, text) in CHG.items():
    if ver != prev:
        c = c_.cell(row=r, column=1, value=ver); c.font = BOLD
        for i in range(1, 5): c_.cell(row=r, column=i).fill = SUB; c_.cell(row=r, column=i).border = BOX
        r += 1; prev = ver
    rows = [row for row in T if k in keys(row)]
    fb = sorted({x.strip() for row in rows for x in row[0].split(',') if x.strip() not in ('New', 'T52')}, key=lambda x: int(x[1:]))
    for i, v in enumerate([k, text, ids_for(lambda row, k=k: k in keys(row)), ', '.join(fb)], 1):
        c = c_.cell(row=r, column=i, value=v); c.font = BASE; c.alignment = WRAP; c.border = BOX
    r += 1
c_.cell(row=r + 1, column=1, value='Also retested: ' + ids_for(lambda row: not keys(row)) + ' (round-1 test not run, and the notifications question: no app change).').font = GREY

# ---------------------------------------------------------------- Feedback map
m = wb.create_sheet('Feedback map')
CH = [('T1', 'Pass (with comments)'), ('T4', 'Not OK'), ('T17', 'Blocked'), ('T19', 'Blocked'), ('T23', 'Blocked'), ('T27', 'Not run'),
      ('T34', 'Blocked'), ('T43', 'Pass (with comment)'), ('T53', 'Blocked'), ('T54', 'Not run (with comments)'), ('New', '-')]
hdr = ['Round-1 test', 'Round-1 result', 'Feedback received', 'Fixed in', 'Retest IDs']
for i, (h, wd) in enumerate(zip(hdr, [12, 20, 70, 22, 26]), 1):
    c = m.cell(row=1, column=i, value=h); c.fill = HEAD; c.font = WHITE; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical='center')
    m.column_dimensions[get_column_letter(i)].width = wd
for r, (k, res) in enumerate(CH, 2):
    rows = [row for row in T if k in [x.strip() for x in row[0].split(',')]]
    vers = sorted({row[1] for row in rows if row[1] in ('FINAL238', 'FINAL239', 'FINAL240')}) or [rows[0][1]]
    for i, v in enumerate([k, res, FB[k], ', '.join(vers), ids_for(lambda row, k=k: k in [x.strip() for x in row[0].split(',')])], 1):
        c = m.cell(row=r, column=i, value=v); c.font = BASE; c.alignment = WRAP; c.border = BOX

# ---------------------------------------------------------------- Prerequisites
p = wb.create_sheet('Prerequisites')
thumb = ids_for(lambda row: '240.2' in keys(row) or '240.1' in keys(row))
rows = [('Where', 'What', 'Settings', 'Needed for', 'Done?'),
        ('SharePoint', 'Column ThumbnailTimecode on AV-CD-Mediafiles (FINAL240)', 'Single line of text, name exactly ThumbnailTimecode (no space)', thumb, 'Yes (created 27-11-2026)'),
        ('Studio', 'Refresh the data source', 'Open FINAL240 > Data > AV-CD-Mediafiles > Refresh; App Checker without formula errors (old performance warnings may remain)', 'All', ''),
        ('Studio', 'Publish', 'Save and publish FINAL240 (it contains FINAL238 and FINAL239); testers reload the app', 'All', ''),
        ('Accounts', 'One external and one EC staff account', 'External: e-mail with ext.ec.europa.eu or name ending "-EXT)"', ids_for(lambda row: '238.1' in keys(row) and ('xternal' in row[5] or 'EC staff' in row[5])), ''),
        ('Accounts', 'One REQUESTOR and one ADMINISTRATOR', 'Two people (or two sessions) to exchange messages', ids_for(lambda row: '239.2' in keys(row) or '239.3' in keys(row)), ''),
        ('Data', 'A Video or Podcast saved before the update', 'With a producer picked from the old contact list', ids_for(lambda row: row[3] == 'Producer - files saved before'), ''),
        ('Power Automate', 'No change', 'Flows unchanged (AVCD_SavePrintPDF and the notification flows)', '-', '')]
for r, row in enumerate(rows, 1):
    for i, v in enumerate(row, 1):
        c = p.cell(row=r, column=i, value=v); c.border = BOX; c.alignment = WRAP
        c.font = WHITE if r == 1 else BASE
        if r == 1: c.fill = HEAD
for i, wd in enumerate([16, 44, 70, 30, 22], 1): p.column_dimensions[get_column_letter(i)].width = wd
wb.save(OUT); print(OUT, N, 'retests;', len(CHG), 'changes covered')
