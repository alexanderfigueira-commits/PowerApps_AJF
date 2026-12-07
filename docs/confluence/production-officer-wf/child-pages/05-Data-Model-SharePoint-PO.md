# Data Model SharePoint - PO

> Proposed changes to Mermaid's data. List names in brackets until we see the current Mermaid lists.

## 1. Mission Request list: `[current Mermaid MR list]`

New or changed columns (non financial):

| Column | Type | Notes |
|---|---|---|
| MRNumber | Text | MR-00000 format |
| MRSeq | Number | Sequence behind MRNumber, reset for the new contract |
| Contract | Lookup / Choice | Which contract the MR belongs to; needed because numbering restarts |
| AresRef | Text | Unless it must be restricted (G5) |
| WorkType | Choice | Final phase |
| CompletionPercent | Number | Phase 2b; calculated by the app or a flow |
| MissingSteps | Text | Phase 2b; drives the flag in the list view |

## 2. New list: `MR-Financials` 🔒 (proposed)

Kept in a **separate list with its own permissions**, readable only by the restricted group (BR-3, TR-2). One row per mission.

| Column | Type | Notes |
|---|---|---|
| MR | Lookup | Link to the mission |
| BasketOrder | Lookup | Link to `Basket-Orders` |
| Cost / EstimatedAmount | Currency | See G3 |
| ActualAmount | Currency | From the final invoice |
| DifferencePercent | Number | Calculated |
| InvoiceRef | Text | |
| InvoiceFile | Attachment | |
| CostEnteredOn | Date | Checks the 2 day rule |

## 3. New list: `Basket-Orders` 🔒 (proposed)

| Column | Type | Notes |
|---|---|---|
| Title | Text | Basket order reference |
| Contract | Text / Lookup | |
| AllocatedAmount | Currency | |
| StartDate, EndDate | Date | For the forecast |

## 4. Final phase: `Work-Type-Weights`

| Column | Type | Notes |
|---|---|---|
| WorkType | Choice | |
| Weight | Number 1–5 | Set by management |
