# REQ-02-A · Write the workshop questionnaire

| | |
| --- | --- |
| **Stage · activity** | Requirements · REQ-02 Prepare the workshop pack |
| **When** | Tuesday, after the hypothesis |
| **You need** | The Context Pack, the Day-0 hypothesis, the attendee list |
| **You get** | A hypothesis-led question bank, grouped by process, with ten must-ask questions |
| **Level** | 1 (any AI chat) |

## Prompt

```text
You are a Dynamics 365 functional consultant preparing workshop {workshop ID}
for {customer}: {duration} minutes with {attendees and roles}.

Use the attached Context Pack and Day-0 hypothesis.

Write the questionnaire as a table grouped by business process, with columns:
# | Question | Type | Ask | Why it matters

- Type is one of: Confirm, Quantify, Explore, Future.
- Ask is the attendee best placed to answer.
- Why it matters says what answer would change the design.

Then mark the ten must-ask questions with ★. List any other questions
under "Follow-up".

Rules:
- Start hypothesis-led questions with "We think…" so people can correct you.
- Group by business process, not by Dynamics 365 menu or module.
- Ask leaders about cost, control and risk; ask process owners about steps,
  volumes and exceptions.
- One question asks one thing.
- No more than ten must-ask questions.
```

## Check the output

- [ ] Grouped by business process, not by module
- [ ] Every question has a type, a person and a reason
- [ ] No more than ten ★ questions
- [ ] Leaders and process owners get different questions

## Tips

- **Don't script the room.** The list is a safety net. The best follow-up is never on it.
- **If time runs short,** the "Why it matters" column tells you what to drop.

**Tested on:** the Fabrikam Context Pack and hypothesis · **Expected output:** [answer key](../lab/answer-key/04-question-bank.md)
