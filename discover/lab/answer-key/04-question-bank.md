# Question bank: P2P-01, Fabrikam

*Expected output of prompt REQ-02-A on the Context Pack and Day-0 hypothesis.*

**When:** Thursday 21 January 2027, 09:00 to 10:30 UK · **Attendees:** Helen Carter (CFO), Priya Shah (Finance Manager UK), James Wood (Procurement Manager), Ravi Menon (AP Lead), Anil Desai (Stores Supervisor, Pune), Meera Iyer (IT Lead)

★ = must ask (ten)

## Purchase orders and non-PO spend

| # | Question | Type | Ask | Why it matters |
| --- | --- | --- | --- | --- |
| 1 | We think buyers raise POs from requisitions, as in AX. Confirm or correct? | Confirm | James Wood | Decides whether requisitions stay in the to-be process |
| 2 ★ | What share of spend arrives without a purchase order, and what is it for? | Quantify | James Wood | Sizes the non-PO approval workflow |
| 3 ★ | Who approves non-PO invoices today, and above what limit in each entity? | Quantify | Priya Shah, Ravi Menon | Sets approval limits and the audit trail |

## Receiving

| # | Question | Type | Ask | Why it matters |
| --- | --- | --- | --- | --- |
| 4 ★ | We think receipts are keyed in later from paper delivery notes. How long after goods arrive is the receipt posted? | Confirm | Anil Desai | If receipts are late, receiving is the fix, not matching |
| 5 | Where would stores record receipts if not at the office PC? | Future | Anil Desai | Points to receiving at the dock on a device |

## Vendor invoices and matching

| # | Question | Type | Ask | Why it matters |
| --- | --- | --- | --- | --- |
| 6 ★ | Why do so many invoices end up on hold at month end? | Explore | Ravi Menon | Tests the main hypothesis |
| 7 ★ | We think most holds are waiting for a receipt. How many were on hold last month, and how many of those for a receipt? | Quantify | Ravi Menon | Puts a number on the hypothesis |
| 8 ★ | When everything matches, does someone still release the invoice by hand? | Explore | Ravi Menon | Decides whether touchless posting is the target |
| 9 ★ | What price and quantity tolerance would you accept? Does it differ for UK fixed-price contracts? | Quantify | Ravi Menon, Priya Shah | Sets the matching policy; known disagreement |
| 10 | How do buyers find out about price differences today? | Explore | James Wood | Decides who is notified of a hold |
| 11 | What happens to an invoice that fails matching for a reason other than a missing receipt? | Explore | Ravi Menon | Defines the exception flow |

## Tax

| # | Question | Type | Ask | Why it matters |
| --- | --- | --- | --- | --- |
| 12 ★ | Which GST errors do you fix after posting, and what do they cost you in lost input credit? | Explore | Ravi Menon | Shows which checks must happen at invoice entry |
| 13 | How are the VAT and GST returns built today, step by step? | Explore | Priya Shah, Ravi Menon | Removes the spreadsheets |

## Duplicates, suppliers and payments

| # | Question | Type | Ask | Why it matters |
| --- | --- | --- | --- | --- |
| 14 ★ | What made last year's duplicate payment possible? | Explore | Ravi Menon | Sets the duplicate rule across entities |
| 15 | How many supplier payment queries does AP get, and how? | Quantify | Ravi Menon, James Wood | Sizes a portal or agent |
| 16 | How often are payment runs, and which bank formats do you use? | Quantify | Ravi Menon, Priya Shah | Defines payment proposals per entity |

## For the CFO

| # | Question | Type | Ask | Why it matters |
| --- | --- | --- | --- | --- |
| 17 ★ | If normal invoices posted with nobody touching them, what would that do to the close? | Future | Helen Carter | Links the design to her five-day goal |

## Follow-up
- What would a good approval time look like, in working days? (Priya Shah)
- How are freight and duty on imported parts invoiced? (James Wood)
- Which AX customisations in AP must not come back? (Meera Iyer)
