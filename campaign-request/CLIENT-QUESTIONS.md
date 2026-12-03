# Campaign Request Form: questions for the client

Purpose: confirm what the app must do before we connect real data and finish the build.
Each block says what we assumed so far, so the client can simply confirm or correct.

## 1. Goal and context
1. What problem does this app solve today? How are campaign requests handled now (email, Excel, forms)?
2. What does success look like? (fewer emails, faster approval, better reporting, audit trail)
3. Which organisation or department owns the process, and who is the business owner who signs off on scope?
4. Is this for one DG only (assumed DG COMM) or for several DGs and agencies?
5. Roughly how many requests per month, and how many people will use the app?
6. Is there a deadline or a campaign calendar that drives the go live date?

## 2. Users and roles
7. Who are the user types? We assumed: requester, reviewer or approver, contractor, administrator.
8. Does a requester only see their own requests, or also those of their unit?
9. Who reviews and approves requests? One person, a team, or a chain of approvals?
10. Does the contractor use the app, or only receive information by email?
11. Who maintains reference lists (contractors, DG and units, choice values)?
12. Do we need delegation, for example a colleague acting while the requester is away?

## 3. Request form
13. Is the simplified form (5 sections) the final scope, or will there be a full version with "Strategic fit" and a sixth section? The My requests sample data mentions 6 sections.
14. Which fields are truly mandatory? We assumed: title, lead, DG/Unit, primary objective, dates, outcome, engaged views, new subscribers, age ranges, languages, countries and both acknowledgements.
15. Is "New Subscribers as secondary objective" really always on for paid campaigns, and can it ever be changed?
16. Should dates be validated (end after start, start not in the past, minimum lead time before launch)?
17. Is the budget a hard cap, an estimate, or linked to a budget line? Is there an approval threshold by amount?
18. Are KPI targets numbers only? Should the app suggest benchmarks or flag unrealistic targets?
19. What lists of values are needed: objectives, age ranges, gender, languages, countries? We used 24 EU languages and EU27 plus "All EU27".
20. What file types and size limits apply to attachments? We assumed up to 10 files of 10 MB. Are attachments mandatory?
21. What is the exact legal wording of the two acknowledgements (unlisted videos, comments disabled)? Can they change per campaign?
22. Are there fields we are missing, or fields on the form that nobody uses?

## 4. Statuses and workflow
23. Please confirm the status list and the transitions. We assumed: Draft, Submitted, Under review, Changes requested, Approved, Rejected, Live, Closed.
24. Who can move a request from each status to the next, and what triggers it (manual, date reached, contractor action)?
25. Can a submitted request be edited, withdrawn or cancelled? Under which conditions?
26. When changes are requested, does the requester edit the same request, and is the previous version kept?
27. Are there service levels, such as review within X working days, reminders or escalations?
28. What happens after approval? Who sets up the campaign, who confirms it went live, and who closes it?
29. Is the contractor's final report uploaded in the app, and what closes the request?

## 5. Notifications and history
30. Who must be notified at each step, and through which channel (email, Teams, in app)?
31. Is a history of actions (who, what, when, comment) required for audit? For how long must it be kept?
32. Should reviewers be able to comment on a request, and are comments visible to the requester and the contractor?

## 6. My requests and management views
33. Is the My requests screen enough for requesters? What do reviewers and administrators need: a queue, a dashboard, an export?
34. Which filters and columns matter most? Is the period filter "Last 6 months" the right default?
35. Do you need reports or KPIs (requests per DG, approval time, budget per period, targets versus actuals)?
36. Should drafts expire or be deleted automatically after some time?
37. Should the app show a read only detail page for a submitted request? Today the arrow on submitted rows is a placeholder.

## 7. Data, integrations and technology
38. Where must data be stored? We assumed three SharePoint lists: CampaignRequests, Contractors, RequestHistory. Is Dataverse an option?
39. Which SharePoint site or environment should host them, and who owns it?
40. Is Power Automate allowed for notifications and writing history? Who maintains the flows?
41. Do we need to connect to other systems: YouTube or Google Ads, budget or finance tools, contract databases, HR directory for the campaign lead?
42. Is a licence for premium connectors available if needed?
43. Where do attachments live (SharePoint library, per request folder), and what are the retention and access rules?

## 8. Security, compliance and accessibility
44. Does the data include personal data or sensitive information? Is a data protection assessment required?
45. Which security rules apply (access by DG, row level permissions, audit logs)?
46. Is there an accessibility standard to meet, and which languages must the interface support? Today it is English only.
47. Are there branding or design guidelines that replace the current colour palette?

## 9. Rollout and support
48. Which devices will be used (desktop only, tablet, mobile)? The app is built for 1366 by 768.
49. Is there a pilot group before general release? Who tests and signs off?
50. Who trains users and who supports them after go live?
51. Is there existing data to migrate from current requests?
52. How will change requests be handled once the app is live?

## 10. Priorities
53. Which features are must have for version 1 and which can wait?
54. What is the single biggest risk or concern the client has about this project?

## Assumptions to confirm (from the current build)
* Requests are saved only in a local collection, not in SharePoint yet.
* The Submit button needs General, Objectives and KPIs, Audience and Delivery complete. Attachments are optional.
* Delivery only requires both acknowledgements, and a contractor when the contractor toggle is on.
* Request IDs follow the pattern CR0001 and grow by one.
* The sample rows on My requests are demo data and will be removed.
