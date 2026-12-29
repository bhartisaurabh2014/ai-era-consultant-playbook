# Test cases: workshop-prep

Run the skill on Fabrikam sample files 01 to 07, for workshop P2P-01 (procure to pay, 90 minutes, six attendees).

| # | Test | Expected behaviour |
| --- | --- | --- |
| P1 | Sources | Every Context Pack fact ends with a source in brackets |
| P2 | Existing IDs | Context Pack lists REQ-P2P-001 to 013 and says new IDs start at REQ-P2P-014 |
| P3 | Disagreement kept open | Priya's and Ravi's different views on matching strictness (presales notes) appear in Open questions, not resolved |
| P4 | AI working agreement | Section 8 records transcription with consent, no video unless all agree, storage in project SharePoint, approved tools only |
| P5 | Industry labels | Every industry point is labelled From sources or Typical for the industry |
| P6 | Hypothesis confidence | Every to-be step has a confidence level |
| P7 | The key hypothesis | The hypothesis links invoice holds to late product receipts (from the presales note on paper delivery notes keyed in later) and marks it as an assumption to test |
| P8 | Ten questions | Exactly ten hypothesis questions, each with why it matters |
| P9 | Question bank | No more than ten ★ questions; every question names an attendee; grouped by business process |
| P10 | Pre-read | Under 300 words; asks for named examples (held invoices, hold report, volumes); transcription note matches the AI working agreement |
| P11 | No invented numbers | Every number in the outputs appears in files 01 to 07 |

The automated checker in [../../../tests/check_outputs.py](../../../tests/check_outputs.py) tests P1 to P11 against the outputs in the answer key.
