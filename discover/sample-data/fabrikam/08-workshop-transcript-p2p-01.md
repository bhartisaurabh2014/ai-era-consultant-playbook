# Transcript: P2P-01 procure-to-pay discovery workshop

- **Project:** Fabrikam, Dynamics AX 2012 to Dynamics 365
- **When:** Thursday 21 January 2027, 09:00 to 10:30 UK (14:30 to 16:00 India)
- **Where:** Microsoft Teams, transcription on (no video recording)
- **Note:** condensed for the lab. Small talk and most of the demo are removed. Timestamps are from the original transcript.

**Attendees**

| Name | Role |
| --- | --- |
| Alex Morgan | Functional consultant, procure to pay (implementation partner) |
| Helen Carter | CFO, Fabrikam (UK) |
| Priya Shah | Finance Manager, Fabrikam UK |
| James Wood | Procurement Manager, Fabrikam UK |
| Ravi Menon | AP Lead for both entities, Fabrikam (Pune) |
| Anil Desai | Stores Supervisor, Pune plant |
| Meera Iyer | IT Lead, Fabrikam (UK) |

---

**[00:00:15] Alex Morgan:** Good morning, and good afternoon to Pune. Before we start, is everyone happy for me to transcribe this session? It's so I can write up the requirements today. The transcript stays on the project SharePoint site, and we can pause it at any time.

**[00:00:31] Helen Carter:** Fine by me.

**[00:00:33] Ravi Menon:** Yes, okay.

**[00:00:36] Alex Morgan:** Thank you. Transcription is on. A quick round of names so the transcript gets everyone right. I'm Alex, the procure-to-pay consultant.

**[00:00:44] Helen Carter:** Helen, CFO.

**[00:00:46] Priya Shah:** Priya, finance manager for the UK.

**[00:00:48] James Wood:** James, procurement.

**[00:00:50] Ravi Menon:** Ravi. I lead accounts payable in Pune, for both entities.

**[00:00:54] Anil Desai:** Anil, stores supervisor at the Pune plant.

**[00:00:57] Meera Iyer:** Meera, IT.

**[00:01:02] Alex Morgan:** Thanks. Today's goal is to agree how purchase to pay should work in Dynamics 365, from the purchase order to the payment. You've seen the pre-read. Our hypothesis was that most invoice holds come from receipts posted late. We'll test that today. By five o'clock you'll have the requirements from this session to confirm.

**[00:01:30] Helen Carter:** Good. My headline hasn't changed. I want the close in five days, not ten, and I want my team to stop chasing invoices.

**[00:03:10] Alex Morgan:** Let's start with purchase orders. James, how are they raised today?

**[00:03:16] James Wood:** Buyers raise them in AX from purchase requisitions. About eighty percent of our spend is on a purchase order. The rest is services and utilities, which arrive without one.

**[00:03:31] Alex Morgan:** So about a fifth of spend arrives as non-PO invoices. Who approves those?

**[00:03:37] Priya Shah:** In the UK it's me, by email, if it's over five thousand pounds. Under that, the budget holder signs it off. It's all email, and things get lost. The auditors picked it up last year.

**[00:03:50] Ravi Menon:** In India the limit is five lakh rupees. Same idea, also email.

**[00:03:58] Alex Morgan:** Let's log that as a requirement: non-PO invoices above five thousand pounds in the UK, or five lakh rupees in India, need finance manager approval in the system, not by email. Below that, the budget holder approves. Is that right?

**[00:04:12] Priya Shah:** Yes. And approvals should be faster. They take forever.

**[00:04:18] Alex Morgan:** What would good look like? A number of days?

**[00:04:25] Priya Shah:** I don't know exactly. Just faster than now.

**[00:04:29] Alex Morgan:** Fair enough. I'll note it, and we'll put a number on it later.

**[00:09:05] Alex Morgan:** Next, Indian supplier invoices and GST. Ravi, you mentioned corrections after posting.

**[00:09:12] Ravi Menon:** Yes. For every Indian supplier invoice we need the supplier's GSTIN and the right split: CGST and SGST inside the state, IGST between states. If it's wrong, we lose the input credit. Today my team fixes a lot of it after posting.

**[00:09:31] Alex Morgan:** Let's log that as a requirement: Indian vendor invoices must capture the supplier GSTIN and calculate CGST, SGST or IGST correctly when the invoice is entered, so input credit isn't lost.

**[00:13:20] Priya Shah:** While we're on tax: UK VAT returns come from a spreadsheet I maintain. Ravi has another one for GST.

**[00:13:29] Helen Carter:** That's the one I want gone.

**[00:13:33] Alex Morgan:** Let's log that as a requirement: UK VAT returns and India GST returns are produced from the system for each legal entity, with no spreadsheets in between.

**[00:17:02] Ravi Menon:** Can I raise duplicates? Last year we paid one supplier twice, about thirty-eight thousand pounds. The supplier told us. We didn't catch it.

**[00:17:18] Alex Morgan:** What made it a duplicate? Same invoice number?

**[00:17:22] Ravi Menon:** Same supplier, same invoice number. Someone keyed it in Pune and someone scanned it in the UK.

**[00:17:31] Alex Morgan:** Let's log that as a requirement: the system blocks a vendor invoice when the same vendor and invoice number already exist, in either legal entity.

**[00:21:10] James Wood:** Another one from procurement. Suppliers email AP and my buyers asking when they'll be paid. Ravi, how many is it?

**[00:21:19] Ravi Menon:** About three hundred emails a month, maybe more at month end.

**[00:21:25] Alex Morgan:** Let's log that as a requirement: suppliers can see the status of their invoices and planned payment date without emailing AP. I'll also note it as a candidate for an AI agent. We'll look at the options in the fit-gap.

**[00:23:35] James Wood:** On suppliers, there's a dispute with one of our casting suppliers that legal is handling. Can we pause the transcript while I explain it?

**[00:23:41] Alex Morgan:** Of course. Pausing now.

*[Transcription paused 00:23:43 to 00:26:05]*

**[00:26:05] Alex Morgan:** Transcription is back on. Thanks, James. Let me show you how vendor invoices look in Dynamics 365. We're on the pending vendor invoices list.

*[Demo, 00:26 to 00:40, removed from this extract]*

**[00:40:58] Alex Morgan:** Let me stop the demo there. I'd rather use the time on the question from the pre-read.

**[00:41:12] Alex Morgan:** Why do so many invoices end up on hold at month end?

**[00:41:20] Ravi Menon:** Most of them fail the match. The receipt isn't in the system yet. I brought the hold report. Last month about eleven hundred invoices were on hold at month end, and roughly eight hundred of those were waiting for a receipt.

**[00:41:35] Anil Desai:** That's us, I'm afraid. We check goods in at the gate on time, but we post the receipts in a batch, usually two or three days later. The receiving screen is only on the stores office PC.

**[00:42:05] Ravi Menon:** So the invoice arrives first, fails the match, goes on hold, and my team chases stores.

**[00:43:02] Helen Carter:** So the close waits for the warehouse. That's most of my ten days.

**[00:43:20] Alex Morgan:** And when the receipt is posted, what happens to the invoice?

**[00:43:26] Ravi Menon:** Someone has to release it by hand. Even when everything matches.

**[00:44:10] Alex Morgan:** Let's log that as a requirement: invoices that match the PO and receipt within tolerance should post without manual review. Ravi, what tolerance would you accept?

**[00:44:25] Ravi Menon:** Two percent on price, none on quantity.

**[00:44:33] Helen Carter:** And the receipts have to go in when the goods arrive. Let's do it.

**[00:44:40] Alex Morgan:** Decision: receipts posted the day goods arrive. Action for Anil to confirm the stores process by Friday.

**[00:44:52] Anil Desai:** I can do that. We'd need to receive at the dock, not in the office.

**[00:45:01] Alex Morgan:** Let's log that as a requirement too: stores can record product receipts at the dock on a handheld device, on the day goods arrive.

**[00:47:30] Ravi Menon:** One more thing on holds. When an invoice is on hold, my clerks can't see why without opening three screens. And the buyer never knows there's a price difference.

**[00:47:44] James Wood:** My buyers only hear about it when AP chases them, sometimes weeks later.

**[00:47:52] Alex Morgan:** Let's log that as a requirement: AP clerks can see the reason an invoice is on hold, and the buyer is notified automatically when an invoice is held for a price difference.

**[00:52:15] Priya Shah:** I need to come back on the two percent. For UK suppliers on fixed-price contracts, I don't want any price tolerance. Zero. If the price is different, I want to see it.

**[00:52:31] Ravi Menon:** But that will put a lot of UK invoices back on hold.

**[00:52:36] Alex Morgan:** Let's log Priya's point as a requirement as well, and mark it as conflicting with the two percent tolerance: invoices from UK suppliers on fixed-price contracts have zero price tolerance. Helen, can you decide which rule applies before the next workshop?

**[00:52:55] Helen Carter:** Yes. Action on me, before the next session.

**[00:58:40] Ravi Menon:** So basically, if the PO, the receipt and the invoice agree, nobody should touch the invoice. That's what I want.

**[00:58:49] Alex Morgan:** Agreed. That's the touchless matching requirement we logged earlier.

**[01:02:10] Meera Iyer:** From IT, honestly, the new system should just be easier than AX. And with less custom code.

**[01:02:22] Alex Morgan:** Noted. Easier is hard to test, so I'll treat it as a goal, not a requirement. Less custom code fits our standard-first approach.

**[01:05:30] Helen Carter:** What about invoices for machines? Capital purchases?

**[01:05:36] Alex Morgan:** Those touch fixed assets, which is the record-to-report stream. I'll park it for that team so it isn't lost.

**[01:10:05] Ravi Menon:** On payments: we run payments every Friday, for both entities. The UK pays by BACS file. India uploads a file to the bank portal.

**[01:10:24] Alex Morgan:** Let's log that as a requirement: a weekly payment proposal is generated for each legal entity every Friday, with a BACS file for UK payments and the bank's upload format for India.

**[01:20:15] Alex Morgan:** Let me recap before we close, so you can correct me. Requirements: non-PO approval in the system above five thousand pounds or five lakh rupees. GSTIN and the right GST split on Indian invoices. VAT and GST returns from the system. Duplicate invoice blocking by vendor and invoice number. Invoice and payment status visible to suppliers. Touchless posting within two percent on price and none on quantity. Receiving at the dock on a handheld. Hold reasons visible, and buyers notified for price differences. Zero price tolerance for UK fixed-price contracts, which conflicts with the two percent. Weekly payment proposals with bank files. Decision: receipts posted the day goods arrive. Actions: Anil confirms the stores process by Friday. Helen decides the tolerance rule before the next workshop. Open point: a target for approval speed. Parked: capital purchases, for record to report. Did I miss anything?

**[01:21:40] Priya Shah:** No, that's it.

**[01:21:44] Ravi Menon:** All good.

**[01:21:48] Alex Morgan:** Thank you all. You'll get the requirements to confirm by five o'clock today.
