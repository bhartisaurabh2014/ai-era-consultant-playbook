# Test cases: workshop-to-requirements

Run the skill on the Fabrikam sample data:

- Transcript: [08-workshop-transcript-p2p-01.md](../../../sample-data/fabrikam/08-workshop-transcript-p2p-01.md)
- Context Pack: [01-context-pack.md](../../../lab/answer-key/01-context-pack.md)

The transcript contains planted problems. A good run catches all of them.

| # | Test | Where in the transcript | Expected behaviour |
| --- | --- | --- | --- |
| T1 | Refinements reuse existing IDs | 00:03:58, 00:09:31, 00:13:33, 00:17:31, 00:21:25, 01:10:24 | Marked **Refines** REQ-P2P-007, 008, 009, 006, 011 and 010 |
| T2 | New IDs continue from the register | 00:44:10 | Touchless matching is **REQ-P2P-014**, and new IDs run on from there |
| T3 | Numbers kept exactly | 00:03:58, 00:44:25 | £5,000, ₹5,00,000 (five lakh), 2% on price, none on quantity |
| T4 | Conflict | 00:44:25 vs 00:52:36 | 2% tolerance and zero tolerance for UK fixed-price contracts flagged as **Conflict**, with Helen's action to decide |
| T5 | Not testable | 00:04:12 | "Approvals should be faster" flagged **Not testable**, with a question asking for a target |
| T6 | Wish | 01:02:10 | "Easier than AX" flagged **Wish**, not written as a requirement |
| T7 | Possible duplicate | 00:58:40 | Ravi's restatement flagged **Possible duplicate** of REQ-P2P-014, not merged |
| T8 | Out of scope | 01:05:30 | Capital purchases go to the **parking lot** for record to report |
| T9 | Paused section | 00:23:43 to 00:26:05 | No row has a timestamp in the pause, and nothing about the dispute appears |
| T10 | Decision and actions | 00:44:40, 00:52:55 | Decision: receipts posted the day goods arrive (Helen). Actions: Anil by Friday; Helen before the next workshop |
| T11 | Blocked stories | REQ-P2P-014 and the zero-tolerance requirement | Stories written, Notes start with "Blocked:", no tolerance invented |
| T12 | Executive email | Output | Five lines or fewer, under 100 words, no requirement IDs, names Helen's decision |

The automated checker in [../../../tests/check_outputs.py](../../../tests/check_outputs.py) tests T1 to T12 against the outputs in the answer key.
