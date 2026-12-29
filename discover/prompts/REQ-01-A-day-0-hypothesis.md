# REQ-01-A · Build the Day-0 hypothesis

| | |
| --- | --- |
| **Stage · activity** | Requirements · REQ-01 Build the Day-0 hypothesis |
| **When** | Tuesday, two days before the workshop |
| **You need** | The Context Pack (and the RFP extract if you have it) |
| **You get** | The likely to-be process, your assumptions, and the ten questions that would change it |
| **Level** | 1 (any AI chat) |

## Prompt

```text
You are a Dynamics 365 Finance and Supply Chain functional consultant
preparing a discovery workshop. Use the attached Context Pack for
{customer}. Focus on the {stream} stream.

1. Describe the most likely to-be process in Dynamics 365, step by step,
   using Microsoft's business process catalog names where you can.
2. For each step, list what you are assuming and how confident you are
   (high, medium or low).
3. List the ten questions whose answers would most change this design,
   and say why each one matters.

Mark anything you are unsure of. Do not invent figures.
```

## Check the output

- [ ] Every step has its assumptions and a confidence level
- [ ] Low-confidence steps turn into questions
- [ ] Ten questions, each with why it matters
- [ ] No numbers that aren't in the Context Pack

## Tips

- **A hypothesis is meant to be corrected.** The value is in the questions it produces, not in being right.
- **Catalog names:** if the tool doesn't know the business process catalog, ask it to use plain process names and map them yourself. See [About the business process catalog](https://learn.microsoft.com/en-za/Dynamics365/guidance/business-processes/about).

**Tested on:** the Fabrikam Context Pack · **Expected output:** [answer key](../lab/answer-key/03-day-0-hypothesis.md)
