# Day-0 hypothesis: Fabrikam, procure to pay

*Expected output of prompt REQ-01-A on the Fabrikam Context Pack. Process names are plain names; map them to your project's business process catalog.*

## The likely to-be process

| # | Step in Dynamics 365 | What we're assuming | Confidence |
| --- | --- | --- | --- |
| 1 | Purchase requisition to purchase order, approved by value | Buyers raise POs from requisitions as in AX; approval limits per role exist | Medium |
| 2 | Product receipt against the purchase order, at Pune and the UK warehouse | Receipts are recorded when goods arrive. Today Pune keys paper delivery notes into AX later, so timing is unknown | **Low** |
| 3 | Vendor invoice entry, with India GST (GSTIN and tax split) captured at entry | Most Indian invoice corrections can be prevented at entry | Medium |
| 4 | Three-way matching; invoices within tolerance post without review | **Most invoice holds happen because product receipts are posted late.** Tolerances are not yet known | **Low** |
| 5 | Exceptions handled from a hold list, with buyers resolving price differences | Buyers are told about price holds today only when AP chases them | Medium |
| 6 | Non-PO invoices routed for approval by value | Limits per entity not yet known | Medium |
| 7 | Duplicate invoice check on vendor and invoice number | Supported in the RFP and by last year's double payment | High |
| 8 | Payment proposals and bank files per entity | Frequency and bank formats not yet known | Medium |
| 9 | Suppliers see invoice and payment status without emailing AP | Could be a portal or an AI agent; volume of queries unknown | Low |
| 10 | VAT and GST returns produced from the system per entity | Both returns are in scope; today they come from spreadsheets | Medium |

*Unsure:* matching strictness may differ between the UK and India. The presales notes say Priya and Ravi don't always agree, and some UK suppliers are on fixed-price contracts.

## The ten questions that would most change this design

| # | Question | Why it matters |
| --- | --- | --- |
| 1 | How long after goods arrive is the product receipt posted, at Pune and in the UK? | If receipts are late, fixing receiving matters more than any matching setting |
| 2 | What share of invoices on hold at month end are waiting for a receipt? | Tests the main hypothesis |
| 3 | When everything matches, does someone still release the invoice by hand? | Decides whether automatic posting is the target |
| 4 | What price and quantity tolerances would you accept, and do they differ by entity or contract? | Drives the matching policy and how many invoices post untouched |
| 5 | What are the non-PO approval limits in each entity, and who approves? | Sets up the approval workflow and audit trail |
| 6 | Which GST errors are fixed after posting today? | Shows which checks must happen at invoice entry |
| 7 | What made last year's duplicate payment possible? | Sets the duplicate rule, for example across both entities |
| 8 | How many supplier payment queries does AP handle, and how? | Sizes the case for a portal or an agent |
| 9 | How often are payment runs, and which bank formats are used? | Defines payment proposals and bank files per entity |
| 10 | How are the VAT and GST returns built today, step by step? | Shows what must come from the system to remove the spreadsheets |
