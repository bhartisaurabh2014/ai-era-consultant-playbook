# User stories: P2P-01, Fabrikam

*Expected output of prompt REQ-04-B on the reviewed register. Wishes and out-of-scope items have no story.*

### REQ-P2P-006 · Block duplicate vendor invoices

**Story:** As an AP clerk, I want the system to block an invoice when the same vendor and invoice number already exist, so that we never pay the same invoice twice.

**Acceptance criteria**
1. Given an invoice already entered for a vendor with a given invoice number, when someone enters another invoice for that vendor with the same number, then it's blocked with a duplicate message.
2. Given an invoice entered in Fabrikam UK, when the same vendor and invoice number are entered in Fabrikam India, then it's blocked too.
3. Given a new invoice number for that vendor, when it's entered, then it isn't blocked.

**Process:** Vendor invoices: duplicate check · **Source:** P2P-01, 00:17:31 · **Raised by:** Ravi Menon

**Notes:** Confirm how the same supplier is identified across the two legal entities.

### REQ-P2P-007 · Non-PO invoice approval in the system

**Story:** As a finance manager, I want non-PO invoices above my approval limit to come to me in the system, so that every approval has an audit trail and nothing is lost in email.

**Acceptance criteria**
1. Given a UK non-PO invoice above £5,000, when it's submitted, then it's routed to the finance manager for approval.
2. Given an India non-PO invoice above ₹5,00,000, when it's submitted, then it's routed to the finance manager for approval.
3. Given a non-PO invoice at or below the limit, when it's submitted, then it's routed to the budget holder.
4. Given an approved non-PO invoice, when an auditor reviews it, then the approver and the date are shown in the system.

**Process:** Vendor invoices: non-PO approval · **Source:** P2P-01, 00:03:58 · **Raised by:** Priya Shah

**Notes:** Open question: target approval time not yet given ("faster than now").

### REQ-P2P-008 · India GST captured at invoice entry

**Story:** As an AP clerk, I want the supplier GSTIN and the correct CGST, SGST or IGST applied when I enter an Indian vendor invoice, so that we don't lose input tax credit or fix invoices after posting.

**Acceptance criteria**
1. Given a supplier in the same state as the receiving site, when the invoice is entered, then CGST and SGST are calculated.
2. Given a supplier in a different state, when the invoice is entered, then IGST is calculated.
3. Given a supplier with no GSTIN on record, when an invoice is entered, then the clerk is told the GSTIN is missing before posting.

**Process:** Vendor invoices: India GST · **Source:** P2P-01, 00:09:31 · **Raised by:** Ravi Menon

**Notes:** Confirm whether a missing GSTIN should block posting or only warn.

### REQ-P2P-009 · Tax returns from the system

**Story:** As a finance manager, I want the UK VAT return and the India GST return produced from the system for each legal entity, so that we no longer build them in spreadsheets.

**Acceptance criteria**
1. Given posted purchase invoices for Fabrikam UK, when the VAT return is run for a period, then it's produced from the system with no spreadsheet step.
2. Given posted purchase invoices for Fabrikam India, when the GST return is run for a period, then it's produced from the system with no spreadsheet step.

**Process:** Purchase tax returns · **Source:** P2P-01, 00:13:33 · **Raised by:** Priya Shah

**Notes:** Confirm which return formats each entity files.

### REQ-P2P-010 · Weekly payment proposals with bank files

**Story:** As an AP lead, I want a payment proposal generated for each legal entity every Friday, with the right bank file, so that payment runs need no manual file work.

**Acceptance criteria**
1. Given approved invoices due for Fabrikam UK, when the Friday payment run is created, then a payment proposal and a BACS file are produced.
2. Given approved invoices due for Fabrikam India, when the Friday payment run is created, then a payment proposal and a file in the bank's upload format are produced.

**Process:** Vendor payments · **Source:** P2P-01, 01:10:24 · **Raised by:** Ravi Menon

**Notes:** Confirm the Indian bank and its file format.

### REQ-P2P-011 · Supplier self-service for invoice status

**Story:** As a supplier, I want to see the status of my invoices and the planned payment date, so that I don't need to email AP to ask.

**Acceptance criteria**
1. Given an invoice Fabrikam has received, when the supplier checks it, then they see its status and the planned payment date.
2. Given an invoice on hold, when the supplier checks it, then they see that it's on hold.

**Process:** Supplier enquiries · **Source:** P2P-01, 00:21:25 · **Raised by:** James Wood

**Notes:** Candidate for an AI agent; options assessed in the fit-gap. Confirm which statuses suppliers should see.

### REQ-P2P-014 · Touchless invoice matching

**Story:** As an accounts payable clerk, I want vendor invoices that match the purchase order and product receipt within tolerance to post without manual review, so that I only handle exceptions.

**Acceptance criteria**
1. Given an invoice within 2% of the PO price and with the exact receipt quantity, when it's matched, then it posts with no manual approval.
2. Given an invoice outside tolerance, when it's matched, then it goes on hold with the reason shown.
3. Given an invoice with no product receipt yet, when the matching receipt is posted, then the invoice posts without anyone releasing it.

**Process:** Vendor invoices: matching · **Source:** P2P-01, 00:44:10 · **Raised by:** Ravi Menon

**Notes:** Blocked: conflicts with REQ-P2P-017 for UK suppliers on fixed-price contracts. Helen Carter to decide before the next workshop. Ravi's point at 00:58:40 is the same need.

### REQ-P2P-015 · Receiving at the dock on a handheld

**Story:** As a stores operator, I want to record product receipts at the dock on a handheld device on the day goods arrive, so that invoices aren't held waiting for receipts.

**Acceptance criteria**
1. Given goods arrive at the Pune plant, when stores checks them in at the dock, then the receipt is recorded on a handheld the same day.
2. Given a receipt recorded at the dock, when the matching invoice arrives, then the receipt is already in the system.

**Process:** Product receipt · **Source:** P2P-01, 00:45:01 · **Raised by:** Anil Desai

**Notes:** Depends on Anil's confirmation of the stores process (by Friday). Confirm whether this also applies at the UK warehouse.

### REQ-P2P-016 · Hold reasons and buyer notification

**Story:** As an AP clerk, I want to see why an invoice is on hold, and the buyer to be told automatically about price differences, so that holds are resolved without chasing.

**Acceptance criteria**
1. Given an invoice on hold, when an AP clerk opens it, then the hold reason is shown without opening other screens.
2. Given an invoice held for a price difference, when the hold is created, then the buyer on the purchase order is notified automatically.

**Process:** Vendor invoices: holds and exceptions · **Source:** P2P-01, 00:47:52 · **Raised by:** Ravi Menon

**Notes:** Confirm how buyers want to be notified.

### REQ-P2P-017 · Zero price tolerance for UK fixed-price contracts

**Story:** As a UK finance manager, I want invoices from UK suppliers on fixed-price contracts to have zero price tolerance, so that every price difference is reviewed.

**Acceptance criteria**
1. Given an invoice from a UK fixed-price-contract supplier with any price difference from the PO, when it's matched, then it goes on hold for a price difference.
2. Given an invoice from a UK fixed-price-contract supplier that matches the PO price exactly, when it's matched, then it isn't held for price.

**Process:** Vendor invoices: matching · **Source:** P2P-01, 00:52:36 · **Raised by:** Priya Shah

**Notes:** Blocked: conflicts with REQ-P2P-014 (2% tolerance). Helen Carter to decide before the next workshop. Also confirm how fixed-price contracts are identified in the system.
