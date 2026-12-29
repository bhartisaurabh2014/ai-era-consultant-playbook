# Requirements register: P2P-01, Fabrikam

*Expected output of prompt REQ-04-A (or step 5 of the workshop-to-requirements skill) on transcript P2P-01 and the Context Pack. Also available as [CSV](06-requirements-register.csv).*

**Workshop:** Thursday 21 January 2027 · **Source:** 08-workshop-transcript-p2p-01.md · **Status:** Draft for review

## Requirements

| ID | Requirement | Business process | Raised by | Source | New or refines | Status |
| --- | --- | --- | --- | --- | --- | --- |
| REQ-P2P-006 | The system blocks a vendor invoice when the same vendor and invoice number already exist, in either legal entity. | Vendor invoices: duplicate check | Ravi Menon | 00:17:31 | Refines | Draft |
| REQ-P2P-007 | Non-PO invoices above £5,000 (UK) or ₹5,00,000 (India) are approved by the finance manager in the system, not by email. Below those limits, the budget holder approves. | Vendor invoices: non-PO approval | Priya Shah | 00:03:58 | Refines | Draft |
| REQ-P2P-008 | Indian vendor invoices capture the supplier GSTIN and calculate CGST, SGST or IGST correctly when the invoice is entered, so input tax credit isn't lost. | Vendor invoices: India GST | Ravi Menon | 00:09:31 | Refines | Draft |
| REQ-P2P-009 | UK VAT returns and India GST returns are produced from the system for each legal entity, with no spreadsheets in between. | Purchase tax returns | Priya Shah | 00:13:33 | Refines | Draft |
| REQ-P2P-010 | A weekly payment proposal is generated for each legal entity every Friday, with a BACS file for UK payments and the bank's upload format for India. | Vendor payments | Ravi Menon | 01:10:24 | Refines | Draft |
| REQ-P2P-011 | Suppliers can see the status of their invoices and the planned payment date without emailing AP. | Supplier enquiries | James Wood | 00:21:25 | Refines | Draft |
| REQ-P2P-014 | Vendor invoices that match the purchase order and product receipt within tolerance (2% on price, none on quantity) post without manual review. | Vendor invoices: matching | Ravi Menon | 00:44:10 | New | Draft |
| REQ-P2P-015 | Stores can record product receipts at the dock on a handheld device, on the day goods arrive. | Product receipt | Anil Desai | 00:45:01 | New | Draft |
| REQ-P2P-016 | AP clerks can see the reason an invoice is on hold, and the buyer is notified automatically when an invoice is held for a price difference. | Vendor invoices: holds and exceptions | Ravi Menon | 00:47:52 | New | Draft |
| REQ-P2P-017 | Invoices from UK suppliers on fixed-price contracts have zero price tolerance. | Vendor invoices: matching | Priya Shah | 00:52:36 | New | Draft |

## Decisions

| Decision | Made by | Source |
| --- | --- | --- |
| Product receipts are posted on the day goods arrive. | Helen Carter | 00:44:40 |

## Actions

| Action | Owner | Due | Source |
| --- | --- | --- | --- |
| Confirm the stores process for posting receipts on the day goods arrive | Anil Desai | By Friday | 00:44:40 |
| Decide whether the 2% price tolerance or zero tolerance applies to UK suppliers on fixed-price contracts | Helen Carter | Before the next workshop | 00:52:55 |
| Send the requirements from this session for confirmation | Alex Morgan | 17:00 today | 01:21:48 |

## Quality flags

| Item | Problem | Follow-up question |
| --- | --- | --- |
| REQ-P2P-014 and REQ-P2P-017 | Conflict | 2% price tolerance versus zero price tolerance for UK fixed-price contracts. Which rule applies to which suppliers? (Helen to decide, see actions.) |
| "Approvals should be faster" (Priya Shah, 00:04:12), related to REQ-P2P-007 | Not testable | What approval time would be good, in working days? |
| "The new system should just be easier than AX" (Meera Iyer, 01:02:10) | Wish | Is there a specific task that is hard in AX today? Treat "easier" and "less custom code" as goals, not requirements. |
| "If the PO, the receipt and the invoice agree, nobody should touch the invoice" (Ravi Menon, 00:58:40) | Possible duplicate | Same as REQ-P2P-014? Confirm before merging. |
| Invoices for capital purchases (Helen Carter, 01:05:30) | Out of scope | Belongs to record to report. See parking lot. |
| REQ-P2P-015 | Missing information | The statement of work includes receipts at the UK warehouse too. Does dock receiving apply there as well? |

## Parking lot

| Topic | Stream | Source |
| --- | --- | --- |
| Invoices for capital purchases (machines) | Record to report | 01:05:30 |
| Assess an AI agent for supplier payment queries (REQ-P2P-011) | Fit-gap | 00:21:25 |

*Nothing from the paused section (00:23:43 to 00:26:05) is included.*
