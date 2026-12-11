#!/usr/bin/env python3
"""FINAL241 on PRD_1 (production copy of 11/12/2026): the Message Center accepts new messages when a request is opened
from a dashboard (view-only mode). View-only locks the request data, not the conversation: a requestor (creator) or an
administrator can always write; the send button needs some text."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from payaml import App
app = App('prdNew'); RS = 'RequesDetailScreen'
OLD_IN = 'If(varViewOnly, DisplayMode.View, If((Coalesce(varCurrentRequest.ID, 0) > 0 And (varUserRole = "ADMINISTRATOR" Or Lower(varCurrentRequest.\'Created By\'.Email) = Lower(User().Email))), DisplayMode.Edit, DisplayMode.Disabled))'
OLD_BT = 'If(varViewOnly, DisplayMode.Disabled, If(IsBlank(Trim(NT_Input.Text)), DisplayMode.Disabled, DisplayMode.Edit))'
app.set(RS, 'NT_Input', 'DisplayMode', '// view-only (opened from a dashboard) locks the request data, not the Message Center\nIf(Coalesce(varCurrentRequest.ID, 0) > 0 And (varUserRole = "ADMINISTRATOR" Or Lower(varCurrentRequest.\'Created By\'.Email) = Lower(User().Email)), DisplayMode.Edit, DisplayMode.Disabled)', expect=OLD_IN)
app.set(RS, 'NT_BtnAdd', 'DisplayMode', '// view-only does not block messages; the button needs some text\nIf(IsBlank(Trim(NT_Input.Text)), DisplayMode.Disabled, DisplayMode.Edit)', expect=OLD_BT)
app.save()
import re, datetime
h = open('prdNew/Header.json', encoding='utf-8').read()
open('prdNew/Header.json', 'w', encoding='utf-8', newline='').write(re.sub(r'"LastSavedDateTimeUTC":"[^"]+"', '"LastSavedDateTimeUTC":"' + datetime.datetime.utcnow().strftime('%m/%d/%Y %H:%M:%S') + '"', h))
print('FINAL241 built')
