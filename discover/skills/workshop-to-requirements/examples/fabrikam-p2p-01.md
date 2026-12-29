# Example run: workshop-to-requirements on Fabrikam P2P-01

Inputs: [transcript P2P-01](../../../sample-data/fabrikam/08-workshop-transcript-p2p-01.md) and the [Fabrikam Context Pack](../../../lab/answer-key/01-context-pack.md).

Steps 1 to 5 return the register, the stories and the emails. Step 6 (Azure DevOps) ran as a dry run only. The outputs match the lab answer key files 06 to 09.

## Requirements register: P2P-01, Fabrikam


**Workshop:** Thursday 21 January 2027 · **Source:** 08-workshop-transcript-p2p-01.md · **Status:** Draft for review

### Requirements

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

### Decisions

| Decision | Made by | Source |
| --- | --- | --- |
| Product receipts are posted on the day goods arrive. | Helen Carter | 00:44:40 |

### Actions

| Action | Owner | Due | Source |
| --- | --- | --- | --- |
| Confirm the stores process for posting receipts on the day goods arrive | Anil Desai | By Friday | 00:44:40 |
| Decide whether the 2% price tolerance or zero tolerance applies to UK suppliers on fixed-price contracts | Helen Carter | Before the next workshop | 00:52:55 |
| Send the requirements from this session for confirmation | Alex Morgan | 17:00 today | 01:21:48 |

### Quality flags

| Item | Problem | Follow-up question |
| --- | --- | --- |
| REQ-P2P-014 and REQ-P2P-017 | Conflict | 2% price tolerance versus zero price tolerance for UK fixed-price contracts. Which rule applies to which suppliers? (Helen to decide, see actions.) |
| "Approvals should be faster" (Priya Shah, 00:04:12), related to REQ-P2P-007 | Not testable | What approval time would be good, in working days? |
| "The new system should just be easier than AX" (Meera Iyer, 01:02:10) | Wish | Is there a specific task that is hard in AX today? Treat "easier" and "less custom code" as goals, not requirements. |
| "If the PO, the receipt and the invoice agree, nobody should touch the invoice" (Ravi Menon, 00:58:40) | Possible duplicate | Same as REQ-P2P-014? Confirm before merging. |
| Invoices for capital purchases (Helen Carter, 01:05:30) | Out of scope | Belongs to record to report. See parking lot. |
| REQ-P2P-015 | Missing information | The statement of work includes receipts at the UK warehouse too. Does dock receiving apply there as well? |

### Parking lot

| Topic | Stream | Source |
| --- | --- | --- |
| Invoices for capital purchases (machines) | Record to report | 01:05:30 |
| Assess an AI agent for supplier payment queries (REQ-P2P-011) | Fit-gap | 00:21:25 |

*Nothing from the paused section (00:23:43 to 00:26:05) is included.*

---

## User stories: P2P-01, Fabrikam


#### REQ-P2P-006 · Block duplicate vendor invoices

**Story:** As an AP clerk, I want the system to block an invoice when the same vendor and invoice number already exist, so that we never pay the same invoice twice.

**Acceptance criteria**
1. Given an invoice already entered for a vendor with a given invoice number, when someone enters another invoice for that vendor with the same number, then it's blocked with a duplicate message.
2. Given an invoice entered in Fabrikam UK, when the same vendor and invoice number are entered in Fabrikam India, then it's blocked too.
3. Given a new invoice number for that vendor, when it's entered, then it isn't blocked.

**Process:** Vendor invoices: duplicate check · **Source:** P2P-01, 00:17:31 · **Raised by:** Ravi Menon

**Notes:** Confirm how the same supplier is identified across the two legal entities.

#### REQ-P2P-007 · Non-PO invoice approval in the system

**Story:** As a finance manager, I want non-PO invoices above my approval limit to come to me in the system, so that every approval has an audit trail and nothing is lost in email.

**Acceptance criteria**
1. Given a UK non-PO invoice above £5,000, when it's submitted, then it's routed to the finance manager for approval.
2. Given an India non-PO invoice above ₹5,00,000, when it's submitted, then it's routed to the finance manager for approval.
3. Given a non-PO invoice at or below the limit, when it's submitted, then it's routed to the budget holder.
4. Given an approved non-PO invoice, when an auditor reviews it, then the approver and the date are shown in the system.

**Process:** Vendor invoices: non-PO approval · **Source:** P2P-01, 00:03:58 · **Raised by:** Priya Shah

**Notes:** Open question: target approval time not yet given ("faster than now").

#### REQ-P2P-008 · India GST captured at invoice entry

**Story:** As an AP clerk, I want the supplier GSTIN and the correct CGST, SGST or IGST applied when I enter an Indian vendor invoice, so that we don't lose input tax credit or fix invoices after posting.

**Acceptance criteria**
1. Given a supplier in the same state as the receiving site, when the invoice is entered, then CGST and SGST are calculated.
2. Given a supplier in a different state, when the invoice is entered, then IGST is calculated.
3. Given a supplier with no GSTIN on record, when an invoice is entered, then the clerk is told the GSTIN is missing before posting.

**Process:** Vendor invoices: India GST · **Source:** P2P-01, 00:09:31 · **Raised by:** Ravi Menon

**Notes:** Confirm whether a missing GSTIN should block posting or only warn.

#### REQ-P2P-009 · Tax returns from the system

**Story:** As a finance manager, I want the UK VAT return and the India GST return produced from the system for each legal entity, so that we no longer build them in spreadsheets.

**Acceptance criteria**
1. Given posted purchase invoices for Fabrikam UK, when the VAT return is run for a period, then it's produced from the system with no spreadsheet step.
2. Given posted purchase invoices for Fabrikam India, when the GST return is run for a period, then it's produced from the system with no spreadsheet step.

**Process:** Purchase tax returns · **Source:** P2P-01, 00:13:33 · **Raised by:** Priya Shah

**Notes:** Confirm which return formats each entity files.

#### REQ-P2P-010 · Weekly payment proposals with bank files

**Story:** As an AP lead, I want a payment proposal generated for each legal entity every Friday, with the right bank file, so that payment runs need no manual file work.

**Acceptance criteria**
1. Given approved invoices due for Fabrikam UK, when the Friday payment run is created, then a payment proposal and a BACS file are produced.
2. Given approved invoices due for Fabrikam India, when the Friday payment run is created, then a payment proposal and a file in the bank's upload format are produced.

**Process:** Vendor payments · **Source:** P2P-01, 01:10:24 · **Raised by:** Ravi Menon

**Notes:** Confirm the Indian bank and its file format.

#### REQ-P2P-011 · Supplier self-service for invoice status

**Story:** As a supplier, I want to see the status of my invoices and the planned payment date, so that I don't need to email AP to ask.

**Acceptance criteria**
1. Given an invoice Fabrikam has received, when the supplier checks it, then they see its status and the planned payment date.
2. Given an invoice on hold, when the supplier checks it, then they see that it's on hold.

**Process:** Supplier enquiries · **Source:** P2P-01, 00:21:25 · **Raised by:** James Wood

**Notes:** Candidate for an AI agent; options assessed in the fit-gap. Confirm which statuses suppliers should see.

#### REQ-P2P-014 · Touchless invoice matching

**Story:** As an accounts payable clerk, I want vendor invoices that match the purchase order and product receipt within tolerance to post without manual review, so that I only handle exceptions.

**Acceptance criteria**
1. Given an invoice within 2% of the PO price and with the exact receipt quantity, when it's matched, then it posts with no manual approval.
2. Given an invoice outside tolerance, when it's matched, then it goes on hold with the reason shown.
3. Given an invoice with no product receipt yet, when the matching receipt is posted, then the invoice posts without anyone releasing it.

**Process:** Vendor invoices: matching · **Source:** P2P-01, 00:44:10 · **Raised by:** Ravi Menon

**Notes:** Blocked: conflicts with REQ-P2P-017 for UK suppliers on fixed-price contracts. Helen Carter to decide before the next workshop. Ravi's point at 00:58:40 is the same need.

#### REQ-P2P-015 · Receiving at the dock on a handheld

**Story:** As a stores operator, I want to record product receipts at the dock on a handheld device on the day goods arrive, so that invoices aren't held waiting for receipts.

**Acceptance criteria**
1. Given goods arrive at the Pune plant, when stores checks them in at the dock, then the receipt is recorded on a handheld the same day.
2. Given a receipt recorded at the dock, when the matching invoice arrives, then the receipt is already in the system.

**Process:** Product receipt · **Source:** P2P-01, 00:45:01 · **Raised by:** Anil Desai

**Notes:** Depends on Anil's confirmation of the stores process (by Friday). Confirm whether this also applies at the UK warehouse.

#### REQ-P2P-016 · Hold reasons and buyer notification

**Story:** As an AP clerk, I want to see why an invoice is on hold, and the buyer to be told automatically about price differences, so that holds are resolved without chasing.

**Acceptance criteria**
1. Given an invoice on hold, when an AP clerk opens it, then the hold reason is shown without opening other screens.
2. Given an invoice held for a price difference, when the hold is created, then the buyer on the purchase order is notified automatically.

**Process:** Vendor invoices: holds and exceptions · **Source:** P2P-01, 00:47:52 · **Raised by:** Ravi Menon

**Notes:** Confirm how buyers want to be notified.

#### REQ-P2P-017 · Zero price tolerance for UK fixed-price contracts

**Story:** As a UK finance manager, I want invoices from UK suppliers on fixed-price contracts to have zero price tolerance, so that every price difference is reviewed.

**Acceptance criteria**
1. Given an invoice from a UK fixed-price-contract supplier with any price difference from the PO, when it's matched, then it goes on hold for a price difference.
2. Given an invoice from a UK fixed-price-contract supplier that matches the PO price exactly, when it's matched, then it isn't held for price.

**Process:** Vendor invoices: matching · **Source:** P2P-01, 00:52:36 · **Raised by:** Priya Shah

**Notes:** Blocked: conflicts with REQ-P2P-014 (2% tolerance). Helen Carter to decide before the next workshop. Also confirm how fixed-price contracts are identified in the system.

---

## Confirmation emails: P2P-01, Fabrikam


### Email 1: to Ravi Menon (process owner)

**Subject:** P2P-01: requirements to confirm by Monday

Hello Ravi,

Thank you for today, and for bringing the hold report. Here is what we captured. Please reply by Monday to confirm or correct each item. Priya, James and Anil are copied for their items.

**Requirements**
1. REQ-P2P-006: Block an invoice when the same vendor and invoice number already exist, in either entity.
2. REQ-P2P-007: Non-PO invoices above £5,000 (UK) or ₹5,00,000 (India) approved by the finance manager in the system; below that, the budget holder.
3. REQ-P2P-008: GSTIN and the correct CGST, SGST or IGST captured when Indian invoices are entered.
4. REQ-P2P-009: VAT and GST returns produced from the system for each entity, with no spreadsheets.
5. REQ-P2P-010: Weekly payment proposal per entity every Friday, with a BACS file for the UK and the bank's upload format for India.
6. REQ-P2P-011: Suppliers can see invoice status and planned payment date without emailing AP.
7. REQ-P2P-014: Invoices that match the PO and receipt within 2% on price and none on quantity post without manual review.
8. REQ-P2P-015: Stores record receipts at the dock on a handheld, on the day goods arrive.
9. REQ-P2P-016: AP clerks see the hold reason; buyers are notified of price holds automatically.
10. REQ-P2P-017: Zero price tolerance for UK suppliers on fixed-price contracts.

**Decision**
- Product receipts are posted on the day goods arrive (Helen).

**Actions**
- Anil: confirm the stores process for same-day receipts, by Friday.
- Helen: decide the tolerance rule for UK fixed-price contracts, before the next workshop.

**Open questions**
- Items 7 and 10 conflict for UK fixed-price contracts. Helen will decide.
- What approval time would be good for non-PO invoices, in working days?
- Should dock receiving also apply at the UK warehouse?

**Parked for other streams**
- Capital purchases: record to report.

Thank you,
Alex

### Email 2: to Helen Carter (CFO)

**Subject:** Procure to pay: what we agreed today

Hello Helen,

We agreed that invoices matching the order and the receipt will post with nobody touching them, and that receipts go in the day goods arrive.
One decision needs you before the next workshop: two percent price tolerance, or zero for UK fixed-price contracts.
Together, these tackle most of the holds behind your ten-day close.
Next: Ravi confirms the full list by Monday, and Anil confirms the stores process by Friday.

Alex

---

## Azure DevOps dry run: P2P-01, Fabrikam


Parents are the business process work items in the project. The agent waits for "create" before doing anything.

| Type | Title | Parent | Tags | Acceptance criteria |
| --- | --- | --- | --- | --- |
| User Story | REQ-P2P-006 Block duplicate vendor invoices | Vendor invoices | P2P-01; REQ-P2P-006 | 3 criteria |
| User Story | REQ-P2P-007 Non-PO invoice approval in the system | Vendor invoices | P2P-01; REQ-P2P-007 | 4 criteria |
| User Story | REQ-P2P-008 India GST captured at invoice entry | Vendor invoices | P2P-01; REQ-P2P-008 | 3 criteria |
| User Story | REQ-P2P-009 Tax returns from the system | Purchase tax returns | P2P-01; REQ-P2P-009 | 2 criteria |
| User Story | REQ-P2P-010 Weekly payment proposals with bank files | Vendor payments | P2P-01; REQ-P2P-010 | 2 criteria |
| User Story | REQ-P2P-011 Supplier self-service for invoice status | Supplier enquiries | P2P-01; REQ-P2P-011 | 2 criteria |
| User Story | REQ-P2P-014 Touchless invoice matching | Vendor invoices | P2P-01; REQ-P2P-014; Blocked | 3 criteria |
| User Story | REQ-P2P-015 Receiving at the dock on a handheld | Product receipt | P2P-01; REQ-P2P-015 | 2 criteria |
| User Story | REQ-P2P-016 Hold reasons and buyer notification | Vendor invoices | P2P-01; REQ-P2P-016 | 2 criteria |
| User Story | REQ-P2P-017 Zero price tolerance for UK fixed-price contracts | Vendor invoices | P2P-01; REQ-P2P-017; Blocked | 2 criteria |

**Not included:** the wish ("easier than AX") and the out-of-scope item (capital purchases).

**Before creating:** the agent searches for existing work items tagged REQ-P2P-006 to 011, because those requirements came from the RFP and may already be in the backlog. Existing items are updated, not duplicated.

**Blocked items:** REQ-P2P-014 and REQ-P2P-017 get a comment: "Blocked: tolerance conflict for UK fixed-price contracts. Helen Carter to decide before the next workshop."

---

## For your review
- **Decide:** the tolerance conflict between REQ-P2P-014 and REQ-P2P-017 (Helen's action).
- **Confirm:** Ravi's point at 00:58:40 is the same as REQ-P2P-014.
- **Ask:** a target for non-PO approval time; whether dock receiving applies at the UK warehouse.
- **Drop:** the wish ("easier than AX") from the requirements.
