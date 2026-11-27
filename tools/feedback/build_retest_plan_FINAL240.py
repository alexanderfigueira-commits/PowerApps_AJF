#!/usr/bin/env python3
"""Retest plan for Bernardo, round 2: his feedback of 23-24 Nov 2026 on the FINAL237 test plan, fixed in FINAL238-240
(tested on FINAL240). Same columns as the file he filled, plus the round-1 test and the feedback it answers."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter
OUT = '/home/user/PowerApps_AJF/docs/testing/AV-CD-Retest-Plan-FINAL240.xlsx'
NAVY = '00126B'; HEAD = PatternFill('solid', fgColor=NAVY); WHITE = Font(bold=True, color='FFFFFF', name='Arial', size=10)
BASE = Font(name='Arial', size=10); BOLD = Font(name='Arial', size=10, bold=True); GREY = Font(name='Arial', size=9, color='5A6070')
INPUT = PatternFill('solid', fgColor='FFF8DC')
thin = Side(style='thin', color='C8CDD7'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical='top')
R, A, B = 'REQUESTOR', 'ADMINISTRATOR', 'REQUESTOR / ADMINISTRATOR'
RESULTS = ['Pass', 'Not OK', 'Blocked', 'Not run']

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
    'T53': 'Video: Publication end date should not be mandatory; Producer (DG/Agency) should be open text, not a contact list; add an open text field "Thumbnail (00:00:00)".',
    'T54': 'Podcast: show the maximum characters in the description; FTP case in the checklist; Producer open text; Season 1 / Episode 1 refused by the validation until erased.',
    'New': 'Question raised after round 1: are the contacts (Official / Contractor) notified?',
    'T52': 'Passed in round 1; re-run because shared parts changed.',
}
T = []  # (from, area, role, pre, steps, expected, priority)
def t(*a): T.append(a)

# ---------------------------------------------------------------- request page and list (T1)
t('T1', 'New Request - description', R, 'Request Management > New request',
  'Look at the empty Request description; then type (or paste) a long text until it stops.',
  'Hint text ends with "(maximum 500 characters)"; from 400 characters the label reads "Request description (n / 500)"; typing stops at 500 and the label turns red.', 'High')
t('T1', 'New Request - layout', R, 'Any request page', 'Look at the "Request Management" button at the top left.',
  'Text complete, not cut.', 'Low')
t('T1', 'Request Management - clock icon', B, 'Requests in Draft, Processing, Pending and Approved',
  'Hover the clock icon of each row.',
  'Tooltip "<status> for N days (since dd-mm-yyyy)" (hours when under one day): Draft since created, Processing since submitted, Pending / Approved / Rejected since the decision. Icon amber after 7 days or more in Processing or Pending, grey when Approved or Rejected, blue otherwise.', 'Medium')

# ---------------------------------------------------------------- contacts (T4)
t('T4', 'New Request - contacts', R, 'External account (e-mail with ext.ec.europa.eu, or name ending "-EXT)")',
  'Request Management > New request; look at both contacts.',
  'Your name is selected in Contact (Contractor); Contact (Official DG/Agency) is empty and must be picked before submitting.', 'High')
t('T4', 'New Request - contacts', B, 'EC staff account (not external)', 'Request Management > New request.',
  'Your name is selected in Contact (Official DG/Agency); Contact (Contractor) is empty (optional).', 'High')
t('T4', 'New Request - contacts', R, 'External account, new request', 'Pick the official, Save draft, go back and reopen the request.',
  'Both contacts saved as shown on screen (official = the person picked, contractor = you); nothing added back.', 'High')

# ---------------------------------------------------------------- new messages (T17, T19)
t('T19', 'Dashboard - new messages', A, 'As REQUESTOR, send a message in the Message Center of a submitted request',
  'As ADMINISTRATOR open the Administrator dashboard; find the request; hover its notes icon.',
  'Icon red and bold; tooltip starts with "1 new message", then the last message.', 'High')
t('T19', 'Dashboard - new messages', R, 'As ADMINISTRATOR, send a message in the Message Center of the request',
  'As REQUESTOR open the Requestor dashboard; hover the notes icon of the request.',
  'Icon red; tooltip starts with "1 new message".', 'High')
t('T19', 'Request Management - new messages', B, 'Requests with and without unread messages from the other side',
  'Open Request Management; look at and hover the notes icon of each row.',
  'Red and bold only where the other side wrote messages nobody has read yet; tooltip starts with "N new message(s)"; other rows unchanged.', 'High')
t('T17', 'Message Center - NEW tag', B, 'Request with unread messages from the other side', 'Open the request > Message Center.',
  'The unread messages carry a red "NEW" tag; your own messages never do.', 'High')
t('T17', 'New messages - read', B, 'After the previous test', 'Close the Message Center; go back to the dashboard and to Request Management.',
  'The notes icon of that request is no longer red (the messages are now read).', 'High')
t('T19', 'New messages - own messages', B, 'Request where only you wrote messages', 'Look at its notes icon on the dashboard and in Request Management.',
  'Not red: your own messages never count as new.', 'Medium')
t('T17', 'Message Center - live', B, 'Two users, Message Center open on the same request', 'The other user sends a message.',
  'It appears after the automatic refresh, with the NEW tag.', 'Low')

# ---------------------------------------------------------------- dates (T23)
t('T23', 'Date pickers - format', R, 'Media file of each type (Info and Metadata tabs)', 'Pick a date in each date field.',
  'Date shown with the month name (e.g. Tue, Nov 24, 2026; the order follows the browser language), never ambiguous; text size 13.', 'High')
t('T23', 'Date pickers - reading mode', B, 'Media file opened in reading mode (submitted request, or administrator view)', 'Look at the date fields.',
  'Dates shown as "24 Nov 2026"; an empty date shows "Not provided".', 'High')
t('T23', 'Date filters', B, 'Request Management and Export', 'Look at the From / To date filters.',
  'Known, by design: the filters keep the short format (too narrow for the month name).', 'Low')

# ---------------------------------------------------------------- media list (T27, not run)
t('T27', 'Media list', A, 'Request with one Ready and one incomplete media file', 'Look at the APPROVED column; hover the incomplete one.',
  'Ready: box can be ticked. Incomplete: box empty, disabled, tooltip explains why.', 'High')

# ---------------------------------------------------------------- legal & docs (T34)
t('T34', 'Legal & Docs - case texts', R, 'Media file > Legal & Docs (try a Photo, a Video and a Podcast)', 'Pick Case 1 to Case 6 one by one; read the box under the cases.',
  'Case 1 "Signed framework contract *"; Case 2 "Signed direct contract"; Case 3 "Signed low value contract"; Case 4 "Signed assignment of rights"; Case 5 "Signed licence agreement"; Case 6 "Declaration that the photo / video / podcast has been produced in execution of his/her duties" (type of the file). Text not cut.', 'High')
t('T34', 'Legal & Docs - attachments', R, 'Case 2, 3, 4 or 5 with its box ticked, no file, FTP option not ticked', 'Look at Attachments; go to Validations; then tick the FTP option.',
  'Attachments "*" with yellow border; "Legal annexes and supporting documents attached" fails ("Case 1, or a ticked signed contract, assignment or licence (Cases 2-5), needs its documents..."); with FTP ticked it passes.', 'High')
t('T34', 'Legal & Docs - Case 6', R, 'Case 6 with the declaration ticked, no file', 'Look at Attachments; go to Validations.',
  'Attachments optional; the row passes (the tick is the declaration itself, no document needed).', 'High')
t('T34', 'Legal & Docs - other boxes', R, 'Case 2-6, box under the case not ticked', 'Tick music + music licence provided, model release provided, pre-existing provided, subtitles.',
  'None of them makes the attachment mandatory (the music rule "if music used -> documentation provided" still applies).', 'Medium')

# ---------------------------------------------------------------- print (T43)
t('T43', 'Print - Beluga reference', B, 'Request with Photo, Video and Podcast media files; one with a Beluga reference, one without', 'Preview Print (2 per page, then "Print full descriptions").',
  '"Beluga reference" row on every media file; "Not provided" (grey) when empty; nothing over the footer.', 'Medium')

# ---------------------------------------------------------------- video (T53)
t('T53', 'Video - publication end date', R, 'Video media file > Metadata', 'Leave Publication end date empty; go to Validations. Then set it earlier than the start date.',
  'Empty: no "*", no yellow border, no failed row. Earlier than start: "Publication end date not earlier than start date" fails. Same on a Podcast; Photo publication dates (Info tab) stay optional.', 'High')
t('T53, T54', 'Producer (DG/Agency) - free text', R, 'Video and Podcast media files > Metadata', 'Leave Producer (DG/Agency) empty, go to Validations; type e.g. "DG COMM", Save Media, reopen the media file.',
  'Free text box (no contact list). Empty: yellow border and "Producer (DG/Agency) provided (Video / Podcast)" fails. Typed: row passes; the text is kept after reopening and printed in the PDF.', 'High')
t('T53', 'Producer - files saved before', B, 'Video or Podcast media file saved before this update with a producer picked from the list', 'Open it; Preview Print.',
  'The producer picked before shows in the box and in the PDF.', 'Medium')
t('T53', 'Video - Thumbnail (00:00:00)', R, 'Video media file > Metadata', 'Type 1:23 in "Thumbnail (00:00:00)"; go to Validations; then type 00:01:23; then empty it.',
  '"1:23": red border, hint "Use hh:mm:ss, e.g. 00:01:23" and "Thumbnail time is hh:mm:ss (Video, optional)" fails. "00:01:23": normal border, row passes. Empty: passes (optional). The box does not exist for Photo or Podcast.', 'High')
t('T53', 'Video - Thumbnail saved and printed', B, 'Video media file with Thumbnail 00:01:23', 'Save Media; reopen the media file; Preview Print in both modes.',
  'Value kept after reopening; the PDF shows "Thumbnail  00:01:23" under the Beluga reference; a Video without it shows "Not provided".', 'High')

# ---------------------------------------------------------------- podcast (T54)
t('T54', 'Podcast - character limits', R, 'Podcast media file', 'Look at the empty Description of the podcast, Summary of the episode, Script and Credits boxes.',
  'Each hint text states its maximum (500 or 255 characters).', 'Medium')
t('T54', 'Validations - FTP reminder', R, 'Media file with the FTP option ticked (Legal & Docs), or a long text at its limit', 'Go to Validations; then untick FTP and shorten the text.',
  'Row "Shared via FTP: remember to include the full texts / legal documents" shown as passed (a reminder, never blocks); it disappears without FTP and long texts.', 'Medium')
t('T54', 'Podcast - Season 1 / Episode 1', R, 'Podcast media file, Season 1, Episode 1, no podcast visual', 'Look under Season / Episode on Metadata; go to Validations; attach the podcast visual on the Info tab; Validations again. Try Season 1, Episode 2.',
  'Amber hint under Season / Episode: the first episode needs the podcast visual. Row "Podcast visual attached (first episode: Season 1, Episode 1)" fails until the visual is attached, then passes. Episode 2: no visual needed.', 'High')

# ---------------------------------------------------------------- notifications (question)
t('New', 'Notifications', B, 'Request whose Contact (Official DG/Agency) and Contact (Contractor) are other people (not you)', 'Submit it; as administrator set Pending, then Approved.',
  'The requester and the Central Deposit mailbox get the e-mails; the two contacts get none (as today, nothing changed in the flows).', 'Medium')

# ---------------------------------------------------------------- regression
t('T53', 'Regression', B, 'Video request', 'Create the request, add a media file, fill all tabs (producer text, thumbnail, dates), validate, Save Media, submit; as administrator approve with the Message Center open; preview and print the PDF.',
  'Whole flow works end to end; producer, thumbnail, Beluga reference and dates correct in the PDF.', 'High')
t('T54', 'Regression', B, 'Podcast request (Season 1, Episode 1)', 'Same flow as above, with the podcast visual attached.',
  'Whole flow works end to end; producer text and Beluga reference correct in the PDF.', 'High')
t('T52', 'Regression', B, 'Photo request created with an external account', 'Same flow as above.',
  'Whole flow works end to end; contacts by account type; case texts and PDF correct.', 'Medium')

N = len(T); last = N + 1
wb = Workbook()

# ---------------------------------------------------------------- Summary
s = wb.active; s.title = 'Summary'
s['A1'] = 'AV Central Deposit - Retest plan, round 2'; s['A1'].font = Font(name='Arial', size=14, bold=True, color=NAVY)
s['A2'] = 'Retests of the feedback of 23-24 Nov 2026 (round 1). App to test: FINAL240 (published after the prerequisites).'; s['A2'].font = BASE
s['A3'] = 'Column "From test" = the ID in the round-1 file (T1 = test 1). The Feedback map sheet shows what changed for each comment.'; s['A3'].font = GREY
for i, h in enumerate(['Result', 'Count', '% of retests'], 1):
    c = s.cell(row=5, column=i, value=h); c.fill = HEAD; c.font = WHITE; c.border = BOX
for r, res in enumerate(RESULTS, 6):
    s.cell(row=r, column=1, value=res)
    if res == 'Not run':
        s.cell(row=r, column=2, value=f'=COUNTA(Retests!A2:A{last})-SUM(B6:B8)')
    else:
        s.cell(row=r, column=2, value=f'=COUNTIF(Retests!K2:K{last},"{res}")')
    s.cell(row=r, column=3, value=f'=IF(COUNTA(Retests!A2:A{last})=0,0,B{r}/COUNTA(Retests!A2:A{last}))').number_format = '0%'
    for col in (1, 2, 3): s.cell(row=r, column=col).border = BOX; s.cell(row=r, column=col).font = BASE
s.cell(row=10, column=1, value='Total').font = BOLD; s.cell(row=10, column=2, value=f'=COUNTA(Retests!A2:A{last})').font = BOLD
s.cell(row=11, column=1, value='High priority not passed').font = BOLD
s.cell(row=11, column=2, value=f'=COUNTIFS(Retests!J2:J{last},"High",Retests!K2:K{last},"<>Pass")').font = BOLD
lines = [('How to fill in', BOLD),
         ('In the Retests sheet fill only the light-yellow columns: Result (list: Pass, Not OK, Blocked, Not run), Date and Notes / evidence.', BASE),
         ('Example: Result = Not OK · Date = 28-11-2026 · Notes = "Clock tooltip says 3 days, the request is in Processing since 21-11".', BASE),
         ('This summary updates by itself.', BASE),
         ('', BASE),
         ('Known, by design', BOLD),
         ('- Date filters of Request Management and Export keep the short date format (too narrow for the month name).', BASE),
         ('- The request number format does not change (26-0006); only the PDF file name starts with the request date.', BASE),
         ('- Notifications: no flow was changed; the contacts were not notified before either (retest R31 confirms it).', BASE)]
for i, (line, f) in enumerate(lines, 13):
    s.cell(row=i, column=1, value=line).font = f
s.column_dimensions['A'].width = 30; s.column_dimensions['B'].width = 12; s.column_dimensions['C'].width = 14

# ---------------------------------------------------------------- Retests
w = wb.create_sheet('Retests')
cols = ['ID', 'From test', 'Area', 'Role', 'Preconditions', 'Steps', 'Expected result', 'Feedback received (round 1)', 'Tester', 'Priority', 'Result', 'Date', 'Notes / evidence']
widths = [7, 10, 22, 16, 32, 42, 58, 40, 11, 9, 11, 12, 36]
for i, (h, wd) in enumerate(zip(cols, widths), 1):
    c = w.cell(row=1, column=i, value=h); c.fill = HEAD; c.font = WHITE; c.alignment = Alignment(wrap_text=True, vertical='center'); c.border = BOX
    w.column_dimensions[get_column_letter(i)].width = wd
for r, (frm, area, role, pre, steps, exp, pri) in enumerate(T, 2):
    fb = ' / '.join(FB[k.strip()] for k in frm.split(','))
    vals = [f'R{r-1:02d}', frm, area, role, pre, steps, exp, fb, 'Bernardo', pri, 'Not run', None, '']
    for i, v in enumerate(vals, 1):
        c = w.cell(row=r, column=i, value=v); c.alignment = WRAP; c.border = BOX
        c.font = GREY if i == 8 else BASE
        if i in (11, 12, 13): c.fill = INPUT
    w.cell(row=r, column=12).number_format = 'dd-mm-yyyy'
dv = DataValidation(type='list', formula1='"' + ','.join(RESULTS) + '"', allow_blank=True); w.add_data_validation(dv); dv.add(f'K2:K{last}')
dv2 = DataValidation(type='list', formula1='"High,Medium,Low"', allow_blank=True); w.add_data_validation(dv2); dv2.add(f'J2:J{last}')
for val, color in (('Pass', 'D9F2E3'), ('Not OK', 'FBD9D9'), ('Blocked', 'FFE8B3')):
    w.conditional_formatting.add(f'K2:K{last}', CellIsRule(operator='equal', formula=[f'"{val}"'], fill=PatternFill('solid', fgColor=color)))
w.freeze_panes = 'D2'; w.auto_filter.ref = f'A1:M{last}'

# ---------------------------------------------------------------- Feedback map
m = wb.create_sheet('Feedback map')
CHANGES = [
    ('T1', 'Pass (with comments)', 'Request description limited to 500 with a counter; "Request Management" button no longer cut; clock icon shows the time in the current status.'),
    ('T4', 'Not OK', 'Contacts by account type: external account (ext.ec.europa.eu or "-EXT)") pre-selected as Contractor, EC staff as Official.'),
    ('T17', 'Blocked', 'Message Center: unread messages tagged NEW.'),
    ('T19', 'Blocked', 'Notes icon red (and bold) on both dashboards and in Request Management while the other side has unread messages; tooltip "N new message(s)".'),
    ('T23', 'Blocked', 'Media file dates with the month name; reading mode "24 Nov 2026".'),
    ('T27', 'Not run', 'No change: run it.'),
    ('T34', 'Blocked', 'Box texts per case as requested; Cases 2-5 ticked need the documents (or FTP); Case 6 is the declaration (no document).'),
    ('T43', 'Pass (with comment)', 'Beluga reference printed for every media file ("Not provided" when empty).'),
    ('T53', 'Blocked', 'Publication end date optional; Producer (DG/Agency) free text for Video and Podcast; optional "Thumbnail (00:00:00)" for Video, checked hh:mm:ss, saved and printed.'),
    ('T54', 'Not run (with comments)', 'Maximums in the hint texts; FTP reminder row in Validations; Producer free text; clearer Season 1 / Episode 1 rule with a hint.'),
    ('New', '-', 'Notifications checked in the flows: only the requester, assignees and the Central Deposit mailbox; contacts are not notified.'),
]
hdr = ['Round-1 test', 'Round-1 result', 'Feedback received', 'What changed', 'Retest IDs']
for i, (h, wd) in enumerate(zip(hdr, [12, 18, 60, 70, 22]), 1):
    c = m.cell(row=1, column=i, value=h); c.fill = HEAD; c.font = WHITE; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical='center')
    m.column_dimensions[get_column_letter(i)].width = wd
for r, (k, res, chg) in enumerate(CHANGES, 2):
    ids = ', '.join(f'R{j:02d}' for j, row in enumerate(T, 1) if k in [x.strip() for x in row[0].split(',')])
    for i, v in enumerate([k, res, FB[k], chg, ids], 1):
        c = m.cell(row=r, column=i, value=v); c.font = BASE; c.alignment = WRAP; c.border = BOX

# ---------------------------------------------------------------- Prerequisites
p = wb.create_sheet('Prerequisites')
rows = [('Where', 'What', 'Settings', 'Needed for', 'Done?'),
        ('SharePoint', 'Column ThumbnailTimecode on AV-CD-Mediafiles', 'Single line of text, name exactly ThumbnailTimecode (no space)', 'R26, R27, R32', 'Yes (created 27-11-2026)'),
        ('Studio', 'Refresh the data source', 'Open FINAL240 > Data > AV-CD-Mediafiles > Refresh; App Checker without formula errors (old performance warnings may remain)', 'All', ''),
        ('Studio', 'Publish', 'Save and publish FINAL240; testers reload the app', 'All', ''),
        ('Accounts', 'One external and one EC staff account', 'External: e-mail with ext.ec.europa.eu or name ending "-EXT)"', 'R04-R06, R34', ''),
        ('Accounts', 'One REQUESTOR and one ADMINISTRATOR', 'Two people (or two sessions) to exchange messages', 'R07-R13', ''),
        ('Data', 'A Video or Podcast saved before the update', 'With a producer picked from the old contact list', 'R25', ''),
        ('Power Automate', 'No change', 'Flows unchanged (AVCD_SavePrintPDF and the notification flows)', '-', '')]
for r, row in enumerate(rows, 1):
    for i, v in enumerate(row, 1):
        c = p.cell(row=r, column=i, value=v); c.border = BOX; c.alignment = WRAP
        c.font = WHITE if r == 1 else BASE
        if r == 1: c.fill = HEAD
for i, wd in enumerate([16, 38, 70, 16, 22], 1): p.column_dimensions[get_column_letter(i)].width = wd
wb.save(OUT); print(OUT, N, 'retests')
