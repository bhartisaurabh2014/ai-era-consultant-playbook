# Context Pack: Fabrikam, procure-to-pay stream

*Expected output of prompt MOB-01-A on sample files 01 to 07. Your wording will differ; the content and the sources should match.*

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
