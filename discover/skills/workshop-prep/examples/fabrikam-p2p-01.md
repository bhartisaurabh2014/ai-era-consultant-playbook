# Example run: workshop-prep on Fabrikam P2P-01

Inputs: Fabrikam sample files 01 to 07 ([sample data](../../../sample-data/fabrikam)). Workshop P2P-01, procure to pay, 09:00 to 10:30 UK, six attendees.

The skill returns the four sections below. They match the lab answer key files 01 to 05, because the skill runs the same steps as prompts MOB-01-A, PRE-01-A, REQ-01-A, REQ-02-A and REQ-02-B.

# Context Pack: Fabrikam, procure-to-pay stream


**Last updated:** Monday 18 January 2027 · **Owner:** Alex Morgan

## 1. Company
- Fabrikam Industrial Components designs and makes precision valves, fittings and flow-control parts for water treatment, HVAC and process industries [Company profile].
- Head office in Coventry, UK; manufacturing plant in Pune, India; distribution warehouse in the UK [Company profile].
- About 1,100 employees, about £180 million revenue, around 1,400 active suppliers [Company profile].
- Two legal entities: Fabrikam UK Ltd (GBP) and Fabrikam India Pvt Ltd (INR) [SOW].
- Moving from Dynamics AX 2012 on-premises to Dynamics 365 Finance and Supply Chain Management, using Success by Design [SOW].

## 2. Scope
- **In scope:** requisitions and purchase orders; product receipts at Pune and the UK warehouse; vendor invoice processing, matching and approval; vendor payments and bank files; UK VAT and India GST on purchases; supplier communication about invoice and payment status [SOW].
- **Out of scope:** fixed asset acquisition (record-to-report stream), payroll, expense management [SOW] [PM email, 18 Jan].

## 3. People
| Name | Role | What they care about |
| --- | --- | --- |
| Helen Carter | CFO (UK) | Close in five days instead of ten; stop chasing invoices; no tax spreadsheets; control of non-PO spend [Helen email, 24 Nov] |
| Priya Shah | Finance Manager, UK | Non-PO approvals by email were flagged by auditors [Presales notes]; maintains the VAT spreadsheet [Helen email, 24 Nov] |
| James Wood | Procurement Manager, UK | Buyers dislike being chased by AP about price differences [Presales notes] |
| Ravi Menon | AP Lead, both entities (Pune) | GST accuracy, duplicates, supplier queries, holds at month end [Ravi email, 2 Dec] |
| Anil Desai | Stores Supervisor, Pune plant | Not yet known |
| Meera Iyer | IT Lead (UK) | Less custom code than AX [Presales notes] |

## 4. Goals and how they're measured
- Month-end close from ten working days to five [Helen email, 24 Nov] [SOW].
- Invoices that match the purchase order and product receipt post without manual review [SOW].
- Tax returns for both entities produced from the system [SOW] [Helen email, 24 Nov].

## 5. Known pains
- Many invoices on hold at month end; the team chases them in the last week [Helen email, 24 Nov] [Ravi email, 2 Dec].
- About 9,000 vendor invoices a month, roughly 60% India and 40% UK [Ravi email, 2 Dec].
- Non-PO approvals happen over email and can't be found at audit [Helen email, 24 Nov] [Presales notes].
- A supplier was paid twice last year; the supplier caught it [Ravi email, 2 Dec].
- Suppliers call and email AP about payment dates; answered by hand [Ravi email, 2 Dec] [Presales notes].
- GSTIN and tax split on Indian invoices often fixed after posting [Ravi email, 2 Dec] [Presales notes].
- Pune receiving uses paper delivery notes keyed into AX later from the stores office PC; timing not explored [Presales notes].

## 6. Existing requirements
- REQ-P2P-001 to REQ-P2P-013 from the RFP are already in the register. New requirements start at **REQ-P2P-014** [RFP s4].

## 7. Decisions so far
- None recorded yet for this stream.

## 8. Constraints and working rules
- Workshops may be transcribed with consent; video only if all attendees agree [SOW].
- Transcripts stored in the project SharePoint site and deleted at project close [SOW].
- Customer documents processed only in Microsoft 365 Copilot in Fabrikam's tenant or the partner's approved AI tools [SOW].
- P2P-01 is organised from Fabrikam's tenant; the partner joins as guests [PM email, 18 Jan].
- IT wants less custom code than AX [Presales notes].

## 9. The customer's words
- **"Normal" invoices:** invoices that match and should post with nobody touching them [Presales notes] [Helen email, 24 Nov].
- **Holds / the hold list:** invoices that failed matching or approval [Ravi email, 2 Dec].
- **Non-PO spend:** services and other invoices without a purchase order [Helen email, 24 Nov].

## 10. Open questions
- How strict should matching be? Priya and Ravi don't always agree; the UK has fixed-price contracts with some suppliers [Presales notes].
- What share of holds is caused by late receipts? No number yet [Ravi email, 2 Dec].
- Non-PO approval limits by entity: not yet given.
- Can the partner start transcription as a guest in Fabrikam's tenant? Check with the organiser [PM email, 18 Jan].

---

## Industry notes (end of the Context Pack)
# Brief: Fabrikam and discrete manufacturing, procure to pay


## 1. The business in three sentences
- Fabrikam designs and makes precision valves, fittings and flow-control parts for water treatment, HVAC and process industries. **From sources**
- It sells to equipment manufacturers and contractors in the UK, India and the Middle East. **From sources**
- It runs a plant in Pune and a distribution warehouse in the UK, with about 1,100 people and about £180 million revenue. **From sources**

## 2. How they make money, and the KPIs leadership watches
- Mostly make-to-stock, with some make-to-order for large projects. **From sources**
- Margin depends on the cost of castings, steel, seals and electronics, much of it bought in India and imported into the UK. **From sources**
- Leadership is likely to watch gross margin, inventory turns, on-time delivery, days payable outstanding and the length of the close. **Typical for the industry**
- The CFO has already named the close: ten working days down to five. **From sources**

## 3. Rules that touch procure to pay
- India GST on purchases: GSTIN on supplier invoices, the CGST, SGST or IGST split, and input tax credit. **From sources**
- UK VAT returns, including Making Tax Digital. **From sources**
- Audit trail for approvals, especially for non-PO spend. **From sources**
- Imported parts bring customs duty and landed-cost questions. **Typical for the industry**

## 4. The procure-to-pay processes that usually hurt
- **Three-way matching:** receipts recorded late on the shop floor or in the warehouse cause invoice holds. **Typical for the industry**
- **Price differences:** fixed-price contracts and frequent price changes on raw materials create matching disputes between AP and buyers. **Typical for the industry**
- **Landed cost:** freight, duty and handling on imported parts are often added late or by hand. **Typical for the industry**
- **Supplier queries:** large supplier bases generate many "when will I be paid" queries. **Typical for the industry**
- **Two entities, two tax regimes:** separate processes for VAT and GST often end in spreadsheets. **From sources**

## 5. Five things to confirm in the first workshop
1. How long after goods arrive are product receipts posted, at Pune and in the UK?
2. What price and quantity tolerances should apply, and do they differ by entity or contract type?
3. What are the non-PO approval limits in each entity?
4. How are freight and duty on imported parts invoiced and matched today?
5. How many supplier payment queries does AP handle, and through which channels?

---

# Day-0 hypothesis: Fabrikam, procure to pay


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

---

# Question bank: P2P-01, Fabrikam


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

---

# Pre-read email
**Subject:** P2P-01 Thursday: pre-read and what to bring

Hello Helen, Priya, James, Ravi, Anil and Meera,

**Purpose:** agree how purchase to pay should work in Dynamics 365, from purchase order to payment, for both the UK and India.

**Agenda** (Thursday 21 January, 09:00 to 10:30 UK, 14:30 to 16:00 India)
- 09:00 Goals and how we'll work
- 09:05 Purchase orders and non-PO invoices
- 09:20 Tax, duplicates and supplier queries
- 09:40 Invoice holds and matching
- 10:05 Payments
- 10:20 Recap and next steps

**What we think today** (please correct us)
- Most invoices on hold at month end are waiting for a product receipt.
- Receipts are entered some time after the goods arrive.
- Invoices that match could post with nobody touching them.
- Non-PO approvals could move from email into the system.
- VAT and GST returns could come from the system, not spreadsheets.

**Please bring**
- Three real invoices that went on hold last month (Ravi)
- Last month's hold report, and invoice volumes by entity (Ravi)
- A delivery note and how it reaches the stores office (Anil)
- Your current non-PO approval limits (Priya, Ravi)

**Transcription:** we'd like to transcribe the session so we can send you the requirements the same afternoon. No video. The transcript is stored on the project SharePoint site and deleted at project close. We'll pause it whenever you ask. As the meeting is in Fabrikam's Teams, could the organiser please turn transcription on, or make Alex a co-organiser?

Thank you,
Alex Morgan

---

## Couldn't find in the inputs
- Non-PO approval limits by entity
- Timing of product receipts at Pune and the UK warehouse
- Price and quantity tolerances
