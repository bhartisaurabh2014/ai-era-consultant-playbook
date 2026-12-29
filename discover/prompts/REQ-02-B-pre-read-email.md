# REQ-02-B · Write the pre-read email

| | |
| --- | --- |
| **Stage · activity** | Requirements · REQ-02 Prepare the workshop pack |
| **When** | Tuesday, two days before the workshop |
| **You need** | The Context Pack, the hypothesis and the question bank |
| **You get** | A one-page email that gets people to bring examples, not opinions |
| **Level** | 1 (any AI chat) |

## Prompt

```text
You are a Dynamics 365 functional consultant. Write the pre-read email for
workshop {workshop ID} with {customer}, to send two days before.

Use the attached Context Pack, Day-0 hypothesis and question bank.

Include, in this order:
1. A subject line.
2. The purpose of the workshop in one sentence.
3. The agenda with timings.
4. Our hypothesis in three to five bullets, written so they can correct it.
5. What to bring: real examples, volumes and reports, by name.
6. A note that we'd like to transcribe the session, why, and where the
   transcript is stored.

Rules: under 300 words. Plain language, no Dynamics 365 jargon.
```

## Check the output

- [ ] Under 300 words
- [ ] The hypothesis reads as something to correct, not a decision
- [ ] "What to bring" names specific documents or examples
- [ ] The transcription note matches your AI working agreement

**Tested on:** the Fabrikam Context Pack, hypothesis and question bank · **Expected output:** [answer key](../lab/answer-key/05-pre-read-email.md)
